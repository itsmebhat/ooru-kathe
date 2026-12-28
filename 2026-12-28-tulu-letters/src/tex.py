from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
AK='AkayaKanadaka-Regular.ttf'; TK='TiroKannada-Regular.ttf'; NS='/root/.fonts/NotoSansKannada-Black.ttf'; AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
F=ImageFont.truetype; rng=np.random.default_rng(4)
def paper(w,h,c=(243,234,212),n=5):
    a=np.ones((h,w,3),np.float32)*c; g=rng.normal(0,1,(h//8+1,w//8+1)).astype(np.float32); g=np.array(Image.fromarray(g).resize((w,h),Image.BICUBIC)); a+=g[...,None]*n+rng.normal(0,2.2,(h,w,1))
    yy,xx=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy)); a*=(1-.13*np.exp(-e/90))[...,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def letter(name,lines,stamp=0,W=1400,H=1980,z=92,lh=150,y=250):
    im=paper(W,H); d=ImageDraw.Draw(im)
    for i in range(12): d.line([(110,y+42+i*lh),(W-110,y+42+i*lh)],fill=(196,186,170),width=3)
    for i,l in enumerate(lines): d.text((140+rng.integers(-6,6),y+i*lh+rng.integers(-4,4)),l,font=F(AK,z),fill=(28,38,92),anchor='ls')
    if stamp:
        s=Image.new('RGBA',(820,400),(0,0,0,0)); e=ImageDraw.Draw(s); r=(176,24,28,232); e.rounded_rectangle((14,14,806,386),40,outline=r,width=16); e.rounded_rectangle((40,40,780,360),26,outline=r,width=5); e.text((410,200),stamp,font=F(AN,170),fill=r,anchor='mm')
        a=np.array(s).astype(np.float32); m=np.array(Image.fromarray(rng.normal(0,1,(100,205)).astype(np.float32)).resize((820,400),Image.BICUBIC)); a[...,3]*=np.clip(1.05-.55*(m>.75)-.25*(m>.2),0.2,1); s=Image.fromarray(a.astype(np.uint8)).rotate(11,expand=1,resample=Image.BICUBIC); im.paste(s,(400,1330),s)
    im.save(f'tex/{name}.png')
L=['ಮಾನ್ಯರೆ,','','ನಮ್ಮ ಊರುದ','ಮಾರ್ಗ ಸರಿ','ಮಲ್ಪುಲೆ.']
letter('letter',L,z=205,lh=235,y=300); letter('stamped',L,'ACCEPTED',z=205,lh=235,y=300); letter('blank',[]); letter('reply_t',['','ತುಳು'],z=330,lh=300,y=420); letter('reply_k',['','ಕನ್ನಡ'],z=330,lh=300,y=420); letter('tuka',['','ತೂಕಾ...'],z=330,lh=330,y=520)
rows=['ಮಾರ್ಗ','ನೀರ್','ಕರೆಂಟ್','ಗುಂಡಿ','ಬಸ್','ಲೈಟ್']
for i,r in enumerate(rows): letter(f'c{i}',['',r],z=300,lh=290,y=460)
def card(name,W,H,c,items):
    im=paper(W,H,c,3); d=ImageDraw.Draw(im)
    for t,f,z,x,y,col in items: d.text((x,y),t,font=F(f,z),fill=col,anchor='mm')
    im.save(f'tex/{name}.png')
card('ration',1500,950,(222,178,120),[('RATION CARD',AN,190,750,300,(80,30,20)),('ಪಡಿತರ ಚೀಟಿ',NS,130,750,560,(80,30,20))])
im=Image.open('tex/ration.png'); d=ImageDraw.Draw(im); d.rectangle((50,50,1450,900),outline=(80,30,20),width=12); im.save('tex/ration.png')
card('plate',1600,360,(26,34,30),[('GOVERNMENT OFFICE',AN,190,800,170,(240,214,140))])
card('cal',1000,1000,(248,244,234),[('25',AN,560,500,640,(30,26,26))]); im=Image.open('tex/cal.png'); d=ImageDraw.Draw(im); d.rectangle((0,0,1000,260),fill=(176,30,28)); d.text((500,130),'NOVEMBER',font=F(AN,170),fill=(255,248,236),anchor='mm'); im.save('tex/cal.png')
W,H=1500,1500; im=paper(W,H,(236,230,214),4); d=ImageDraw.Draw(im); y=170
d.text((90,y),'DECCAN HERALD  ·  NOVEMBER 2026',font=F(AN,56),fill=(150,30,28),anchor='ls'); d.line((90,205,1410,205),fill=(40,36,32),width=6)
for i,l in enumerate(['Karnataka allows Tulu in','government offices in Udupi,','Dakshina Kannada']): d.text((90,360+i*140),l,font=F('NotoSerifKannada.ttf',98) if 0 else F(TK,98),fill=(24,20,18),anchor='ls')
d.rectangle((90,740,1410,744),fill=(60,54,48))
for c in range(2):
    for i in range(15): d.rectangle((90+c*690,810+i*42,90+c*690+(630 if i%6!=5 else 390),822+i*42),fill=(150,143,130))
im.save('tex/news.png')
im=Image.open('/home/claude/ooru-kathe/2026-12-07-tulu-script/photos/real_tigalari_manuscript.jpg').convert('RGB'); w,h=im.size; k=w/1400
im=im.crop((int(76*k),int(50*k),int(1258*k),int(232*k))); im.save('tex/leaf.png'); print(im.size)
W=2000; im=Image.new('RGB',(W,W),(118,92,64)); im.save('tex/x.png')
