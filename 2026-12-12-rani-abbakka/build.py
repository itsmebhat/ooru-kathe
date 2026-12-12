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
FIX = {"commander,": "", "urukhate": "Oorukathe", "ullala": "Ullal", "ullala,": "Ullal,", "chautas": "Chowtas", "apesantana.": "Aliyasantana.", "abbaqas": "Abbakkas", "abbaqa": "Abbakka", "tullunadu": "Tulu Nadu", "pardanas,": "Paddanas,"}
# Credits (bottom right, small). Real photos: source; AI images: put the key in AI -> "Illustration".
GOOGLE = {"stamp":"India Post, GODL-India","circle":"Kiran Vati K, CC BY-SA 4.0","beach":"Wikimedia, CC BY-SA 4.0","carr_real":"Painting, public domain","rocks":"Google image"}
AI = {"fort","queen","mama","carr_ai","fleet","fire","betray","yaksha"}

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
    (None, "stamp", TT("TWO", "ABBAKKAS", 170, 120)),
    ("and if you", "circle", TT("ULLAL", "YOUR TOWN", 150, 100)),
    ("most of", "fort", TT("ONE", "QUEEN?", 170, 120)),
    ("but in", "stamp", TT("2023", "INDIA POST", 170, 100)),
    ("the elder", "mama", TT("MOTHER", "& DAUGHTER", 140, 100)),
    ("why a", "queen", TT("WHY A", "DAUGHTER?", 140, 110)),
    ("followed", "fort", TT("ALIYA", "SANTANA", 160, 110)),
    ("the crown", "mama", TT("CROWN", "VIA MOTHER", 150, 100)),
    ("now the", "carr_ai", TT("THE", "WAR", 170, 150)),
    ("they sent", "fleet", TT("A FLEET", "SENT", 140, 130)),
    ("it went", "carr_real", TT("IT WENT", "BACK", 130, 130)),
    ("in the", "rocks", TT("LATE", "1560s", 170, 130)),
    ("legends add", "fire", TT("FIRE", "ARROWS?", 170, 120)),
    ("still sings", "beach", TT("TULU NADU", "STILL SINGS", 120, 90)),
    ("and one", "betray", TT("BETRAYED", "BY HUSBAND?", 120, 90)),
    ("some historians", "circle", TT("THREE", "ABBAKKAS?", 160, 110)),
    ("yakshagana", "yaksha", TT("STILL", "HER NAME", 160, 110)),
    ("comment below", "stamp", TT("ONE OR", "MORE?", 150, 130)),
    ("follow", "queen", fol),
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
