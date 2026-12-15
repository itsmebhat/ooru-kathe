"""Ooru Kathe reel renderer (1080x1920).
Used by build_reel.py. Captions use the "Inter Black" font: install it (fonts-inter, or copy fonts/ to ~/.fonts and run fc-cache).
Full-bleed photo per scene (slow zoom) + fading text overlay + crossfades + word captions + progress bar."""
import json, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

W, H, FPS, XF = 1080, 1920, 30, 0.35
_HERE = os.path.dirname(os.path.abspath(__file__))
def _font(name):
    for p in ("/usr/share/fonts/opentype/inter/" + name, os.path.join(_HERE, "fonts", name)):
        if os.path.exists(p): return p
    raise SystemExit("Font missing: " + name)
BLACK = _font("Inter-Black.otf")
BOLD = _font("Inter-Bold.otf")
YEL, CREAM, INK, CORAL = (255, 204, 51), (255, 248, 235), (12, 10, 14), (255, 99, 72)
PH = "photos/"
WORK = "v3"; os.makedirs(WORK, exist_ok=True)

def F(p, s): return ImageFont.truetype(p, s)

def cover(path, w, h, sepia=False, crop=None):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    im = im.crop((x, y, x + w, y + h))
    if sepia:
        g = ImageOps.autocontrast(im.convert("L"), cutoff=1)
        im = ImageOps.colorize(g, (35, 24, 15), (245, 226, 190))
    return im

def background(path, sepia=False, crop=None):
    """Photo bg at 1.12x for zoom room, graded and darkened top/bottom for legibility."""
    bw, bh = int(W * 1.12), int(H * 1.12)
    im = cover(path, bw, bh, sepia, crop)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = ImageEnhance.Color(im).enhance(1.1 if not sepia else 1)
    # gradient shade: dark top band (titles) and bottom band (captions)
    sh = Image.new("L", (bw, bh)); d = ImageDraw.Draw(sh)
    for y in range(bh):
        t = y / bh
        a = 0
        if t < 0.42: a = int(175 * (1 - t / 0.42) ** 1.3)
        if t > 0.55: a = max(a, int(210 * ((t - 0.55) / 0.45) ** 1.2))
        d.line([(0, y), (bw, y)], fill=a)
    dark = Image.new("RGB", (bw, bh), (8, 6, 10))
    im = Image.composite(dark, im, sh)
    # vignette
    v = Image.new("L", (bw, bh), 0); ImageDraw.Draw(v).ellipse([-bw * .25, -bh * .15, bw * 1.25, bh * 1.15], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(im, dark, v)
    return im

class Overlay:
    def __init__(self):
        self.im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)

    def text(self, y, s, size, fill=CREAM, font=BLACK, maxw=W - 120, shadow=True):
        f = F(font, size)
        while self.d.textlength(s, font=f) > maxw: size -= 4; f = F(font, size)
        x = (W - self.d.textlength(s, font=f)) / 2
        if shadow:
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((x, y + 6), s, font=f, fill=(0, 0, 0, 170))
            self.im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        self.d.text((x, y), s, font=f, fill=fill)
        return y + size * 1.12

    def chip(self, y, s, bg=YEL, fg=INK, size=38):
        f = F(BOLD, size); w = self.d.textlength(s, font=f) + 56
        self.d.rounded_rectangle([(W - w) / 2, y, (W + w) / 2, y + size + 34], (size + 34) // 2, fill=bg)
        self.d.text(((W - w) / 2 + 28, y + 15), s, font=f, fill=fg)

    def glass(self, box, r=36):
        x0, y0, x1, y1 = box
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        d.rounded_rectangle(box, r, fill=(10, 10, 16, 150), outline=(255, 255, 255, 70), width=3)
        d.rounded_rectangle([x0 + 30, y0, x0 + 150, y0 + 8], 4, fill=YEL + (255,))
        self.im.alpha_composite(layer)

    def name_card(self, y, lang, name):
        self.glass([90, y, W - 90, y + 300])
        self.text(y + 48, lang.upper(), 46, (230, 220, 200), BOLD, shadow=False)
        self.text(y + 118, name.upper(), 132, YEL, maxw=W - 260, shadow=False)

    def credit(self, s):
        f = F(BOLD, 22)
        self.d.text((W - 40 - self.d.textlength(s, font=f), H - 70), s, font=f, fill=(255, 255, 255, 120))

# ---------- scenes: (photo, sepia, builder) ----------
def sc_hook(o):
    o.chip(170, "OORU KATHE  ·  MANGALURU EP 01")
    o.text(300, "WHAT'S THIS", 128); o.text(440, "CITY CALLED?", 128, YEL)
def sc_options(o):
    for i, (n, c) in enumerate([("MANGALURU?", CREAM), ("MANGALORE?", CREAM), ("KUDLA?", YEL), ("KODIYAL?", CREAM)]):
        o.text(230 + i * 150, n, 112, c)
def sc_twist(o):
    o.chip(200, "PLOT TWIST", CORAL, CREAM)
    o.text(330, "ALL OF THEM", 124); o.text(470, "ARE CORRECT", 124, YEL)
def sc_six(o):
    o.text(150, "6", 400, YEL); o.text(600, "NAMES  ·  6 LANGUAGES", 70)
def sc_tulu(o):
    o.name_card(180, "Tulu", "Kudla"); o.name_card(520, "Konkani", "Kodiyal")
def sc_beary(o):
    o.name_card(180, "Beary", "Maikal"); o.name_card(520, "Malayalam", "Mangalapuram")
def sc_british(o):
    o.chip(200, "ENGLISH"); o.text(320, "MANGALORE", 140); o.text(490, "the British-era name", 58, (235, 225, 205), BOLD)
def sc_govt(o):
    o.chip(200, "KANNADA  ·  OFFICIAL"); o.text(320, "MANGALURU", 140, YEL)
    o.glass([250, 500, W - 250, 600], 50); o.text(522, "MOSTLY IN GOVT FILES", 44, CREAM, BOLD, shadow=False)
def sc_always(o):
    o.chip(170, "HAMPANKATTE  ·  1901"); o.text(300, "KUDLA.", 190, YEL); o.text(510, "ALWAYS.", 120)
def sc_outro(o):
    o.text(220, "1 CITY", 130); o.text(370, "6 NAMES", 130, YEL); o.text(520, "0 CONFUSION", 110)
    o.chip(720, "FOLLOW @OORUKATHE", YEL, INK, 40)

SCENES = [
    ("photo:1572536872600-0a752fb9ee5e.jpg", False, None, sc_hook),
    ("photo:1622173324953-adb598835e7a.jpg", False, None, sc_options),
    ("photo:1586076900425-c57ea60642b7.jpg", False, None, sc_twist),
    ("photo:1635789219383-26b7e11c870e.jpg", False, None, sc_six),
    ("photo:1661532159510-a1825199ac34.jpg", False, None, sc_tulu),
    ("photo:1582863864624-086661e5a143.jpg", False, None, sc_beary),
    ("photo:1602498014594-5acf3888f111.jpg", False, None, sc_british),
    ("photo:1572885891571-446f74aef079.jpg", False, None, sc_govt),
    ("oldphotos/hampankatte_1901.jpg", True, (8, 8, 560, 330), sc_always),
    ("photo:1637579914232-8e436086f09c.jpg", False, None, sc_outro),
]
CUES = ["okay", "mangaluru", "plot", "this", "tulu", "the", "the", "and", "but", "one"]

def scene_starts(words):
    ws = [w["w"].lower().strip(".,?!") for w in words]; out, i = [], 0
    for c in CUES:
        while ws[i] != c: i += 1
        out.append(max(0, words[i]["s"] - 0.12)); i += 1
    out[0] = 0
    return out

def run(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

def ass_time(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"

def captions(words, out, total):
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w["w"][-1] in ".,?!": groups.append(cur); cur = []
    if cur: groups.append(cur)
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,6,4,2,60,60,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    L = []
    for gi, g in enumerate(groups):
        end = min(groups[gi + 1][0]["s"] if gi + 1 < len(groups) else total, g[-1]["e"] + 0.5)
        for wi, w in enumerate(g):
            ws = w["s"] if wi else g[0]["s"]
            we = g[wi + 1]["s"] if wi + 1 < len(g) else end
            def _t(x):
                u = x["w"].upper()
                return "{\\fs62}" + u + "{\\fs88}" if len(u) > 13 else u
            txt = " ".join(("{\\c&H33CCFF&\\fscx112\\fscy112}" + _t(x) + "{\\c&HFFFFFF&\\fscx100\\fscy100}") if j == wi else _t(x) for j, x in enumerate(g))
            L.append(f"Dialogue: 0,{ass_time(ws)},{ass_time(we)},Cap,,0,0,0,,{txt}")
    open(out, "w").write(head + "\n".join(L) + "\n")

def main(voice, words_path, out, speed=1.1):
    fast = f"{WORK}/voice_fast.mp3"
    run("-i", voice, "-af", f"atempo={speed}", "-b:a", "192k", fast)
    words = json.load(open(words_path))
    for w in words: w["s"] = round(w["s"] / speed, 3); w["e"] = round(w["e"] / speed, 3)
    total = dur(fast) + 0.5
    starts = scene_starts(words)
    n = len(SCENES); clips = []
    for i, (src, sep, crop, build) in enumerate(SCENES):
        st = starts[i]; en = starts[i + 1] if i + 1 < n else total
        length = en - st + (XF if i + 1 < n else 0)
        path = PH + src[6:] if src.startswith("photo:") else src
        bg = f"{WORK}/bg{i}.png"; ov = f"{WORK}/ov{i}.png"
        background(path, sep, crop).save(bg)
        o = Overlay(); build(o); o.im.save(ov)
        frames = round(length * FPS)
        zin = i % 2 == 0  # alternate push-in / pull-out
        zm = os.environ.get("ZMODE", "alt")
        if zm == "in": z = f"1+0.22*on/{frames}"
        elif zm == "out": z = f"1.20-0.20*on/{frames}"
        else: z = f"1+0.10*on/{frames}" if zin else f"1.10-0.10*on/{frames}"
        clip = f"{WORK}/c{i}.mp4"
        run("-loop", "1", "-i", bg, "-loop", "1", "-i", ov, "-filter_complex",
            f"[0]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}[b];"
            f"[1]format=rgba,fade=in:st=0.15:d=0.35:alpha=1[t];[b][t]overlay=0:0:shortest=1,format=yuv420p",
            "-frames:v", str(frames), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", clip)
        clips.append((clip, length))
    # crossfade chain
    inputs, fc, prev, off = [], [], "0:v", 0.0
    for c, _ in clips: inputs += ["-i", c]
    for i in range(1, n):
        off += clips[i - 1][1] - XF
        lab = f"x{i}"
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[{lab}]")
        prev = lab
    captions(words, f"{WORK}/cap.ass", total)
    # progress bar + captions
    fc.append(f"[{prev}]ass={WORK}/cap.ass,drawbox=x=0:y=0:w=iw:h=10:color=black@0.35:t=fill,"
              f"drawbox=x=0:y=0:w='iw*t/{total:.3f}':h=10:color=0xFFCC33:t=fill[v]")
    run(*inputs, "-i", fast, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", f"{n}:a",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", out)
    print("done", out, dur(out))

if __name__ == "__main__":
    main(*sys.argv[1:4])
