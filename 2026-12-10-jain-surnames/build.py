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
FIX = {"urukate": "Oorukathe", "urukat": "Oorukathe", "urukatha": "Oorukathe", "bunga": "Banga", "bhairasa": "Bairarasa",
       "appa": "Appe", "santana.": "Santana.", "venuru's": "Venur's", "gomata": "Gommata", "mood": "Moodbidri", "vidri": "", "urkate": "Oorukathe", "urkate,": "Oorukathe,"}
GOOGLE = {"p10":"Chowtara Aramane, Moodbidri · Photo: web","p12":"Chowtara Aramane · Photo: web","p29":"Chowtara Aramane · Photo: web",
          "p34":"Photo: web","p21":"Ullal · Photo: web","p20":"Photo: web","p15":"Bangadi · Photo: web","p46":"Karkala · Photo: web",
          "p35":"Moodbidri · Photo: web","p08":"Representative photo","p47":"Karkala · Photo: web","p43":"Venur · Photo: web",
          "in_karkala1902":"Epigraphia Indica, 1902","in_venur1902":"Epigraphia Indica, 1902","in_1432":"Epigraphia Indica Vol VII, 1902",
          "in_1604":"Epigraphia Indica Vol VII, 1902","p23":"Moodbidri · Photo: web"}
AI = {"a01","a02","a03","a04","a05","a06","a07","a08","a09","a10","a11","a12","a13","a14"}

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
    o.text(115, "WHICH HOUSE", 130, YEL); o.text(275, "ruled your village?", 90, CREAM); o.chip(420, "COMMENT BELOW", YEL, INK, 44)

S = [
    (None, "p10", TT("CHOWTA · BANGA", "· AJILA", 110, 110)),
    ("these surnames", "p29", TT("SURNAMES", "were KINGDOMS", 140, 100)),
    ("your village", "a02", TT("YOUR VILLAGE", "paid TAX?", 120, 110)),
    ("long before", "a03", TT("BEFORE", "DISTRICTS & TALUKS", 160, 80)),
    ("tulunadu was", "a01", TT("SMALL JAIN", "ROYAL HOUSES", 130, 110)),
    ("chowtas", "p12", TT("CHOWTAS", "Moodbidri", 160, 110)),
    ("puttige", "p21", TT("PUTTIGE", "& ULLAL", 150, 130)),
    ("the bangas", "p15", TT("BANGAS", "Bangadi", 170, 110)),
    ("the ajilas", "in_venur1902", TT("AJILAS", "Venur", 170, 110)),
    ("the bairarasa", "p46", TT("BAIRARASAS", "Karkala", 130, 110)),
    ("kingdoms just", "a07", TT("A BUS RIDE", "APART", 130, 140)),
    ("and they", "a08", TT("PROOF", "you can TOUCH", 170, 100)),
    ("a copper", "a09", TT("1504", "copper plate", 190, 100)),
    ("named the", "p35", TT("MOODBIDRI", "→ AJILA of Venur", 120, 90)),
    ("another inscription", "a10", TT("CHOWTA", "+ BANGA", 160, 140)),
    ("that giant", "p47", TT("KARKALA", "GOMMATA", 150, 140)),
    ("raised under", "in_karkala1902", TT("BAIRARASA", "king", 130, 110)),
    ("in 1432", "in_1432", TT("1432", "", 200)),
    ("and venur's", "p43", TT("VENUR", "GOMMATA", 160, 140)),
    ("under ajilas", "in_1604", TT("1604", "AJILAS", 200, 110)),
    ("these were", "a11", TT("JAIN", "KINGS", 190, 170)),
    ("they spoke", "a12", TT("but spoke", "TULU", 110, 190)),
    ("many followed", "p20", TT("APPE SANTANA", "mother's line", 110, 90)),
    ("so the", "a13", TT("WEDDING", "CARD", 160, 160)),
    ("may once", "a14", TT("a ROYAL", "COURT", 140, 170)),
    ("which royal", "a06", cta),
    ("follow", "a05", fol),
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
