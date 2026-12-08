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
PHOTOS = "p/"
FIX = {"urukate":"Oorukathe","urukat":"Oorukathe","katpadi?":"Katpady?","mattugula,":"Mattu Gulla,","prinjal,":"brinjal,"}
WEB="Web photo"
GOOGLE={"sign":WEB,"junction":WEB,"gulla":WEB,"gulla2":WEB,"plate":WEB,"aerial":"Aerial: Drone Acharaya (web)","kambala":"Rayabhari, CC BY-SA 3.0, Wikimedia"}
AI={"ai01","ai02","ai03","ai04","ai05","ai06","ai07","ai08","ai09","ai10","ai11","ai12","end"}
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
 (None,"ai11",TT("KATPADY","= TIED DOWN",150,100)),
 ("but what","ai01",TT("BUT WHAT","was TIED?",120,120)),
 ("yes the","sign",TT("KATPADY","UDUPI HIGHWAY",150,70)),
 ("first the","ai02",TT("KATTU","= TIE (Tulu)",150,90)),
 ("so katpady","junction",TT("KATPADY","= TIE IT DOWN",150,70)),
 ("and an","ai04",TT("OLDER NAME","BANDHANAPURA",95,80)),
 ("bandhana means","ai10",TT("BANDHANA","= BINDING",125,100)),
 ("two different","ai05",TT("2 LANGUAGES","same idea",105,100)),
 ("so what","ai03",TT("SO WHAT","was TIED?",125,120)),
 ("the local","ai07",TT("LOCAL","LEGEND",150,130)),
 ("a horse","ai12",TT("A HORSE","at a junction",130,90)),
 ("honest part","ai04",TT("HONEST","PART",150,150)),
 ("so today","ai08",TT("LOCAL STORY","not proof",105,100)),
 ("what is","aerial",TT("WHAT IS","REAL?",140,150)),
 ("mattugulla","gulla",TT("MATTU GULLA","brinjal",110,100)),
 ("the famous","gulla2",TT("FAMOUS","BRINJAL",140,120)),
 ("jasmine and","plate",TT("JASMINE","MALLIGE",150,110)),
 ("kambala","kambala",TT("KAMBALA","",150)),
 ("who first","ai06",TT("WHO TOLD","YOU?",130,150)),
 ("is there","ai09",TT("A SPOT","for it?",140,130)),
 ("comment below","ai12",TT("COMMENT","BELOW",140,130)),
 ("follow","end",fol),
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
