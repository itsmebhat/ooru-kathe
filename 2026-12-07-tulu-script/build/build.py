"""Ooru Kathe reel builder. Copy this file into the reel's work folder as build.py and edit the CONFIG part.

Run:  python3 build.py voice.m4a reel_vo.mp4
Needs: words_plain.json (from `voice.py words voice.m4a words_plain.json`), images in PHOTOS as <key>.jpg.
Then: python3 mix.py nomusic|ig|yt <prefix>     (adds sound effects / music, zoom punches)
Check: python3 frames.py <video> to get one frame per scene before sending.

How a scene works: (cue, image_key, title)
- cue = the first 1-3 spoken words where the scene starts, as they appear in words_aligned.json (after FIX).
  Cues are matched in order; two cues must not share words ("kumpala but" then "but first" fails).
- image_key = file name without .jpg in PHOTOS.
- title = TT("LINE 1", "line 2", size1, size2, sub_is_bold_small) shown at the top (yellow + cream).
A new picture every 2-4 seconds. Put the strongest real image on scene 0.
"""
import sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.environ.get("REEL_TOOLS", "/home/claude/ooru-kathe/video-tools/reel-pipeline")
sys.path.insert(0, TOOLS)
import render_v3 as r
YEL, CREAM, INK, CORAL = r.YEL, r.CREAM, r.INK, r.CORAL
B = r.BOLD
def norm(t): return re.sub(r"[^a-z0-9]", "", t.lower())

# ======================= CONFIG =======================
PHOTOS = "photos/"          # folder with <key>.jpg (1080x1920 or bigger; cards from images.card)
# Whisper spelling fixes for the burned-in captions (lowercase key, with punctuation if attached).
# Also use it to correct a slip quietly on screen (e.g. "island," -> "inland,").
FIX = {"urukate": "Oorukathe", "urukhate": "Oorukathe", "urukhate.": "Oorukathe.", "urkate": "Oorukathe", "matas.": "Mathas.", "matas": "Mathas", "5": "5,000", ",000": ""}
GOOGLE = {
 "pal2": "Tigalari palm-leaf manuscript", "wiki": "Wikipedia: Tulu language", "nameboard": "Tulu lipi nameboard, Krishna Matha, Udupi (Tulu Chavadi)",
 "krishna_matha": "Shri Krishna Matha, Udupi. Shajinsk, CC BY-SA 3.0", "bundle": "Tigalari palm-leaf manuscript", "script_letters": "Tulu-Tigalari letters",
 "tig_chart": "Unicode chart: Tulu-Tigalari", "page": "Tigalari manuscript page", "tig_ms": "Tigalari manuscript: Vidyamadhaviyam, CC BY-SA 3.0",
 "om": "Tulu script Om, Dharmasthala (video still)", "lipi_page": "Tulu script study (book page)", "dict_": "Tulu-English Dictionary, Univ. of Madras, 1967",
 "desc": "Descriptive Analysis of Tulu, Deccan College, 1967", "tibetan": "Unicode chart: Tibetan (example, another script)",
 "nag": "Unicode chart: Nag Mundari (example, another script)", "lipi_day": "Tulu Lipi Day poster", "encoding": "Encoding Tulu (video thumbnail)",
 "np_news": "NP News", "kb_poster": "Mangalore Station poster", "hand": "Handwritten Tulu-Tigalari", "tuluvas": "Bengaluru Tuluvas poster",
 "mlr_poster": "Mangalore poster", "official": "Social media poster",
}
AI = {"porch","read","phone_ai","press","lib","stylus","leaves","collage"}

def TT(a, b="", sa=None, sb=None, sub=False):
    sa = sa or (160 if len(a) <= 9 else 130 if len(a) <= 13 else 105)
    sb = sb or (110 if len(b) <= 14 else 90)
    def f(o):
        o.text(115, a, sa, YEL)
        if b: o.text(115 + sa + 20, b, sb, CREAM, *((B,) if sub else ()))
    return f
def NT(o): pass
def fol(o):
    o.text(110, "OORU KATHE", 130, YEL); o.text(250, "your story could be next", 70, CREAM, B); o.chip(400, "FOLLOW @OORUKATHE", YEL, INK, 40)

S = [
    (None, "pal2", TT("TULU", "HAS NO SCRIPT?", 170, 85)),
    ("people say", "wiki", NT),
    ("but udupi's", "nameboard", TT("UDUPI", "KRISHNA MATHA", 150, 85)),
    ("alone holds", "krishna_matha", NT),
    ("manuscripts", "lib", TT("THOUSANDS", "of MANUSCRIPTS", 110, 85)),
    ("written in", "bundle", NT),
    ("yes tulu", "script_letters", TT("YES.", "TULU HAS A SCRIPT", 170, 85)),
    ("it's called", "tig_chart", TT("TULU", "TIGALARI", 170, 130)),
    ("used since", "page", TT("CENTURIES", "OLD", 110, 130)),
    ("that's over", "tig_ms", NT),
    ("written on", "stylus", TT("PALM", "LEAVES", 170, 130)),
    ("many are", "leaves", NT),
    ("dharmasthala", "om", TT("DHARMASTHALA", "", 95)),
    ("honest part", "lipi_page", TT("HONEST", "PART", 150, 130)),
    ("most are", "dict_", TT("MOSTLY", "SANSKRIT", 140, 120)),
    ("a few", "desc", TT("A FEW", "KANNADA", 150, 130)),
    ("so why", "read", TT("WHY DID", "WE STOP?", 130, 120)),
    ("it stayed", "collage", TT("PALM LEAF", "+ MATHAS", 110, 110)),
    ("it was never", "press", TT("NEVER", "PRINTED", 170, 130)),
    ("so it slowly", "porch", NT),
    ("faded from", "lipi_day", TT("FADED", "", 170)),
    ("but now", "tibetan", TT("UNICODE", "", 150)),
    ("added it", "nag", NT),
    ("so its", "encoding", TT("NOW IN", "UNICODE", 140, 130)),
    ("can be", "np_news", NT),
    ("typed on", "kb_poster", TT("TYPE IT", "ON YOUR PHONE", 130, 80)),
    ("your phone", "phone_ai", NT),
    ("can you write", "hand", TT("WRITE YOUR", "NAME?", 120, 150)),
    ("in tulu", "tuluvas", NT),
    ("even just", "mlr_poster", TT("EVEN JUST", "YOUR NAME", 120, 110)),
    ("comment below", "official", TT("COMMENT", "BELOW", 150, 130)),
    ("follow", "porch", fol),
]
# ======================================================

raw = json.load(open("words_plain.json"))
words = []
for i, x in enumerate(raw):
    w = dict(x); w["w"] = FIX.get(w["w"].lower(), w["w"])
    if w["w"]: words.append(w)
json.dump(words, open("words_aligned.json", "w"))
WN = [norm(w["w"]) for w in words]

def P(i): return ("photo:" + i + ".jpg", False, None)

TIMES = []; p = 0
for cue, key, fn in S:
    if cue is None: TIMES.append(0.0); continue
    toks = [norm(x) for x in cue.split()]
    while WN[p:p + len(toks)] != toks:
        p += 1
        if p >= len(WN): raise SystemExit("cue not found: " + cue)
    TIMES.append(max(0.0, words[p]["s"] - 0.12)); p += len(toks)
json.dump(TIMES, open("st.json", "w"))

def credit_wrap(key, fn):
    def g(o):
        fn(o)
        try: o.credit("Illustration" if key in AI else GOOGLE.get(key, ""))
        except Exception: pass
    return g
PLAN = [("_", P(key), credit_wrap(key, fn) if (key in AI or key in GOOGLE) else fn) for _, key, fn in S]

if __name__ == "__main__":
    voice, out = sys.argv[1:3]
    for k, _, _ in [(s[1], 0, 0) for s in S]:
        if not os.path.exists(os.path.join(PHOTOS, k + ".jpg")): raise SystemExit("missing image: " + k)
    r.SCENES = [(bg[0], bg[1], bg[2], fn) for _, bg, fn in PLAN]
    r.scene_starts = lambda ws: list(TIMES)
    r.PH = os.path.abspath(PHOTOS) + "/"; r.WORK = "v3"; os.makedirs(r.WORK, exist_ok=True)
    # NOTE: clips are cached in v3/ by scene index. After changing S, images or FIX: rm -rf v3
    _run = r.run
    def run2(*a):
        o = a[-1]
        if str(o).startswith("v3/c") and os.path.exists(o) and os.path.getsize(o) > 10000: return
        return _run(*a)
    r.run = run2
    r.main(voice, "words_aligned.json", out, speed=1.0)
