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
PHOTOS = "photos/"
FIX = {"urukathay.": "Ooru Kathe.", "urukate": "Oorukathe", "rsv": "RSB", "burmun.": "Burman.", "nyaks": "Nayaks"}
REP = "Representative image"
GOOGLE = {"rajapur": "Photo: Milindoka, CC BY-SA 4.0", "sachin": "Photo from the web", "collage": "Graphic: Konkanis United",
  "pernem": "Bhagwati Temple, Pernem", "orange": REP, "gate": REP, "bridge": REP, "priest": REP, "prabha": REP, "swami": REP,
  "delhi1": REP, "delhi2": REP, "pink": REP, "map1": "Illustration, not to scale", "map2": "Illustration, not to scale", "map3": "Illustration, not to scale"}
AI = {"a_boats", "a_lane", "a_elders", "a_gram", "a_ledger", "a_scroll", "a_herbs"}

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
 (None, "sachin", TT("TENDULKAR", "NAYAK", 125, 125)),
 ("kini pai", "a_elders", TT("KINI", "PAI", 150, 150)),
 ("one community", "orange", TT("ONE COMMUNITY", "TWO KINDS OF NAMES", 100, 70)),
 ("if your", "a_lane", TT("YOUR SURNAME", "IS ONE OF THESE?", 100, 75)),
 ("you know", "bridge", TT("YOU KNOW", "GSB", 140, 170)),
 ("but who", "collage", TT("BUT WHO ARE", "RSB?", 105, 150)),
 ("rajapur saraswat", "rajapur", TT("RAJAPUR", "SARASWAT BRAHMINS", 150, 80)),
 ("a konkani", "pernem", TT("A KONKANI", "COMMUNITY", 110, 110)),
 ("same goan", "pink", TT("GOAN", "ROOTS", 150, 150)),
 ("and rajapur", "a_boats", TT("NOT IN", "KARNATAKA", 140, 140)),
 ("port town", "gate", TT("PORT TOWN", "MAHARASHTRA", 100, 100)),
 ("community history", "map1", TT("GOA", "FIRST", 190, 150)),
 ("then rajapur", "map2", TT("THEN", "RAJAPUR", 170, 150)),
 ("then here", "map3", TT("THEN HERE", "UDUPI · BANTWAL", 110, 90)),
 ("even their", "pink", TT("THEIR OWN", "KONKANI", 120, 150)),
 ("it picked", "pernem", TT("PICKED UP", "MARATHI", 120, 150)),
 ("so it", "orange", TT("NOT LIKE", "GSB KONKANI", 120, 110)),
 ("now the two", "collage", TT("TWO KINDS", "OF NAMES", 120, 150)),
 ("one kind", "a_lane", TT("KIND 1:", "A VILLAGE", 150, 150)),
 ("the other", "a_scroll", TT("KIND 2:", "JOB OR TITLE", 150, 130)),
 ("the kar", "gate", TT("-KAR", "MEANS FROM", 190, 130)),
 ("tendulkar from", "bridge", TT("TENDULKAR", "← TENDULI", 120, 120)),
 ("borkar from", "a_lane", TT("BORKAR", "← BORIM", 150, 150)),
 ("all may", "pink", TT("MAY BE", "GOA VILLAGES", 130, 120)),
 ("even sachin", "sachin", TT("SACHIN", "TENDULKAR · RSB", 150, 95)),
 ("the village", "a_boats", TT("VILLAGE", "STAYED IN THE NAME", 150, 70)),
 ("and his", "sachin", TT("HIS FIRST", "NAME?", 130, 170)),
 ("his father", "a_gram", TT("FATHER'S", "FAVOURITE", 120, 150)),
 ("sachin dev", "a_gram", TT("SACHIN DEV", "BURMAN", 110, 150)),
 ("other kind", "a_elders", TT("KIND 2", "JOB OR TITLE", 150, 130)),
 ("prabhu", "prabha", TT("PRABHU", "= LORD", 150, 150)),
 ("nayak", "a_elders", TT("NAYAK", "= LEADER", 150, 130)),
 ("kulkarni and", "a_ledger", TT("KULKARNI", "DESHPANDE", 110, 110)),
 ("the revenue", "a_scroll", TT("VILLAGE &", "DISTRICT OFFICERS", 120, 80)),
 ("and kini", "a_herbs", TT("KINI?", "HERB GROWER?", 160, 100)),
 ("nobody is", "a_lane", TT("NOBODY", "IS SURE", 150, 150)),
 ("ask your", "collage", TT("ASK YOUR", "KINI FRIEND", 120, 120)),
 ("and two", "a_elders", TT("TWO NAYAKS", "DIFFERENT VILLAGES", 100, 75)),
 ("even different", "priest", TT("DIFFERENT", "FAMILY DEITIES", 110, 95)),
 ("comment your", "delhi1", TT("COMMENT", "YOUR SURNAME", 150, 110)),
 ("share this", "delhi2", TT("SHARE WITH", "YOUR RSB FRIEND", 120, 90)),
 ("want to", "a_scroll", TT("PART 2:", "WHEN & WHY?", 150, 130)),
 ("part", "swami", TT("PART 2", "IS NEXT", 140, 140)),
 ("follow", "a_lane", fol),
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
