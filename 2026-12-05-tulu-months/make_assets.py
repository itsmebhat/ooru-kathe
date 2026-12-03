import sys; sys.path.insert(0, "/home/claude/ooru-kathe/video-tools/reel-pipeline")
from images import vertical, card
from PIL import Image, ImageDraw, ImageFont
F = "/home/claude/ooru-kathe/video-tools/reel-pipeline/fonts/"
BL, BO = F + "Inter-Black.otf", F + "Inter-Bold.otf"
YEL, CREAM = (255, 204, 51), (255, 248, 235)
W, H = 1080, 1920
MONTHS = [("PAGGU", "APR – MAY"), ("BESA", "MAY – JUN"), ("KARTELU", "JUN – JUL"), ("AATI", "JUL – AUG"),
          ("SONA", "AUG – SEP"), ("NIRNALA", "SEP – OCT"), ("BONTELU", "OCT – NOV"), ("JARDE", "NOV – DEC"),
          ("PERARDE", "DEC – JAN"), ("PUYINTELU", "JAN – FEB"), ("MAYI", "FEB – MAR"), ("SUGGI", "MAR – APR")]
def bg():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=(int(62 - 30 * t), int(20 - 10 * t), int(14 - 6 * t)))
    d.rounded_rectangle([34, 34, W - 34, H - 34], 40, outline=(255, 204, 51), width=3)
    return im
def txt(d, x, y, s, size, fill, font=BL, anchor="la"):
    d.text((x + 4, y + 5), s, font=ImageFont.truetype(font, size), fill=(0, 0, 0), anchor=anchor)
    d.text((x, y), s, font=ImageFont.truetype(font, size), fill=fill, anchor=anchor)
def mcard(idx, out):
    im = bg(); d = ImageDraw.Draw(im)
    for k, i in enumerate(idx):
        y = 450 + k * 200; n, dt = MONTHS[i]
        d.ellipse([90, y + 18, 90 + 90, y + 18 + 90], fill=YEL); txt(d, 135, y + 63, str(i + 1), 54, (20, 10, 10), BL, "mm")
        txt(d, 215, y, n, 118, YEL); txt(d, 219, y + 125, dt, 54, CREAM, BO)
    im.save(out, quality=93)
def grid(out):
    im = bg(); d = ImageDraw.Draw(im)
    for i, (n, dt) in enumerate(MONTHS):
        c, r = i // 6, i % 6; x = 80 + c * 480; y = 450 + r * 125
        d.ellipse([x, y + 8, x + 56, y + 64], fill=YEL); txt(d, x + 28, y + 36, str(i + 1), 32, (20, 10, 10), BL, "mm")
        txt(d, x + 76, y, n, 56, YEL); txt(d, x + 78, y + 62, dt, 34, CREAM, BO)
    im.save(out, quality=93)
def big(out, lines, sub=None, chip=None):
    im = bg(); d = ImageDraw.Draw(im)
    for s, size, y, col in lines: txt(d, W // 2, y, s, size, col, BL, "ma")
    im.save(out, quality=93)
mcard([0, 1, 2, 3], "photos/m1.jpg"); mcard([4, 5, 6, 7], "photos/m2.jpg"); mcard([8, 9, 10, 11], "photos/m3.jpg")
grid("photos/grid12.jpg")
big("photos/paggu.jpg", [("PAGGU", 230, 520, YEL), ("MONTH 1", 80, 800, CREAM), ("APRIL – MAY", 110, 930, CREAM)])
big("photos/q3.jpg", [("?", 780, 380, YEL), ("3 OF 12", 110, 1130, CREAM)])
im = bg(); d = ImageDraw.Draw(im); jm = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
for i, m in enumerate(jm): txt(d, 200 + (i % 3) * 340, 470 + (i // 3) * 190, m, 110, CREAM, BL, "ma")
im.save("photos/jandec.jpg", quality=93)
big("photos/ask.jpg", [("12", 620, 400, YEL), ("TULU MONTHS", 100, 1060, CREAM)])
bg().save("photos/endbg.jpg", quality=93)
# AI (ChatGPT set, no watermark)
IN = "in/"
vertical(IN + "38b5c968.png", "photos/harvest.jpg"); vertical(IN + "65fe10f0.png", "photos/farmer.jpg")
vertical(IN + "833cb722.png", "photos/diary.jpg"); vertical(IN + "495515dc.png", "photos/rain2.jpg")
vertical(IN + "b183d510.png", "photos/bride.jpg"); vertical(IN + "4b8e6d65.png", "photos/cup.jpg")
# AI (Gemini set: crop the sparkle)
vertical(IN + "bb46d04a.png", "photos/rain1.jpg", 0.07); vertical(IN + "63b7100c.png", "photos/farmer2.jpg", 0.07)
vertical(IN + "367f04ee.png", "photos/grand.jpg", 0.07)
# real
card(IN + "07c3c10d.jpg", "photos/bisu.jpg"); card(IN + "56efc492.jpg", "photos/plate.jpg")
vertical("real/bark1.jpg", "photos/bark.jpg"); vertical("real/kalenja2.jpg", "photos/kal_portrait.jpg")
card("real/kalenja0.jpg", "photos/kal_street.jpg")
print("ok")
