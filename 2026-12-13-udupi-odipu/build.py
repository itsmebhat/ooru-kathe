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
FIX = {"urukate": "Oorukathe", "aadubashe": "Aadubhashay", "odhi": "Odi", "course": "coast", "1,": "one,"}
COM = "Wikimedia Commons, CC BY-SA"
GOOGLE = {k: "Image: Google" for k in ["u%d" % i for i in range(1, 19)]}
for k in ["Shri_Krishna_Matha_Udupi","Udupi_Krishna_Mutt_chariots","Udupi_Sri_Krishna_Matha_Temple","Udupi_Sri_krishna_matha_Temple_pond","Naalbeedi","Malpe_Port"]: GOOGLE[k] = COM
GOOGLE["Malpe24-1-08"] = "Wikimedia Commons, public domain"
GOOGLE["drone2"] = "Image: Google"
AI = {"ajji", "moon", "lamps", "road", "coast"}

def TT(a, b="", sa=None, sb=None, sub=False):
    sa = sa or (160 if len(a) <= 9 else 130 if len(a) <= 13 else 105)
    sb = sb or (110 if len(b) <= 14 else 90)
    def f(o):
        o.text(115, a, sa, YEL)
        if b: o.text(115 + sa + 20, b, sb, CREAM, *((B,) if sub else ()))
    return f
def fol(o):
    o.text(110, "OORU KATHE", 130, YEL); o.text(250, "your story could be next", 70, CREAM, B); o.chip(400, "FOLLOW @OORUKATHE", YEL, INK, 40)

S = [
 (None, "Shri_Krishna_Matha_Udupi", TT("UDUPI", "2 STORIES", 150, 100)),
 ("and they", "u12", TT("DON'T", "MATCH", 150, 150)),
 ("and if", "ajji", TT("ODIPU", "Ajji's word", 160, 90)),
 ("story one", "Udupi_Krishna_Mutt_chariots", TT("STORY", "ONE", 150, 150)),
 ("udu means", "u8", TT("UDU", "= STAR", 170, 120)),
 ("paa means", "u7", TT("PAA", "= LORD", 170, 120)),
 ("udupaa the", "u13", TT("UDUPAA", "LORD OF STARS", 140, 80)),
 ("cursed moon", "moon", TT("CURSED", "MOON", 150, 150)),
 ("and shiva", "u3", TT("SHIVA", "FREED HIM", 150, 90)),
 ("thats the", "u14", TT("MOON", "TEMPLE", 150, 150)),
 ("beautiful story", "u11", TT("BEAUTIFUL", "STORY", 110, 130)),
 ("but the", "u10", TT("ANOTHER", "VERSION", 120, 130)),
 ("in tulu", "u2", TT("TULU:", "ODIPU", 150, 150)),
 ("some say", "Udupi_Sri_Krishna_Matha_Temple", TT("UDUPA", "to ODIPU?", 150, 110)),
 ("slowly became", "Naalbeedi", TT("SLOWLY", "BECAME ODIPU", 130, 80)),
 ("or aadubhashay", "u9", TT("HOME", "SPEECH", 150, 150)),
 ("the way", "u15", TT("HOW WE", "SPEAK AT HOME", 120, 80)),
 ("but a tulu", "u6", TT("A TULU", "RESEARCHER", 130, 100)),
 ("odi high", "road", TT("ODI", "= HIGH GROUND", 170, 90)),
 ("pu village", "u16", TT("PU", "= VILLAGE", 170, 110)),
 ("he even", "coast", TT("LOST", "COAST?", 150, 150)),
 ("near malpe", "Malpe_Port", TT("NEAR", "MALPE", 150, 150)),
 ("may have", "drone2", TT("BROKEN", "AWAY?", 150, 150)),
 ("broken away", "Malpe24-1-08", TT("OLD", "COAST", 150, 150)),
 ("into sea", "u5", TT("INTO THE", "SEA?", 120, 150)),
 ("thats still", "u1", TT("JUST A", "THEORY", 130, 150)),
 ("nobody has", "u4", TT("NOT", "PROVED", 150, 150)),
 ("so which", "u17", TT("WHICH NAME", "FIRST?", 110, 150)),
 ("maybe both", "u18", TT("BOTH", "SIDE BY SIDE", 150, 90)),
 ("one in", "lamps", TT("TEMPLE", "+ HOME", 150, 150)),
 ("udupa first", "Udupi_Sri_krishna_matha_Temple_pond", TT("UDUPA", "or ODIPU?", 150, 120)),
 ("comment below", "u1", TT("COMMENT", "BELOW", 130, 150)),
 ("follow", "Shri_Krishna_Matha_Udupi", fol),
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
