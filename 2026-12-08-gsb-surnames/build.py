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
FIX = {"urukate":"Oorukathe","urukat":"Oorukathe","shanay,":"Shenoy,","malya,":"Mallya,","kamatim,":"Camotim,","kinney":"Kini"}
REP="Representative"; MAP="Old Portuguese map (public domain)"
GOOGLE={"sign_shenoy":REP,"hotel_vithal":REP,"naturals":REP,"map1":MAP,"map2":MAP,"map3":MAP}
AI={"ai01","ai05","ai07","ai08","ai09","ai10","ai11","ai12","ai14","ai15","ai16","ai17","ai18","ai19","end"}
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
 (None,"ai19",TT("YOUR NAME","was your JOB",120,100)),
 ("if you are","sign_shenoy",TT("SHENOY","SHANBHOG · KAMATH",130,70)),
 ("many gsb","ai07",TT("WORK","TITLES",150,150)),
 ("shenoy the","ai18",TT("SHENOY","= CLERK",140,110)),
 ("shanbhog the","ai17",TT("SHANBHOG","= ACCOUNTANT",125,90)),
 ("maybe thats","ai16",TT("WEDDING","BILLS?",140,150)),
 ("prabhu the","ai01",TT("PRABHU","= LORD",150,120)),
 ("kamath link","ai14",TT("KAMATH","= FARM MANAGER",140,80)),
 ("today its","hotel_vithal",TT("KAMATH","HOTELS",140,120)),
 ("and raghunandan","naturals",TT("NATURALS","ICE CREAM",125,100)),
 ("nayak a","ai05",TT("NAYAK","= LEADER",150,110)),
 ("mallya an","ai12",TT("MALLYA","= MAHAL OFFICER",120,70)),
 ("bhat a","ai11",TT("BHAT","= PRIEST",150,120)),
 ("but careful","ai08",TT("PAI · KINI","MORE THAN 1 MEANING",105,60)),
 ("even the","ai10",TT("EXPERTS","DISAGREE",130,120)),
 ("and the portuguese","map1",TT("PORTUGUESE","SPELLING",105,100)),
 ("kamat became","map3",TT("KAMAT","→ CAMOTIM",140,110)),
 ("hegde became","map2",TT("HEGDE","→ EGDO (unverified)",140,70)),
 ("so every","ai19",TT("EVERY NAME","a story",110,100)),
 ("do you","ai15",TT("YOUR","SURNAME?",150,120)),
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
