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
FIX = {"tudunadu's": "Tulunadu's", "bharakanyapura.": "Barakanyapura.", "bhar": "Bara", "kathal": "Kattale", "fates": "faiths", "aloopas": "Alupas", "urukate.": "Oorukathe.", "urukate": "Oorukathe"}
GOOGLE = {
 "kattale": "Kattale Basadi, Barkur. Photo: Pradeep Hegde, trayaan.com", "puhar": "Excavation at Puhar, Tamil Nadu (representative)",
 "basadi_old": "Kattale Basadi, Barkur", "mantapa": "Barkur", "dig1": "Excavation (representative)", "dig_bw": "Excavation (representative)",
 "deepotsava": "Kattale Basadi, Barkur (Deepotsava)", "steps": "Basadi steps, Barkur", "small_temple": "Temple, Barkur", "hall": "Barkur",
 "doorway": "Temple, Barkur", "round": "Temple, Barkur", "fort1": "Barkur Fort. Pavanaja, CC BY-SA 4.0", "fort3": "Barkur Fort. Pavanaja, CC BY-SA 4.0",
 "fort_v2": "Barkur Fort. Pavanaja, CC BY-SA 4.0", "fort_v4": "Barkur Fort. Pavanaja, CC BY-SA 4.0", "town": "Barkur. Wikimedia Commons, CC0",
}
AI = {"river","girls","king","elephant","temples","ajji","collage"}

def NT(o): pass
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
    (None, "river", TT("OLD CAPITAL", "NOT MANGALURU", 125, 95)),
    ("it was", "fort_v4", TT("BARAKANYAPURA", "", 95)),
    ("barkur's old", "town", TT("BARKUR", "old name", 160, 100)),
    ("bara means", "collage", TT("BARA", "= 12", 170, 140)),
    ("kanya means", "girls", TT("KANYA", "= YOUNG GIRL", 170, 100)),
    ("pura means", "mantapa", TT("PURA", "= TOWN", 170, 130)),
    ("tourism books", "kattale", TT("TOWN OF", "12 YOUNG GIRLS", 140, 95)),
    ("and inscription", "dig1", TT("INSCRIPTION", "", 115)),
    ("barkur was", "king", TT("ALUPA", "CAPITAL", 170, 130)),
    ("later the", "fort1", TT("VIJAYANAGARA", "FORT", 105, 130)),
    ("about 20", "fort3", TT("ABOUT 20", "ACRES", 140, 130)),
    ("with elephant", "elephant", TT("ELEPHANT", "PILLARS", 140, 130)),
    ("it had", "doorway", TT("HINDU", "TEMPLES", 160, 130)),
    ("jain basadis", "basadi_old", TT("JAIN", "BASADIS", 170, 130)),
    ("like kattale", "steps", TT("KATTALE", "BASADI", 150, 130)),
    ("many faiths", "deepotsava", TT("MANY FAITHS", "ONE TOWN", 115, 110)),
    ("and legend", "temples", TT("365", "TEMPLES?", 180, 130)),
    ("one for every", "hall", TT("ONE FOR", "EVERY DAY", 150, 120)),
    ("that's local", "dig_bw", TT("LOCAL", "LEGEND", 160, 130)),
    ("ruins and", "puhar", TT("RUINS", "+ TANKS", 160, 130)),
    ("show a", "fort_v2", TT("A PLANNED", "BUSY TOWN", 130, 120)),
    ("panchalingeshwara", "round", TT("PANCHALINGESHWARA", "", 72)),
    ("pulls its", "small_temple", TT("CHARIOT", "EVERY YEAR", 150, 110)),
    ("so here's", "ajji", TT("NOBODY", "HAS ANSWERED", 150, 100)),
    ("who were", "girls", TT("WHO WERE THE", "12 GIRLS?", 110, 130)),
    ("follow", "temples", fol),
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
