import os, math
from playwright.sync_api import sync_playwright
from PIL import Image

W, H, N = 1080, 1350, 9
D = '/home/claude/work/bari-carousel'
FP = f'file://{D}/node_modules/@fontsource'

DARK1, DARK2 = '#4a1e1b', '#34130f'
CREAM, CREAM2 = '#fdf3e1', '#f3dfb8'
GOLD, MAR, GREEN, RUST = '#f1c76e', '#512622', '#34503a', '#b5603c'

def X(k, x=0):  # global x
    return k * W + x

css = f"""
@font-face{{font-family:PF;font-weight:700;src:url({FP}/playfair-display/files/playfair-display-latin-700-normal.woff2)}}
@font-face{{font-family:PF;font-weight:900;src:url({FP}/playfair-display/files/playfair-display-latin-900-normal.woff2)}}
@font-face{{font-family:PF;font-weight:700;font-style:italic;src:url({FP}/playfair-display/files/playfair-display-latin-700-italic.woff2)}}
@font-face{{font-family:PF;font-weight:400;font-style:italic;src:url({FP}/playfair-display/files/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:IN;font-weight:400;src:url({FP}/inter/files/inter-latin-400-normal.woff2)}}
@font-face{{font-family:IN;font-weight:600;src:url({FP}/inter/files/inter-latin-600-normal.woff2)}}
@font-face{{font-family:IN;font-weight:800;src:url({FP}/inter/files/inter-latin-800-normal.woff2)}}
@font-face{{font-family:KN;font-weight:700;src:url({FP}/noto-sans-kannada/files/noto-sans-kannada-kannada-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W*N}px;height:{H}px;overflow:hidden}}
#root{{position:relative;width:{W*N}px;height:{H}px;overflow:hidden;font-family:IN,sans-serif;
 background:linear-gradient(90deg,
  {DARK1} 0, {DARK1} {X(3,-140)}px, {CREAM} {X(3,140)}px,
  {CREAM} {X(6,-140)}px, {DARK1} {X(6,140)}px, {DARK1} {W*N}px);}}
#glow{{position:absolute;inset:0;background:
  radial-gradient(900px 700px at {X(0,900)}px 200px, rgba(255,170,90,.22), transparent 70%),
  radial-gradient(900px 700px at {X(7,300)}px 1100px, rgba(255,170,90,.18), transparent 70%),
  radial-gradient(1000px 800px at {X(4,540)}px 300px, rgba(255,255,255,.55), transparent 70%);}}
#grain{{position:absolute;inset:0;opacity:.10;mix-blend-mode:multiply;pointer-events:none}}
.a{{position:absolute}}
.pf{{font-family:PF,serif;font-weight:700;line-height:1.02;letter-spacing:-.5px}}
.it{{font-style:italic;font-weight:400}}
.chip{{font-weight:800;font-size:27px;letter-spacing:5px;text-transform:uppercase}}
.body{{font-size:42px;line-height:1.32;font-weight:400}}
.kn{{font-family:KN,sans-serif;font-weight:700}}
.dk{{color:{CREAM}}} .lt{{color:{MAR}}}
.box{{position:absolute;border-radius:14px;text-align:center;font-weight:800;font-size:32px;letter-spacing:2px;padding-top:22px}}
.box small{{display:block;font-weight:600;font-size:34px;letter-spacing:0;margin-top:6px}}
.foot{{font-weight:800;font-size:28px;letter-spacing:1px}}
"""

els = []
def add(s): els.append(s)


def bgphoto(k, name, op, light=False, pos='center'):
    flt = 'saturate(.85)' if light else 'brightness(.75) saturate(.9)'
    add(f'<img class="a" src="file://{D}/ai/{name}.jpg" style="left:{X(k)}px;top:0;width:{W}px;height:{H}px;object-fit:cover;object-position:{pos};opacity:{op};filter:{flt};'
        f'-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 170px,#000 {W-170}px,transparent {W}px);mask-image:linear-gradient(90deg,transparent 0,#000 170px,#000 {W-170}px,transparent {W}px)"/>')
    c = MAR if light else CREAM
    add(f'<div class="a" style="left:{X(k,W-110-240)}px;top:1236px;width:240px;text-align:right;font-size:19px;letter-spacing:3px;font-weight:600;color:{c};opacity:.6">ILLUSTRATION</div>')
bgphoto(1,'house',.42)
bgphoto(3,'elders',.20,True)
bgphoto(4,'ajji',.22,True)
bgphoto(6,'pillars',.45)
bgphoto(7,'shrine',.34)
bgphoto(8,'chest',.45)

# ---------- continuous thread ----------
path = f"M0 1205 "
for k in range(N):
    x0 = k * W
    sgn = -1 if k % 2 == 0 else 1
    path += f"C {x0+270} {1205+sgn*30}, {x0+810} {1205-sgn*30}, {x0+W} 1205 "
add(f'''<svg class="a" style="left:0;top:0" width="{W*N}" height="{H}" viewBox="0 0 {W*N} {H}">
<defs><linearGradient id="tg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W*N}" y2="0">
<stop offset="0" stop-color="{GOLD}"/><stop offset="{(3*W-140)/(W*N)}" stop-color="{GOLD}"/>
<stop offset="{(3*W+140)/(W*N)}" stop-color="{RUST}"/><stop offset="{(6*W-140)/(W*N)}" stop-color="{RUST}"/>
<stop offset="{(6*W+140)/(W*N)}" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient></defs>
<path d="{path}" fill="none" stroke="url(#tg)" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 0"/>
</svg>''')
for k in range(N):
    cx, cy = k * W + 540, 1205
    light = 3 <= k <= 5
    fill = RUST if light else GOLD
    tc = CREAM if light else DARK2
    add(f'<div class="a" style="left:{cx-23}px;top:{cy-23}px;width:46px;height:46px;border-radius:50%;background:{fill};'
        f'color:{tc};font-weight:800;font-size:24px;text-align:center;line-height:46px">{k+1}</div>')

# footers
for k in range(N):
    light = 3 <= k <= 5
    c = MAR if light else CREAM
    add(f'<div class="a foot" style="left:{X(k,110)}px;top:1280px;color:{c}">@oorukathe</div>')
    add(f'<div class="a foot" style="left:{X(k,W-110-200)}px;top:1280px;width:200px;text-align:right;color:{c};opacity:.8">{k+1} / {N}</div>')

def chip(k, text, light=False, right=None):
    c = RUST if light else GOLD
    add(f'<div class="a chip" style="left:{X(k,110)}px;top:78px;color:{c}">&#9670;&nbsp; {text}</div>')
    if right:
        add(f'<div class="a chip" style="left:{X(k,W-110-300)}px;width:300px;text-align:right;top:78px;color:{c};font-size:24px">{right}</div>')

# ---------- S1 hook ----------
add(f'<div class="a kn" style="left:{X(0,500)}px;top:560px;font-size:520px;line-height:1;color:{GOLD};opacity:.10;white-space:nowrap">ಬರಿ</div>')
chip(0, 'Tulunadu · Family history')
add(f'<img class="a" src="file://{D}/leaf2.png" style="left:{X(0,-120)}px;top:140px;width:1270px;transform:rotate(-3.5deg);filter:drop-shadow(0 18px 26px rgba(0,0,0,.55))"/>')
add(f'<img class="a" src="file://{D}/leaf1.png" style="left:{X(0,-60)}px;top:268px;width:1230px;transform:rotate(-1.4deg);filter:drop-shadow(0 16px 24px rgba(0,0,0,.5))"/>')
add(f'<div class="a" style="left:{X(0,110)}px;top:420px;font-size:20px;letter-spacing:1px;color:{CREAM};opacity:.75">Palm-leaf manuscript in Kannada · Ananda Devaraj, Wikimedia Commons, CC BY-SA 4.0</div>')
add(f'<div class="a pf dk" style="left:{X(0,110)}px;top:478px;font-size:160px;width:900px;color:{CREAM}">Bari<br><span class="it" style="color:{GOLD}">tappunu.</span></div>')
add(f'<div class="a body dk" style="left:{X(0,110)}px;top:840px;width:820px;font-size:44px;line-height:1.28">Two Tulu words elders say before a wedding can go ahead.</div>')
add(f'<div class="a" style="left:{X(0,110)}px;top:1010px;width:600px;border-top:3px solid {GOLD};padding-top:20px;color:{CREAM};font-size:38px;line-height:1.28;font-weight:600">'
    f'Gotra or Bari?<br><span style="color:{GOLD}">Which did your elders ask?</span></div>')
add(f'<div class="a" style="left:{X(0,770)}px;top:1070px;width:300px;height:76px;border-radius:38px;background:{GOLD};color:{DARK2};font-weight:800;font-size:30px;letter-spacing:4px;line-height:76px;padding-left:34px">SWIPE</div>')
add(f'<svg class="a" style="left:{X(0,930)}px;top:1070px" width="260" height="76"><path d="M0 38 H210 M180 12 L218 38 L180 64" fill="none" stroke="{DARK2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------- S2 definitions ----------
chip(1, 'The two words')
add(f'<div class="a pf dk" style="left:{X(1,110)}px;top:150px;font-size:96px;width:860px">Alike on paper.<br><span class="it" style="color:{GOLD}">Counted differently.</span></div>')
def card(k, x, y, w, h, head, hc, kn, rows, bg):
    add(f'<div class="a" style="left:{X(k,x)}px;top:{y}px;width:{w}px;height:{h}px;border-radius:22px;background:{bg};overflow:hidden">'
        f'<div style="background:{hc};color:{CREAM};padding:24px 34px;display:flex;justify-content:space-between;align-items:center">'
        f'<span style="font-weight:800;font-size:38px;letter-spacing:4px">{head}</span><span class="kn" style="font-size:50px;line-height:1">{kn}</span></div>'
        f'<div style="padding:30px 34px;color:{MAR}">{rows}</div></div>')
def rows(*pairs):
    return ''.join(f'<div style="font-size:26px;font-weight:800;letter-spacing:2px;color:{RUST};margin-top:18px">{a}</div>'
                   f'<div style="font-size:40px;line-height:1.2;font-weight:600;margin-top:6px">{b}</div>' for a, b in pairs)
card(1, 110, 520, 420, 560, 'GOTRA', MAR, 'ಗೋತ್ರ', rows(('LINEAGE', 'Linked to a rishi'), ('PASSES FROM', 'Appa to child'), ('EXAMPLE', 'Kashyapa')), CREAM)
card(1, 550, 520, 420, 560, 'BARI', GREEN, 'ಬರಿ', rows(('LINEAGE', 'A Tulu clan'), ('PASSES FROM', 'Amma to child, in Aliyasantana families'), ('EXAMPLE', 'Bangera')), CREAM)
add(f'<div class="a" style="left:{X(1,110)}px;top:1096px;width:860px;color:{CREAM};opacity:.85;font-size:29px;line-height:1.3">Some families trace Bari through the father. Rules varied by family and community.</div>')

# ---------- S3 record ----------
chip(2, 'The record · 1891')
add(f'<div class="a pf dk" style="left:{X(2,110)}px;top:150px;font-size:100px;width:860px">A Tulu man<br><span class="it" style="color:{GOLD}">wrote it down.</span></div>')
add(f'<div class="a body dk" style="left:{X(2,110)}px;top:445px;width:860px;font-size:38px">Mundappa Bangera compared <b>Bali</b> with <b>Gotra</b>. The book spells it Bali.</div>')
add(f'<div class="a" style="left:{X(2,70)}px;top:600px;width:940px;padding:18px;background:{CREAM};border-radius:18px;box-shadow:0 20px 60px rgba(0,0,0,.45);transform:rotate(-1.2deg)">'
    f'<div style="background:{MAR};color:{GOLD};display:inline-block;font-weight:800;font-size:23px;letter-spacing:3px;padding:9px 18px;border-radius:7px;margin-bottom:14px">LOOK AT THE HIGHLIGHTED LINES</div>'
    f'<img src="file://{D}/q_gotra.jpg" style="width:100%;display:block;border-radius:6px"/>'
    f'<div style="color:{MAR};font-weight:800;font-size:25px;margin-top:14px;letter-spacing:.5px">Thurston and Rangachari, Vol. I, p. 164 (1909)</div></div>')
add(f'<div class="a body dk" style="left:{X(2,110)}px;top:1015px;width:760px;font-size:36px;line-height:1.3">Bali comes from the mother. Gotra, <i>always</i> the father.</div>')

# stamp crossing seam 3|4
add(f'<div class="a" style="left:{X(3,-105)}px;top:960px;width:210px;height:210px;border-radius:50%;background:{GOLD};border:6px solid {DARK1};'
    f'display:flex;flex-direction:column;align-items:center;justify-content:center;color:{DARK2};transform:rotate(-8deg);box-shadow:0 10px 30px rgba(0,0,0,.35)">'
    f'<div style="font-size:21px;font-weight:800;letter-spacing:3px">REPORT OF</div><div class="pf" style="font-size:44px;line-height:1.05;font-weight:900;text-align:center">Malabar<br>1891</div></div>')

# ---------- S4 koodu ----------
chip(3, 'The wider rule', light=True)
add(f'<div class="a pf lt" style="left:{X(3,150)}px;top:150px;font-size:98px;width:820px">It went wider<br><span class="it" style="color:{RUST}">than one Bari.</span></div>')
add(f'<div class="a" style="left:{X(3,100)}px;top:445px;width:880px;padding:16px;background:#fffaf0;border-radius:16px;box-shadow:0 14px 40px rgba(80,40,20,.25)">'
    f'<img src="file://{D}/q_boy.jpg" style="width:100%;display:block;border-radius:5px"/>'
    f'<div style="color:{MAR};font-weight:800;font-size:22px;margin-top:10px">p. 164 (1909), same page</div></div>')
def rule(k, x, y, no, txt):
    add(f'<div class="a" style="left:{X(k,x)}px;top:{y}px;width:820px;display:flex;align-items:center;gap:24px">'
        f'<div style="min-width:64px;height:64px;border-radius:50%;background:{MAR};color:{GOLD};font-weight:800;font-size:32px;text-align:center;line-height:64px">{no}</div>'
        f'<div style="color:{MAR};font-size:40px;font-weight:600;line-height:1.2">{txt}</div></div>')
rule(3, 150, 740, '1', 'Same Bari: no marriage')
rule(3, 150, 860, '2', 'Allied <i>koodu</i> Baris: also no')
rule(3, 150, 980, '3', "Father's brother's daughter: no, even with a different Bari")

# ---------- S5/S6 Ajji tree spanning seam ----------
chip(4, 'The family tree', light=True)
add(f'<div class="a pf lt" style="left:{X(4,110)}px;top:150px;font-size:104px;width:860px">One Ajji.<br><span class="it" style="color:{RUST}">Two grandchildren.</span></div>')
chip(5, 'The twist', light=True)
add(f'<div class="a pf lt" style="left:{X(5,110)}px;top:150px;font-size:104px;width:860px">Same Ajji.<br><span class="it" style="color:{RUST}">Different Baris.</span></div>')
# lines (global svg)
ln = MAR
tree = f'''<svg class="a" style="left:0;top:0" width="{W*N}" height="{H}" viewBox="0 0 {W*N} {H}" fill="none" stroke="{ln}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
<path d="M{X(4,275)} 640 V 700"/>
<path d="M{X(4,275)} 780 V 900"/>
<path d="M{X(4,440)} 585 H {X(5,280)} V 700" stroke-dasharray="3 16"/>
<path d="M{X(5,280)} 780 V 900" stroke-dasharray="3 16"/>
</svg>'''
add(tree)
def tbox(k, x, y, w, h, t, s, fill, tc, sc, border=None):
    b = f'border:4px solid {border};' if border else ''
    add(f'<div class="a" style="left:{X(k,x)}px;top:{y}px;width:{w}px;height:{h}px;border-radius:16px;background:{fill};{b}text-align:center;padding-top:16px">'
        f'<div style="color:{tc};font-weight:800;font-size:30px;letter-spacing:3px">{t}</div>'
        f'<div style="color:{sc};font-weight:600;font-size:34px;margin-top:4px">{s}</div></div>')
tbox(4, 110, 510, 330, 130, 'AJJI', 'Her Bari', MAR, CREAM, GOLD)
tbox(4, 110, 700, 330, 120, 'DAUGHTER', "Ajji's Bari", '#ecd9ad', MAR, MAR, MAR)
tbox(4, 110, 900, 330, 130, 'HER CHILD', "Ajji's Bari", GREEN, CREAM, GOLD)
add(f'<div class="a" style="left:{X(4,520)}px;top:690px;width:460px;color:{MAR};font-size:40px;line-height:1.3;font-weight:600">Her daughter passes it on to <u style="text-decoration-color:{RUST};text-underline-offset:6px">her own child</u>.</div>')
add(f'<div class="a" style="left:{X(4,520)}px;top:880px;width:460px;color:{RUST};font-size:36px;line-height:1.3;font-weight:800">And her son’s child? Swipe &rarr;</div>')
tbox(5, 110, 700, 340, 120, 'SON', "Ajji's Bari", '#ecd9ad', MAR, MAR, MAR)
tbox(5, 110, 900, 340, 150, 'HIS CHILD', "Own Amma's Bari", '#fffaf0', MAR, RUST, RUST)
add(f'<div class="a" style="left:{X(5,500)}px;top:660px;width:470px;color:{MAR};font-size:42px;line-height:1.3;font-weight:600">His child takes <b>their own Amma’s</b> Bari. Not Ajji’s.</div>')
add(f'<div class="a" style="left:{X(5,500)}px;top:900px;width:470px;color:{RUST};font-size:36px;line-height:1.3;font-weight:800">Under this custom, Bari moves through the women.</div>')
add(f'<div class="a" style="left:{X(5,110)}px;top:455px;width:860px;color:{MAR};font-size:38px;font-weight:600;opacity:.9">Which cousin carries Ajji’s Bari?</div>')

# ---------- S7 communities ----------
chip(6, 'Not one community')
add(f'<div class="a pf dk" style="left:{X(6,110)}px;top:150px;font-size:98px;width:860px">Not one<br><span class="it" style="color:{GOLD}">community’s word.</span></div>')
cx, cy = X(6, 540), 650
nodes = [('BUNT', -330, -180), ('BILLAVA', 330, -180), ('MOGAVEERA', -350, 40), ('GOWDA', 350, 40), ('KORAGA', -330, 250), ('TULU BRAHMIN', 330, 250)]
svg = f'<svg class="a" style="left:0;top:0" width="{W*N}" height="{H}" viewBox="0 0 {W*N} {H}" stroke="{GOLD}" stroke-width="3" opacity=".55" fill="none">'
for _, dx, dy in nodes:
    svg += f'<path d="M{cx} {cy} L{cx+dx*0.62} {cy+dy*0.62}"/>'
add(svg + '</svg>')
add(f'<div class="a" style="left:{cx-105}px;top:{cy-105}px;width:210px;height:210px;border-radius:50%;background:{GOLD};color:{DARK2};text-align:center;box-shadow:0 0 0 14px rgba(241,199,110,.2)">'
    f'<div class="kn" style="font-size:78px;line-height:1.1;margin-top:20px">ಬರಿ</div><div style="font-weight:800;font-size:30px;letter-spacing:4px">BARI</div></div>')
for t, dx, dy in nodes:
    w = 240 if t != 'TULU BRAHMIN' else 270
    add(f'<div class="a" style="left:{cx+dx-w/2}px;top:{cy+dy-36}px;width:{w}px;height:72px;border-radius:36px;border:3px solid {GOLD};background:{DARK2};color:{CREAM};font-weight:800;font-size:25px;letter-spacing:2px;text-align:center;line-height:66px">{t}</div>')
add(f'<div class="a body dk" style="left:{X(6,110)}px;top:985px;width:860px;font-size:35px;line-height:1.3">A Tulu researcher notes Banger or Banga is common to many Tulu communities. Koraga <i>Paddyanar</i> is seen as its equal.</div>')

# ---------- S8 timeline ----------
chip(7, 'Then and now')
add(f'<div class="a pf dk" style="left:{X(7,110)}px;top:150px;font-size:100px;width:860px">Old custom.<br><span class="it" style="color:{GOLD}">Recent law.</span></div>')
tl = [('10th century', 'Earliest known inscription on Aliyasantana'), ('1891', 'Bangera’s memo to the Malabar Marriage Commission'),
      ('1909', 'Thurston prints it in Castes and Tribes'), ('1959', 'Madras Aliyasantana Act changes the law')]
add(f'<div class="a" style="left:{X(7,138)}px;top:520px;width:4px;height:450px;background:{GOLD};opacity:.6"></div>')
for i, (yr, tx) in enumerate(tl):
    y = 490 + i * 148
    add(f'<div class="a" style="left:{X(7,124)}px;top:{y+16}px;width:32px;height:32px;border-radius:50%;background:{GOLD}"></div>')
    add(f'<div class="a" style="left:{X(7,190)}px;top:{y}px;width:780px"><div style="color:{GOLD};font-weight:800;font-size:38px">{yr}</div>'
        f'<div style="color:{CREAM};font-size:33px;line-height:1.22;margin-top:2px">{tx}</div></div>')
add(f'<div class="a" style="left:{X(7,110)}px;top:1095px;width:860px;color:{CREAM};opacity:.8;font-size:28px;line-height:1.3">The popular Bhutala Pandya story (77 AD) has no historical backing.</div>')

# ---------- S9 CTA ----------
chip(8, 'Your turn')
add(f'<div class="a pf dk" style="left:{X(8,110)}px;top:150px;font-size:130px;width:860px">Gotra<br><span class="it" style="color:{GOLD}">or Bari?</span></div>')
add(f'<div class="a body dk" style="left:{X(8,110)}px;top:520px;width:860px;font-size:48px;line-height:1.28">Which one did <b>your</b> elders ask for?</div>')
cta = [('COMMENT', 'your Bari below'), ('SAVE', 'for the next wedding talk'), ('SEND', 'to your Ajji’s side of the family')]
for i, (a, b) in enumerate(cta):
    y = 680 + i * 105
    add(f'<div class="a" style="left:{X(8,110)}px;top:{y}px;width:860px;height:84px;border-radius:42px;border:3px solid {GOLD};color:{CREAM};font-size:34px;line-height:78px;padding-left:36px">'
        f'<span style="color:{GOLD};font-weight:800;letter-spacing:3px">{a}</span> &nbsp;{b}</div>')
add(f'<div class="a" style="left:{X(8,110)}px;top:1010px;width:860px;color:{CREAM};opacity:.7;font-size:22px;line-height:1.35">'
    'Sources: Thurston and Rangachari, Castes and Tribes of Southern India, Vol. I (1909, public domain); TuLu Research blog (Dr. Ravindra Mundkur); '
    'Mangalore Heritage; Deccan Herald; Wikipedia. Palm-leaf images: Ananda Devaraj, Wikimedia Commons, CC BY-SA 4.0. Background scenes are AI illustrations. Rules varied by family and community.</div>')

html = f'<html><head><meta charset="utf-8"><style>{css}</style></head><body><div id="root"><div id="glow"></div>' \
       f'<svg id="grain" width="{W*N}" height="{H}"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .2  0 0 0 0 .1  0 0 0 .5 0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>' \
       + ''.join(els) + '</div></body></html>'
open(f'{D}/carousel.html', 'w').write(html)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': W * N, 'height': H})
    pg.goto(f'file://{D}/carousel.html')
    pg.evaluate('document.fonts.ready')
    pg.wait_for_timeout(1200)
    pg.screenshot(path=f'{D}/panorama.png')
    b.close()
im = Image.open(f'{D}/panorama.png').convert('RGB')
os.makedirs(f'{D}/out', exist_ok=True)
for k in range(N):
    im.crop((k * W, 0, (k + 1) * W, H)).save(f'{D}/out/slide{k+1}.png')
# contact sheet
s = Image.new('RGB', (360 * N, 450))
for k in range(N):
    s.paste(Image.open(f'{D}/out/slide{k+1}.png').resize((360, 450)), (k * 360, 0))
s.crop((0, 0, 360 * 5, 450)).save(f'{D}/sheetA.jpg')
s.crop((360 * 5, 0, 360 * N, 450)).save(f'{D}/sheetB.jpg')
im.resize((W * N // 6, H // 6)).save(f'{D}/pano_small.jpg')
print('ok')
