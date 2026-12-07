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
FIX = {"urukate": "Oorukathe", "urukat": "Oorukathe", "urkate": "Oorukathe", "urkate.": "Oorukathe.", "manglurian": "Mangalorean", "d'souzas": "D'Souzas", "d'souza": "D'Souza"}
GOOGLE = {
 "r10": "Rosario Cathedral, Mangalore", "r12": "Rosario Cathedral, Mangalore", "r09": "Rosario Cathedral, Mangalore",
 "r07": "Basilica of Bom Jesus, Goa", "r04": "Basilica of Bom Jesus, Goa", "r08": "Basilica of Bom Jesus, Goa",
 "r05": "Goa church (representative)", "r06": "Saligao, Goa", "r14": "Mangalore church", "r17": "Mangalore church",
 "r15": "Church (representative)", "r16": "Mangalore church", "r18": "Mangalore church", "r11": "Mangalore church", "r13": "Mangalore church", "r19": "Mangalore church",
 "r02": "Livro das cidades, portos e fortalezas, c.1700", "r01": "Livro das cidades, portos e fortalezas, c.1700",
 "r03": "Portuguese map, 1500s", "r03c": "Portuguese map, 1500s",
}
AI = {"family","ship","baptism","ledger","ledger_c","wolf","rabbit","pear","table","table_c"}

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
    (None, "family", TT("D'SOUZA", "once KAMAT?", 150, 105)),
    ("we told", "r10", NT),
    ("mangalorean catholic", "r12", NT),
    ("today what", "r07", TT("PORTUGUESE", "SURNAMES", 120, 130)),
    ("portuguese surname", "ship", NT),
    ("first how", "table", TT("HOW DID", "WE GET IT?", 120, 110)),
    ("one community", "r14", TT("PRIEST or", "GODPARENT", 120, 120)),
    ("families joined", "r05", NT),
    ("people were", "r09", NT),
    ("priest", "baptism", NT),
    ("godparent", "r17", NT),
    ("now the", "ledger", TT("THE MEANING", "", 130)),
    ("lobo", "wolf", TT("LOBO", "= WOLF", 170, 120)),
    ("coelho", "rabbit", TT("COELHO", "= RABBIT", 170, 120)),
    ("pereira", "pear", TT("PEREIRA", "= PEAR TREE", 160, 100)),
    ("fernandes", "r15", TT("FERNANDES", "RODRIGUES", 120, 120)),
    ("son of fernando", "r16", TT("FERNANDO", "→ Fernandes", 130, 100)),
    ("son of rodrigo", "r18", TT("RODRIGO", "→ Rodrigues", 130, 100)),
    ("and de sousa", "r02", TT("DE SOUSA?", "", 150)),
    ("it began", "r03", TT("DE SOUSA", "= OF SOUSA", 130, 100)),
    ("a portuguese family", "r04", NT),
    ("later records", "r01", TT("RECORDS", "CHANGE", 140, 130)),
    ("the little marks", "ledger_c", TT("MARKS", "DISAPPEAR", 150, 120)),
    ("so a name", "r06", NT),
    ("has a portuguese", "r03c", TT("PORTUGUESE", "ROOT", 120, 140)),
    ("and it still", "r08", NT),
    ("no surname", "r11", TT("NO SURNAME", "PROVES IT", 110, 120)),
    ("each family", "table_c", TT("EACH FAMILY", "HAS A STORY", 100, 90)),
    ("does your", "r13", TT("YOUR", "SURNAME?", 150, 130)),
    ("tell us", "r19", NT),
    ("follow", "pear", fol),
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
