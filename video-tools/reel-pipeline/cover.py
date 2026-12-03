"""Reel cover (1080x1920). Keep all text between y=280 and y=1640 so the profile-grid crop (4:5 centre) keeps it.

  python3 cover.py out.jpg <background.jpg> "CHIP TEXT" "LINE1|size|color" "LINE2|size|color" ... [--inset photo.jpg] [--bottom "LINE|size|color" ...]
  colors: yel, cream, coral.  Example:
  python3 cover.py cover.jpg photos/kp_ai12.jpg "OORU KATHE · KUMPALA, THOKKOTTU" "KUMPALA|150|yel" "NAMED AFTER|92|cream" "THIS FLOWER?|92|cream" --bottom "1679 book: offered to|58|cream" 'the god "IXORA"|96|coral'

Cover rules from Praveen: the cover, first frame and first spoken line say the same surprise; use a real recognisable
photo (a bank board, the place, the actual flower) where possible; no emoji in images (they render as boxes).
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
def font(n):
    for p in ("/usr/share/fonts/opentype/inter/" + n, os.path.join(HERE, "fonts", n)):
        if os.path.exists(p): return p
BLACK, BOLD = font("Inter-Black.otf"), font("Inter-Bold.otf")
C = {"yel": (255, 204, 51), "cream": (255, 248, 235), "coral": (255, 99, 72)}
W, H = 1080, 1920

def ctext(d, y, s, size, col, f_path):
    f = ImageFont.truetype(f_path, size)
    while d.textlength(s, font=f) > W - 90: size -= 4; f = ImageFont.truetype(f_path, size)
    x = (W - d.textlength(s, font=f)) / 2
    d.text((x + 4, y + 5), s, font=f, fill=(0, 0, 0)); d.text((x, y), s, font=f, fill=col)
    return y + int(size * 1.1)

args = sys.argv[1:]; out, bgp, chip = args[0], args[1], args[2]
top, bottom, inset, mode = [], [], None, "top"
i = 3
while i < len(args):
    a = args[i]
    if a == "--inset": inset = args[i + 1]; i += 2; continue
    if a == "--bottom": mode = "bottom"; i += 1; continue
    (top if mode == "top" else bottom).append(a); i += 1

im = Image.open(bgp).convert("RGB")
sc = max(W / im.width, H / im.height); im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
x0 = (im.width - W) // 2; y0 = (im.height - H) // 2; im = im.crop((x0, y0, x0 + W, y0 + H))
if inset: im = ImageEnhance.Brightness(im).enhance(0.55)
g = Image.new("L", (1, H))
for y in range(H):
    t = y / H; g.putpixel((0, y), int(225 * (1 - t / 0.42) ** 1.1) if t < 0.42 else (int(220 * ((t - 0.72) / 0.28)) if t > 0.72 else 0))
im = Image.composite(Image.new("RGB", (W, H), (8, 6, 10)), im, g.resize((W, H))); d = ImageDraw.Draw(im)
f = ImageFont.truetype(BOLD, 34); w = d.textlength(chip, font=f); x = (W - w) / 2
d.rounded_rectangle([x - 26, 180, x + w + 26, 240], 30, fill=C["yel"]); d.text((x, 188), chip, font=f, fill=(12, 10, 14))
y = 280
for line in top:
    s, sz, col = line.split("|"); y = ctext(d, y, s, int(sz), C[col], BLACK)
if inset:
    ph = Image.open(inset).convert("RGB"); ph = ph.resize((1000, int(1000 * ph.height / ph.width)), Image.LANCZOS)
    y += 30; d.rounded_rectangle([28, y - 12, 1052, y + ph.height + 12], 16, fill=(250, 244, 232)); im.paste(ph, (40, y)); y += ph.height + 60
else:
    y = 1450
for line in bottom:
    s, sz, col = line.split("|"); y = ctext(d, y, s, int(sz), C[col], BOLD if int(sz) < 70 else BLACK)
im.save(out, quality=95); print(out)
