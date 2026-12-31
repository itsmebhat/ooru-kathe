from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/work/ny'; U='/mnt/user-data/uploads/'; F=f'file://{D}/node_modules/@fontsource'
src={1:('a5886399',130),2:('d025669d',90),3:('02c9fb72',95),4:('c2dc7340',120),5:('9383feb5',100),6:('49238604',0)}
for n,(k,y) in src.items():
    im=Image.open(f'{U}{k}-image.png').convert('RGB'); w,h=im.size; ch=round(w*1.25)
    im.crop((0,y,w,y+ch)).resize((1080,1350),Image.LANCZOS).save(f'{D}/g{n}.png')
css=f"""<meta charset=utf8><style>
@font-face{{font-family:AN;src:url({F}/anton/files/anton-latin-400-normal.woff2)}}
@font-face{{font-family:PO;font-weight:500;src:url({F}/poppins/files/poppins-latin-500-normal.woff2)}}
@font-face{{font-family:PO;font-weight:700;src:url({F}/poppins/files/poppins-latin-700-normal.woff2)}}
@font-face{{font-family:KN;font-weight:800;src:url({F}/baloo-tamma-2/files/baloo-tamma-2-kannada-800-normal.woff2)}}
@font-face{{font-family:TT;src:url(file://{D}/tulu.ttf)}}
*{{box-sizing:border-box;margin:0}} body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:PO,KN;color:#fff}}
.a{{position:absolute}} p{{font-size:39px;line-height:1.34;font-weight:500;text-shadow:0 2px 8px rgba(0,0,0,.8)}} b{{font-weight:700;color:#ffd84a}}
.ft{{left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;font-weight:700;font-size:23px;letter-spacing:.5px;color:#fff;text-shadow:0 2px 6px #000}}
.kn{{font-family:KN;font-weight:800;text-shadow:0 3px 10px rgba(0,0,0,.85)}}
.m{{transform:translate(-50%,-50%);background:#fff;color:#14213d;border-radius:12px;font-weight:700;font-size:32px;line-height:1;padding:9px 13px;white-space:nowrap;box-shadow:0 3px 10px rgba(0,0,0,.5)}}
.m i{{font-style:normal;color:#c8102e;margin-right:7px}} .on{{background:#ffd000;font-size:40px;border:4px solid #e3122a}}
</style>"""
def base(n,start,rgb,body):
    g=f'linear-gradient(180deg,rgba({rgb},0) {start}px,rgba({rgb},.86) {start+110}px,rgba({rgb},.95) 1350px)'
    return f'<!doctype html>{css}<img class="a" src="file://{D}/g{n}.png" style="left:0;top:0"><div class="a" style="inset:0;background:{g}"></div>{body}<div class="a ft"><span>@oorukathe</span><span style="font-weight:500">AI illustration</span><span>{n}/6</span></div>'
def txt(top,s): return f'<div class="a" style="left:60px;right:60px;top:{top}px">{s}</div>'
s=1080/1024
pos=[(508,440),(705,515),(800,590),(835,735),(800,890),(655,1010),(502,1090),(350,1010),(170,935),(190,742),(205,585),(345,440)]
names=["Suggi","Paggu","Besa","Kartelu","Aati","Sona","Nirnala","Bontelu","Jarde","Perarde","Puyintelu","Mayi"]
wheel=''.join(f'<div class="a m {"on" if i==9 else ""}" style="left:{x*s:.0f}px;top:{(y-100)*s:.0f}px"><i>{12 if i==0 else i}</i>{names[i]}</div>' for i,(x,y) in enumerate(pos))
S=[
base(1,985,'8,8,28','<div class="a" style="left:0;right:0;top:1052px;text-align:center;font-family:TT;font-size:86px;line-height:1.25;color:#ffd84a;-webkit-text-stroke:3px #ffd84a;filter:drop-shadow(0 3px 7px #000)">𑏁𑎦𑎸𑎱 𑎮𑏁𑎬𑏐𑎱𑎸𑎣 𑎯𑎻𑎩𑎸𑎯𑏁𑎫𑎸𑎭𑎻</div><div class="a" style="left:0;top:1176px;background:#e3122a;padding:7px 40px 9px 60px;font-family:AN;font-size:74px;letter-spacing:3px;line-height:1.15">NOT IN TULUNADU</div><div class="a" style="right:60px;top:1202px;font-weight:700;font-size:38px">Swipe to see why →</div>'),
base(2,960,'3,24,26',txt(1050,'<p>January 1 falls in <b>Perarde</b>, the 9th Tulu month (mid-Dec to mid-Jan).</p><p style="margin-top:14px"><b>What does Perarde mean?</b> A Tulu researcher wrote that nobody seems to know.</p>')),
base(3,1000,'40,22,2',txt(1096,'<p>It starts at <b>Bisu</b>, the first day of <b>Paggu</b>, month 1. A new year that comes with the harvest, not at 12 in the night.</p>')),
base(4,920,'32,4,8',txt(1034,'<p><b>Early morning:</b> rice, coconut, fruits, vegetables, gold and a mirror.</p><p style="margin-top:12px"><b>Then:</b> touch the elders\' feet, take blessings. And <b>children get money!</b></p>')),
base(5,1130,'2,20,10',wheel+txt(1205,'<p style="text-align:center;font-size:42px"><b>You are here: Perarde.</b> Year starts at Paggu.</p>')),
base(6,1060,'30,10,28','<div class="a" style="inset:0 0 auto 0;height:330px;background:linear-gradient(180deg,rgba(34,10,48,.8),rgba(34,10,48,0))"></div><div class="a" style="left:0;right:0;top:34px;text-align:center"><div style="font-family:TT;font-size:84px;line-height:1.3;color:#ffd84a;-webkit-text-stroke:3px #ffd84a;filter:drop-shadow(0 3px 7px rgba(0,0,0,.85))">𑏁𑎦𑎸𑎱 𑎮𑏁𑎬𑏐𑎱𑎸𑎣 𑎯𑎻𑎩𑎸𑎯𑏁𑎫𑎸𑎭𑎻</div><div style="font-size:31px;font-weight:700;letter-spacing:1px;line-height:1.3;text-shadow:0 2px 8px #000">Posa varsoda shubhashayolu</div><div class="kn" style="font-size:58px;line-height:1.2;margin-top:12px">ಹೊಸ ವರ್ಷದ ಶುಭಾಶಯಗಳು</div></div>'+txt(1160,'<p style="font-weight:700;font-size:52px;line-height:1.25">Happy New Year 2027</p><p style="font-size:40px"><b>Tulu new year?</b> See you in April.</p>')),
]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1080,height=1350))
    for i,h in enumerate(S,1):
        open(f'{D}/v{i}.html','w').write(h); g.goto(f'file://{D}/v{i}.html'); g.wait_for_timeout(500)
        g.screenshot(path=f'{D}/out/new-year-slide-{i}.jpg',type='jpeg',quality=93)
W=Image.new('RGB',(1650,1380))
for i in range(6): W.paste(Image.open(f'{D}/out/new-year-slide-{i+1}.jpg').resize((544,680)),((i%3)*552,(i//3)*690))
W.save(f'{D}/sheet.jpg',quality=90)
