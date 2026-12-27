import json,os
from playwright.sync_api import sync_playwright
J=json.load(open('tl.json'));os.makedirs('txt',exist_ok=True)
HL=['ಜೀವ ಉಳಿಸಿದ್ಲು','ಒಂದು ಮಾತು','ಮುರಿದ','ಬಾಣ ಬಿಟ್ಟದ್ದು ಯಾರು','ಪೆರುಮಾಳ್ ಬಲ್ಲಾಳ','ವಾಸಿ ಆಗ್ಲೇ ಇಲ್ಲ','ತುಂಬು ಗರ್ಭಿಣಿ','ಕೊಡ್ತೇನೆ','ಮುಖ ತಿರುಗಿಸಿದ','ಎರಡನೇ ಸಲ','ಎರಡು ಸಲ','ಅವಳಿ ಮಕ್ಕಳು','ವೀರರಾದ್ರು','ಮಾತು ಎಲ್ಲಿ','ಯುದ್ಧಕ್ಕೇ','ಒಂದು ಬಾಣ','ಅದೇ ರಾಜ','ಕುಸಿದು ಹೋದ','ಜಗಳ ಬೇಡ','ಒಟ್ಟಿಗೆ ಇರಿ','ಉಳಿಯಿತು','ಒಟ್ಟಿಗೇ ಹೋದ್ರು','ಕಮೆಂಟ್','ಕಳಿಸಿ']
def hl(s):
    for h in HL:
        if h in s:return s.replace(h,f'<b>{h}</b>')
    return s
css='''@font-face{font-family:K;src:url(noto-sans-kannada-kannada-800-normal.woff2)}@font-face{font-family:B;src:url(barlow-condensed-latin-700-normal.woff2)}*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;font-family:K,'Noto Sans Kannada';color:#fff8ea;text-align:center}
.a{position:absolute;left:0;right:0}.c{font-size:66px;line-height:1.38;padding:0 80px;text-shadow:0 0 3px #000,0 3px 10px #000,0 6px 34px #000c;text-wrap:balance}b{color:#ffc933;font-weight:800}
.h{font-family:B;font-size:40px;letter-spacing:1px;text-shadow:0 2px 8px #000}.s{font-family:B;font-size:26px;color:#fff9;text-shadow:0 2px 6px #000}.t{font-size:112px;line-height:1.22;text-shadow:0 0 4px #000,0 8px 44px #000}.g{font-size:70px;line-height:1.3;text-shadow:0 0 3px #000,0 4px 20px #000}.g i{font-style:normal;display:block;font-size:46px;color:#ffe3a0}'''
I={f'c{i}':f'<div class="a c" style="bottom:415px">{hl(l[2])}</div>' for i,l in enumerate(J['lines'])}
I['base']='<div class="a h" style="top:1540px">@oorukathe</div><div class="a s" style="top:1592px">Story scenes made with AI. Voice: AI audio</div>'
T={'hook':(0,2.75),'kt':0,'cn':0}
seg=J['segs'];S=lambda a:0;sh={}
for k,a,b,*_ in J['shots']:sh.setdefault(k,[]).append((a,b))
TG={'hook':(0,2.8,'<div class="a t" style="top:190px">ಕೋಟಿಗೆ ಬಾಣ<br><b>ಬಿಟ್ಟದ್ದು ಯಾರು?</b></div>'),
'kt':(8.33,12.6,'<div style="position:absolute;left:150px;top:210px" class=t><span style="font-size:92px">ಕೋಟಿ</span></div>'),
'cn':(9.5,12.6,'<div style="position:absolute;right:110px;top:210px" class=t><span style="font-size:92px;color:#ff7a5c">ಚೆನ್ನಯ</span></div>'),
'king':(sh['S13'][0][0]+.2,sh['S13'][0][1]-.2,'<div class="a g" style="top:220px"><i>ಪಡುಮಲೆಯ ರಾಜ</i>ಪೆರುಮಾಳ್ ಬಲ್ಲಾಳ</div>'),
'deyi':(sh['S15'][0][0]+.15,sh['S15'][0][1]-.1,'<div class="a g" style="top:220px"><i>ಕೋಟಿ ಚೆನ್ನಯರ ತಾಯಿ</i>ದೇಯಿ ಬೈದೆತಿ</div>'),
'two':(sh['vS23'][0][0]+.05,sh['vS23'][0][1]-.05,'<div class="a t" style="top:240px;font-size:150px"><b>2 ಸಲ</b></div>'),
'dev':(sh['S58'][0][0]+.2,sh['S58'][0][1]-.2,'<div class="a g" style="top:200px"><i>ಎಣ್ಮೂರಿನ ರಾಜ</i>ದೇವಣ್ಣ ಬಲ್ಲಾಳ</div>'),
'war':(sh['S74'][0][0]+.1,sh['S74'][0][1]-.1,'<div class="a t" style="top:240px;font-size:100px">ಎಣ್ಮೂರು <b>×</b> ಪಂಜ</div>'),
'end':(sh['S99'][0][0]+.1,J['end']+1,'<div class="a t" style="top:560px;font-size:150px"><b>ಊರು ಕಥೆ</b></div><div class="a h" style="top:790px;font-size:76px">@oorukathe</div><div class="a g" style="top:930px;font-size:60px">ಇಂಥ ಕಥೆಗಳಿಗೆ ಫಾಲೋ ಮಾಡಿ ❤️</div>')}
for k,v in TG.items():I[k]=v[2]
json.dump(dict(tags={k:v[:2] for k,v in TG.items()}),open('tg.json','w'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});open('t.html','w').write(f'<meta charset=utf8><style>{css}</style><div id=x></div>');g.goto('file://'+os.path.abspath('t.html'))
    for k,h in I.items():
        g.evaluate('h=>{document.querySelector("#x").innerHTML=h}',h);g.evaluate('document.fonts.ready');g.wait_for_timeout(60 if k!='c0' else 500);g.screenshot(path=f'txt/{k}.png',omit_background=True)
