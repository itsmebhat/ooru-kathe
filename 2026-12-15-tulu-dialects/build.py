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
FIX = {}
GOOGLE = {"mangaluru":"Premkudva, CC BY-SA 3.0, Wikimedia","udupi":"Shajinsk, CC BY-SA 3.0, Wikimedia","karkala":"Psubhashish, CC BY-SA 3.0, Wikimedia","netravathi2":"Wikimedia Commons, CC BY-SA 4.0","bekal":"Kondephy, CC BY-SA 4.0, Wikimedia","brigel_title":"Brigel 1872, archive.org","brigel_appendix":"Brigel 1872, archive.org","brigel_what":"Brigel 1872, archive.org"}
AI = {"well","curry","family","busstand","sleep","hillvillage","researcher","ajji","teastall","phone"}

def TT(a, b="", sa=None, sb=None, sub=False):
    sa = sa or (160 if len(a) <= 9 else 130 if len(a) <= 13 else 105)
    sb = sb or (110 if len(b) <= 14 else 80)
    def f(o):
        if a: o.text(115, a, sa, YEL)
        if b: o.text(115 + sa + 20, b, sb, CREAM, *((B,) if sub else ()))
    return f
def NT(o): pass
def fol(o):
    o.text(110, "OORU KATHE", 130, YEL); o.text(250, "your ooru could be next", 70, CREAM, B); o.chip(400, "FOLLOW @OORUKATHE", YEL, INK, 40)

S = [
    (None,             "brigel_appendix", TT("NO \u2018PURE\u2019", "TULU", 150, 170)),
    ("sorry",          "mont", NT),
    ("in one village", "hillvillage", TT("1 VILLAGE", "3 words for HEAD", 150, 90)),
    ("which one is",   "teastall", TT("WHICH ONE", "is YOURS?", 140, 110)),
    ("start close",    "mangaluru", TT("MANGALURU", "vs", 130, 90)),
    ("and udupi",      "udupi", TT("UDUPI", "", 160)),
    ("well",           "well", TT("WELL?", "Mangaluru: GUWEL", 150, 80)),
    ("udupi uggel",    "well", TT("UGGEL", "Udupi", 160, 100)),
    ("curry",          "curry", TT("CURRY?", "Mangaluru: KAJIPU", 150, 80)),
    ("udupi kaipu",    "curry", TT("KAIPU", "Udupi", 160, 100)),
    ("now inside",     "clip3", NT),
    ("what at",        "family", TT("JAADO", "at home = what?", 160, 80)),
    ("outside daada",  "busstand", TT("DAADA", "outside = what?", 160, 80)),
    ("two at",         "family", TT("ERADU", "at home = two", 160, 80)),
    ("outside raddu",  "busstand", TT("RADDU", "outside = two", 160, 80)),
    ("meal at",        "family", TT("ASHANA AANDA?", "at home = had your meal?", 100, 70)),
    ("outside onas",   "busstand", TT("ONAS AANDA?", "outside", 110, 80)),
    ("sleep at",       "sleep", TT("KEDONU", "at home = sleep", 150, 80)),
    ("outside jeppu",  "sleep", TT("JEPPU", "outside = sleep", 160, 80)),
    ("and this isnt",  "brigel_title", TT("1872", "a Tulu grammar, Mangaluru", 160, 70)),
    ("printed in",     "brigel_appendix", TT("COMMON vs", "BRAHMIN TULU", 130, 100)),
    ("already noted",  "brigel_what", TT("DAANE · JAANE", "what? in 1872", 105, 80)),
    ("go towards",     "karkala", TT("KARKALA", "", 160)),
    ("some jain",      "hillvillage", TT("HARE = head", "HAADI = path", 120, 100)),
    ("in 1962 a",      "researcher", TT("1962", "9 places surveyed", 160, 80)),
    ("among bunts",    "clip4", NT),
    ("and that one",   "clip1", NT),
    ("south of",       "netravathi2", TT("NETRAVATHI", "north · south", 120, 90)),
    ("kasaragod",      "bekal", TT("KASARAGOD", "Malayalam touch", 120, 80)),
    ("kundapura",      "hillvillage", TT("KUNDAPURA", "Kannada touch", 120, 80)),
    ("in 1962 linguists", "researcher", TT("OLD vs YOUNG", "not the same words", 110, 80)),
    ("so the tulu",    "ajji", TT("ASK YOUR", "AJJI", 140, 130)),
    ("so which one",   "mont", NT),
    ("which word in",  "teastall", TT("YOUR WORD?", "comment with your ooru", 130, 70)),
    ("comment it",     "phone", TT("COMMENT", "your ooru + your word", 140, 70)),
    ("follow",         "phone", fol),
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
