from playwright.sync_api import sync_playwright
import os
H=os.path.dirname(os.path.abspath(__file__));N=['1-karkala-karla','2-guwel-uggel','3-six-names','4-prabhu','5-odipu-udupi','6-1872-book','7-your-names']
AI='Illustration (AI)'
def card(n):return f'<div class=bg style="background-image:url(../{n}.jpg);filter:blur(38px) brightness(.5);inset:-80px"></div><div class="a q" style="top:215px;font-size:64px">ಇವತ್ತಿನ ಪ್ರಶ್ನೆ 🤔</div><img src="../{n}.jpg" style="position:absolute;left:60px;top:345px;width:960px;border-radius:30px;box-shadow:0 30px 80px #000b">'
def st(bg,html,cr,pos='50% 50%',sh=''):return f'<div class=bg style="background-image:url({bg});background-position:{pos}"></div><div class=sh style="{sh}"></div>{html}<div class="a f"><b>@oorukathe</b><span>{cr}</span></div>'
q=lambda top,s,t:f'<div class="a q" style="top:{top}px;font-size:{s}px">{t}</div>'
b=lambda top,s,t:f'<div class="a big" style="top:{top}px;font-size:{s}px">{t}</div>'
S=[st('st/vS01.jpg',b(1010,122,'ಕೋಟಿಗೆ ಬಾಣ<br>ಬಿಟ್ಟದ್ದು ಯಾರು?')+q(1370,62,'ಪೂರ್ತಿ ಕಥೆ<br>ನಮ್ಮ ಪೇಜ್‌ನಲ್ಲಿ ಉಂಟು 🏹'),AI),
 st('st/vS04.jpg',''+q(1190,70,'ಶಾಂತ ಕೋಟಿಯಾ,<br>ಬೆಂಕಿ ಚೆನ್ನಯನಾ?')+q(1420,58,'ನೀವು ಯಾರ ಹಾಗೆ?'),AI),
 st('road.jpg',q(300,60,'ಬೋರ್ಡ್‌ನಲ್ಲಿ')+q(385,130,'ಹೆಜಮಾಡಿ')+q(660,60,'ತುಳುವಿನಲ್ಲಿ')+b(745,170,'ಪೆಜಮಾಡಿ')+q(1130,62,'P ಇದ್ದದ್ದು H ಆಯ್ತು 😄<br>ಇಂಥ ಹೆಸರು ಇನ್ನೊಂದು ಹೇಳಿ'),'Representative photo: Shaymmm, Wikimedia Commons, CC BY-SA 4.0','50% 60%','background:#0a0f0cab'),
 st('st/manj.jpg',b(1180,92,'ಒಂದೇ ಸಲಕ್ಕೆ 20 ಕೆಜಿ?!')+q(1350,62,'ಅಗೋಳಿ ಮಂಜಣ್ಣನ ಕಥೆ<br>ನಮ್ಮ ಪೇಜ್‌ನಲ್ಲಿ 💪'),AI,'50% 50%','background:linear-gradient(#0000 0,#0000 48%,#0a0f0cf5 60%,#0a0f0c)'),
 st('st/vS23.jpg',b(230,190,'2 ಸಲ')+q(1110,62,'ದೇಯಿ ಬೈದೆತಿ ಒಬ್ಬ ರಾಜನ ಜೀವ<br>ಎರಡು ಸಲ ಉಳಿಸಿದ್ಲು.<br>ಅವನು ಕೊಟ್ಟ ಮಾತು ಉಳಿಸಿದ್ನಾ?'),AI),
 st('none.jpg',q(300,60,'ಈ ಊರು ಯಾವುದು?')+b(420,150,'ಮಣ್ಣ ಪಲ್ಲ')+q(700,64,'ಮಣ್ಣು = mud<br>ಪಲ್ಲ = lake')+q(1130,60,'ಉತ್ತರ ಗೊತ್ತಿದ್ರೆ<br>ಮೆಸೇಜ್ ಮಾಡಿ 👇'),'','50% 50%','background:radial-gradient(circle at 50% 30%,#1f6b5e,#0a2420 75%)'),
 st('g_ajji.jpg',b(230,120,'ನಿಮ್ಮ ಊರಿನ<br>ಕಥೆ ಬೇಕಾ?')+q(1290,62,'ಊರಿನ ಹೆಸರು ಮೆಸೇಜ್ ಮಾಡಿ<br>ಮುಂದಿನ ಕಥೆ ನಿಮ್ಮದಿರಬಹುದು ❤️'),AI)]
css=open(H+'/cards.html').read().split('</style>')[0]+'''.c{height:1920px}.sh{background:linear-gradient(#0a0f0cc0 0,#0a0f0c30 30%,#0a0f0c00 45%,#0a0f0cd8 72%,#0a0f0cee)}.f{bottom:270px}.big{font-family:B,'Noto Sans Kannada';line-height:1.25}.bg{background-repeat:no-repeat}</style>'''
P=[]
for i,n in enumerate(N):P+=[(f'day{i+1}-a',card(n)),(f'day{i+1}-b',S[i])]
open(H+'/stories.html','w').write(css+''.join(f'<div class=c id={k}>{h}</div>' for k,h in P))
with sync_playwright() as p:
    w=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=w.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+H+'/stories.html');g.wait_for_timeout(1500)
    for k,_ in P:g.locator(f'#{k}').screenshot(path=f'{H}/../stories/{k}.jpg',type='jpeg',quality=91)
