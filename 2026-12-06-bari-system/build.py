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
FIX = {"urukata": "Oorukathe", "urukate": "Oorukathe", "burry?": "Bari?", "buries": "Baris", "burry": "Bari", "banghera,": "Bangera,", "salyaan,": "Salian,", "putraan,": "Puthran,", "padyanar": "Padjanar", "thadpenar": "Tadpenar", "magavera": "Mogaveera", "bari?": "Bari?"}
GOOGLE = {
 "door": "Photo: web · Representative", "yellow": "Photo: Anoop Soorinje", "jeep": "Photo: Beauty of Tulunad",
 "stairs": "Photo: web · Representative", "aerial": "Photo: @biruva_heritage", "palm": "Photo: web · Representative",
 "interior2": "Photo: Anoop Soorinje", "night": "Photo: web · Representative", "interior1": "Photo: @anoop_soorinje",
 "malpe": "Photo: KshitizBathwal, Wikimedia (CC BY-SA 4.0)", "docks": "Photo: Al Jazeera, Wikimedia (CC BY-SA 2.0)",
 "elder": "Photo: web · Representative", "aband": "Photo: Kariyangala Guthu house, web",
 "weavecol": "Photo: web · Koraga basket weaver", "group": "Photo: web · Representative", "woman1": "Photo: daijiworld.com",
 "woman2": "Photo: web · Representative", "flute": "Photo: Anoop Soorinje", "drum": "Photo: web · Representative",
 "aksha": "Tulu Aksharamale, Wikimedia (CC0) · Representative",
 "inscr1": "Photo: Mohana Bangera | Snapshots · Representative, not the actual inscription",
 "inscr2": "Photo: web · Representative, not the actual inscription"}
AI = {"ai_stone", "ai_drum", "ai_weave", "ai_couple", "ai_elders", "ai_mother"}

def TT(a, b="", sa=None, sb=None, sub=False):
    sa = sa or (160 if len(a) <= 9 else 130 if len(a) <= 13 else 105)
    sb = sb or (110 if len(b) <= 14 else 90)
    def f(o):
        o.text(115, a, sa, YEL)
        if b: o.text(115 + sa + 20, b, sb, CREAM, *((B,) if sub else ()))
    return f
def NAMES(*ns):
    def f(o):
        y = 150
        for n in ns: y = o.text(y, n.upper(), 132 if len(ns) < 4 else 100, YEL) + 6
    return f
def fol(o):
    o.text(110, "OORU KATHE", 130, YEL); o.text(250, "your story could be next", 70, CREAM, B); o.chip(400, "FOLLOW @OORUKATHE", YEL, INK, 40)

S = [
 (None,        "door",     NAMES("Bangera", "Salian", "Kotian")),
 ("not one",   "yellow",   TT("NOT ONE", "COMMUNITY", 140, 110)),
 ("if your",   "jeep",     TT("YOUR", "SURNAME", 150, 140)),
 ("in tulunadu","stairs",  TT("TULUNADU", "", 130)),
 ("we call",   "aerial",   TT("BARI", "= CLAN", 190, 150)),
 ("and in",    "ai_mother",TT("FROM YOUR", "MOTHER", 120, 150)),
 ("thats why", "ai_couple",TT("BEFORE A", "WEDDING", 120, 150)),
 ("which",     "ai_elders",TT("WHICH", "BARI?", 170, 170)),
 ("same",      "interior2",TT("SAME BARI", "NO MARRIAGE", 130, 100)),
 ("like",      "palm",     TT("LIKE", "SIBLINGS", 170, 130)),
 ("now",       "night",    TT("THE", "SURPRISE", 170, 150)),
 ("bangera",   "interior1",NAMES("Bangera", "Salian", "Puthran", "Kundar")),
 ("show up",   "malpe",    TT("BILLAVA", "", 150)),
 ("mogaveera", "docks",    TT("MOGAVEERA", "& OTHERS", 120, 100)),
 ("some",      "elder",    TT("SOME BARIS", "ARE RARE", 105, 110)),
 ("tingalaya", "aband",    TT("TINGALAYA", "only few families", 120, 70)),
 ("among",     "weavecol", TT("KORAGAS", "", 150)),
 ("tadpenar",  "group",    TT("TADPENAR", "bamboo makers", 120, 80)),
 ("bamboo",    "woman1",   TT("BAMBOO", "", 150)),
 ("makers",    "woman2",   TT("PLATE", "MAKERS", 150, 150)),
 ("padjanar",  "flute",    TT("PADJANAR", "", 140)),
 ("singers",   "drum",     TT("THE", "SINGERS", 150, 150)),
 ("a tulu",    "ai_drum",  TT("A TULU", "RESEARCHER", 120, 100)),
 ("may be",    "ai_weave", TT("OLDER THAN", "COMMUNITIES?", 100, 90)),
 ("one study", "aksha",    TT("ONE STUDY", "", 120)),
 ("61",        "night",    TT("61", "BARIS ALIVE", 220, 110)),
 ("about",     "inscr1",   TT("+55", "IN INSCRIPTIONS", 200, 80)),
 ("55 clan",   "inscr2",   TT("55 NAMES", "ONLY IN STONE", 130, 90)),
 ("only in",   "ai_stone", TT("ONLY IN", "STONE", 140, 160)),
 ("so your",   "yellow",   TT("YOUR", "SURNAME", 150, 140)),
 ("map to",    "aerial",   TT("A MAP TO", "A HOUSE", 130, 140)),
 ("whats your","door",     TT("YOUR BARI?", "same or different", 120, 80)),
 ("follow",    "end",      fol),
]
# ======================================================

FIXN = {norm(k): v for k, v in FIX.items()}; FIXN.update({"bunt": "Bunt", "burnt": "Bunt"})
raw = json.load(open("words_plain.json"))
words = []
for i, x in enumerate(raw):
    w = dict(x); w["w"] = FIXN.get(norm(w["w"]), w["w"])
    w["w"] = w["w"].lstrip(",.")
    if abs(w["s"] - 3.8) < 0.4 and w["w"].lower().startswith("communit"): w["w"] = "community's"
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
        t = "Illustration" if key in AI else GOOGLE.get(key, "")
        if t:
            from PIL import ImageFont
            f = r.F(B, 30)
            while o.d.textlength(t, font=f) > r.W - 80: f = r.F(B, f.size - 2)
            x = (r.W - o.d.textlength(t, font=f)) / 2
            o.d.text((x + 2, r.H - 118 + 2), t, font=f, fill=(0, 0, 0, 220)); o.d.text((x, r.H - 118), t, font=f, fill=(255, 255, 255, 235))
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
