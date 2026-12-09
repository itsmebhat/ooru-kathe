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
FIX = {"urukate": "Oorukathe", "urukat": "Oorukathe", "thulunadu,": "Tulunadu,", "-grandfather's": "grandfather's"}
# Credits (bottom right, small). Real photos: source; AI images: put the key in AI -> "Illustration".
GOOGLE = {"in01":"Old photo (1980)","in02":"Old photo","in03":"Udupi Memes","in04":"Photo: Alamy","in05":"Udupi Memes","in06":"Photo: web","in07":"Photo: web","in08":"Photo: web","in09":"Old photo","in10":"Photo: Dreamstime","in11":"Photo: Alamy","in12":"Photo: Dreamstime","in13":"Archive photo","in14":"Painting","in16":"Old photo"}
AI = {"ai%02d" % i for i in range(1, 17)}

def TT(a, b="", sa=None, sb=None, sub=False):
    sa = sa or (160 if len(a) <= 9 else 130 if len(a) <= 13 else 105)
    sb = sb or (110 if len(b) <= 14 else 90)
    def f(o):
        o.text(115, a, sa, YEL)
        if b: o.text(115 + sa + 20, b, sb, CREAM, *((B,) if sub else ()))
    return f
def fol(o):
    o.text(110, "OORU KATHE", 130, YEL); o.text(250, "your story could be next", 70, CREAM, B); o.chip(400, "FOLLOW @OORUKATHE", YEL, INK, 40)

def cta(o):
    o.text(115, "COMMENT", 150, YEL); o.text(285, "YOUR SURNAME", 100, CREAM); o.chip(430, "WE'LL DECODE IT", YEL, INK, 44)

S = [
    (None, "ai09", TT("KEDLAAYA", "& KARANTA", 120, 100)),
    ("nearly 600", "ai08", TT("600", "YEARS OLD", 190, 110)),
    ("if your", "in13", TT("ENDS IN", "AAYA / RAAYA?", 150, 100)),
    ("your family", "ai01", TT("YOUR NAME", "= A VILLAGE", 120, 100)),
    ("1436", "in08", TT("1436", "KEDLAAYA", 190, 110)),
    ("mentioned", "ai07", TT("A FAMILY", "NAME", 130, 150)),
    ("1415", "in16", TT("1415", "KARANTA", 190, 110)),
    ("1525", "in09", TT("1525", "KODANCHAA", 190, 100)),
    ("spellings changed", "ai10", TT("SPELLING", "CHANGED", 140, 130)),
    ("the name", "in11", TT("THE NAME", "SURVIVED", 130, 120)),
    ("so where", "in02", TT("WHERE", "FROM?", 170, 170)),
    ("in tulunadu", "ai04", TT("TULUNADU", "Brahmin names", 130, 90)),
    ("brahmins family", "in04", TT("BRAHMIN", "FAMILY NAMES", 140, 90)),
    ("simply addresses", "ai05", TT("NAMES =", "ADDRESSES", 150, 120)),
    ("kethilaya", "ai06", TT("KETHILAYA", "", 120)),
    ("kethu", "in10", TT("KETHU", "= POND", 170, 130)),
    ("illaya", "in07", TT("ILLAYA", "= HOUSE", 170, 130)),
    ("the house", "ai11", TT("HOUSE BY", "THE POND", 130, 130)),
    ("now listen", "ai13", TT("THE", "PATTERN", 170, 150)),
    ("alevur", "ai12", TT("ALEVUR", "ALEVURAYA", 130, 100)),
    ("nallur", "in06", TT("NALLUR", "NALLURAYA", 130, 100)),
    ("kunjur", "in12", TT("KUNJUR", "KUNJURAYA", 130, 100)),
    ("irvathur", "ai05", TT("IRVATHUR", "IRVATHURAYA", 120, 90)),
    ("from udupi", "in01", TT("UDUPI", "", 170)),
    ("udupa", "in03", TT("UDUPA", "= UDUPI", 160, 120)),
    ("village became", "in05", TT("YOUR VILLAGE", "= YOUR NAME", 110, 100)),
    ("some names", "in14", TT("TEMPLE", "WORK", 160, 160)),
    ("tantri", "ai03", TT("TANTRI", "CHIEF PRIEST", 150, 100)),
    ("the chief", "ai14", TT("TANTRI", "CHIEF PRIEST", 150, 100)),
    ("upadhyaya", "ai15", TT("UPADHYAYA", "= TEACHER", 120, 110)),
    ("before google", "ai16", TT("BEFORE", "GOOGLE MAPS", 150, 110)),
    ("surname was", "ai02", TT("YOUR SURNAME", "= THE MAP", 110, 110)),
    ("which village", "ai01", cta),
    ("follow", "ai04", fol),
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
