"""Image prep for Ooru Kathe reels. Output goes to a PHOTOS dir as <key>.jpg, ready for build_reel.py.

  from images import vertical, card
  vertical("ai/img01.png", "PHOTOS/kp_ai01.jpg", crop_bottom=0.07)   # AI 9:16 image; crop_bottom removes the Gemini sparkle
  card("book_page.jpg", "PHOTOS/kp_quote.jpg", box=(x0,y0,x1,y1))     # landscape/real image or text crop:
        full-screen blurred copy as background + the sharp image in a cream frame at y~760.
        Use card() for: book pages, old maps, newspaper lines, small real photos, landscape photos.
        Never letterbox a photo on black: Praveen rejects that as "not reel format".

Tips:
- Text crops: crop to the 1-3 exact lines you want people to read, keep width ~1040 px, frame centre y=760
  so the burned-in captions (lower third) never cover it.
- Real photo with people in front of a board: crop to the board/building.
"""
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw

W, H = 1080, 1920
Image.MAX_IMAGE_PIXELS = None


def vertical(src, out, crop_bottom=0.0):
    im = Image.open(src).convert("RGB")
    if crop_bottom: im = im.crop((0, 0, im.width, int(im.height * (1 - crop_bottom))))
    im.thumbnail((2400, 2400)); im.save(out, quality=93)


def card(src, out, box=None, cy=760, maxw=1040, maxh=700, dark=0.5):
    im = Image.open(src).convert("RGB") if isinstance(src, str) else src
    if box: im = im.crop(box)
    sc = max(W / im.width, H / im.height)
    bg = im.resize((int(im.width * sc) + 2, int(im.height * sc) + 2)).filter(ImageFilter.GaussianBlur(30))
    x0 = (bg.width - W) // 2; y0 = (bg.height - H) // 2
    bg = ImageEnhance.Brightness(bg.crop((x0, y0, x0 + W, y0 + H))).enhance(dark)
    s = min(maxw / im.width, maxh / im.height)
    fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x = (W - fg.width) // 2; y = cy - fg.height // 2
    ImageDraw.Draw(bg).rounded_rectangle([x - 12, y - 12, x + fg.width + 12, y + fg.height + 12], 14, fill=(250, 244, 232))
    bg.paste(fg, (x, y)); bg.save(out, quality=93)
    return bg


def sheet(paths, out, cell=200, cols=9):
    """Contact sheet with file names, to review what you have."""
    rows = (len(paths) + cols - 1) // cols
    sh = Image.new("RGB", (cols * cell, rows * (cell + 16)), "white"); d = ImageDraw.Draw(sh)
    for k, p in enumerate(paths):
        im = Image.open(p); im.thumbnail((cell - 4, cell - 4))
        x, y = (k % cols) * cell, (k // cols) * (cell + 16)
        sh.paste(im, (x + 2, y + 14)); d.text((x + 2, y), p.split("/")[-1][:28], fill="red")
    sh.save(out)
