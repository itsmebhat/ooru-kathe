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
FIX = {"hegade,":"Hegde,","hegade":"Hegde","hegade's":"Heggades","hegades":"Hegdes","aloo":"Alupas'","-pass":"","puncture":"panchayat","burns'":"Bunts","habit,":"have it,","jhavya":"Havyakas,","ka,":"","vokaligas":"Vokkaligas","hunged":"hanged","1800s.":"1800.","kaurur":"Kowdoor","urukhate,":"Ooru Kathe,","halu.":"Haalu.","paalu":"Paalu","kade":"Kade"}
GOOGLE = {"vitla":"Vitla Palace · Flyadnan, CC BY-SA 4.0","inscription":"Old Kannada inscription · Dineshkannambadi, CC BY-SA 3.0","parliament":"Sansad Bhavan · Bill Strong, CC BY-SA 2.0","kowdoor":"Kowdoor","hall_dark":"Representative","hall_red":"Representative"}
AI = {"guttu","basadi","areca","konkani","milk","ledger","british","crowd","a01","a02","a03","a04","a05","a06"}

def TT(a, b="", sa=None, sb=None, sub=False):
    sa = sa or (160 if len(a) <= 9 else 130 if len(a) <= 13 else 105)
    sb = sb or (110 if len(b) <= 14 else 80)
    def f(o):
        if a: o.text(115, a, sa, YEL)
        if b: o.text(115 + sa + 20, b, sb, CREAM, *((B,) if sub else ()))
    return f
def NT(o): pass

S = [
    (None,            "guttu",   TT("HEGDE", "Bunt?", 170, 110)),
    ("jain hegde",    "basadi",  TT("HEGDE", "Jain?", 170, 110)),
    ("havyaka",       "areca",   TT("HEGDE", "Havyaka?", 170, 110)),
    ("saraswat",      "konkani", TT("HEGDE", "Saraswat?", 170, 110)),
    ("same surname",  "hall_dark", TT("SAME NAME", "NOT same family", 140, 90)),
    ("if you",        "a01",     NT),
    ("it starts",     "inscription", TT("PERGADE", "Old Kannada", 160, 100)),
    ("per means",     "hall_red", TT("PER + KADE", "great + boundary", 130, 90)),
    ("pergade became","milk",    TT("PERGADE > HEGGADE", "paalu > HAALU", 95, 100)),
    ("in the",        "a02",     NT),
    ("he collected",  "a03",     NT),
    ("basically",     "ledger",  TT("ONE MAN", "panchayat · tax · court", 160, 75)),
    ("then the",      "a04",     NT),
    ("thats why",     "guttu",   TT("BUNT", "", 170)),
    ("jains",         "basadi",  TT("JAIN", "", 170)),
    ("havyakas",      "areca",   TT("HAVYAKA", "", 160)),
    ("saraswat",      "konkani", TT("SARASWAT", "& VOKKALIGA", 140, 100)),
    ("some",          "vitla",   TT("KINGS!", "Heggades of Vitla", 170, 90)),
    ("but the",       "a05",     NT),
    ("the last",      "british", TT("RAVIVARMA", "HEGGADE · hanged 1800", 140, 80)),
    ("from the",      "parliament", TT("LOK SABHA", "SPEAKER 1977-80", 140, 100)),
    ("one hegde",     "kowdoor", TT("K. S. HEGDE", "from KOWDOOR", 130, 110)),
    ("two hegdes",    "a06",     NT),
    ("which hegde",   "crowd",   TT("WHICH HEGDE", "are YOU?", 120, 120)),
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
