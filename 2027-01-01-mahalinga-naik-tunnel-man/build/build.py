import cv2,numpy as np,json,math,sys,subprocess,random,os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,D=1080,1920,30,115.96
YEL,CR,RED,GRN,BLU=(255,214,10),(255,248,235),(235,52,40),(46,190,90),(90,190,255)
AN,PO,KN='Anton.ttf','Poppins.ttf','/root/.fonts/NotoSansKannada-Black.ttf'
_f={}
def F(p,s): return _f.setdefault((p,s),ImageFont.truetype(p,s))
def ease(x): x=min(1,max(0,x)); return 1-(1-x)**3
def io(x): x=min(1,max(0,x)); return x*x*(3-2*x)
IM={}
for i in range(1,13): IM[f'gm{i:02d}']=(f'in/{i:02d}.png',.885)
for n in ('01','04','06','07','08','12','15','19','22'): IM['gp'+n]=(f'gpt/{n}.png',1)
for f in os.listdir('zip'):
    if f.endswith('.jpg'): IM['zp'+f[:2]]=('zip/'+f,1)
for i in range(1,11): IM[f'r{i:02d}']=(f'real/r{i:02d}.jpg',1)
_c={}
def load(k):
    if k not in _c:
        p,u=IM[k]; im=cv2.imread(p); im=im[:int(im.shape[0]*u)]
        if k=='r03': im=im[:,76:513]
        if k[0]=='r':
            im=cv2.resize(im,None,fx=2.5,fy=2.5,interpolation=cv2.INTER_LANCZOS4)
            b=cv2.GaussianBlur(im,(0,0),2.2); im=cv2.addWeighted(im,1.45,b,-.45,0)
        _c[k]=im
    return _c[k]
def view(im,cx,cy,z,w=W,h=H):
    ih,iw=im.shape[:2]; s=max(w/iw,h/ih)*z; vw,vh=w/s,h/s
    x=min(max(cx*iw,vw/2),iw-vw/2); y=min(max(cy*ih,vh/2),ih-vh/2)
    M=np.float32([[s,0,w/2-x*s],[0,s,h/2-y*s]])
    return cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
_bg={}
def card(k,u,z0,z1,cx,cy,box,t):
    im=load(k)
    if k not in _bg:
        b=view(im,.5,.5,1.25,270,480); b=cv2.GaussianBlur(b,(0,0),12); _bg[k]=(cv2.resize(b,(W,H))*.42).astype(np.uint8)
    f=_bg[k].copy(); cw,ch=box; z=z0+(z1-z0)*u; c=view(im,cx,cy,z,cw,ch)
    c=cv2.copyMakeBorder(c,10,10,10,10,cv2.BORDER_CONSTANT,value=(240,248,252))
    p=ease(t/.28); s=.88+.12*p; a=(-1.6 if hash(k)%2 else 1.4)*(1-.5*u); CY=840
    M=cv2.getRotationMatrix2D((c.shape[1]/2,c.shape[0]/2),a,s); M[0,2]+=W/2-c.shape[1]/2; M[1,2]+=CY-c.shape[0]/2
    o=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR); m=cv2.warpAffine(np.full(c.shape[:2],255,np.uint8),M,(W,H))
    sh=cv2.GaussianBlur(cv2.resize(m,(270,480)),(0,0),9); sh=cv2.resize(sh,(W,H)).astype(np.float32)/255*.55
    f=(f*(1-sh[...,None])).astype(np.uint8); mm=(m.astype(np.float32)/255*min(1,t/.1))[...,None]
    return (f*(1-mm)+o*mm).astype(np.uint8)
# ---- text
def spr(txt,size,col,font=AN,glow=True,maxw=990,stroke=None):
    key=(txt,size,col,font,glow); 
    if key in _f: return _f[key]
    while F(font,size).getlength(txt)>maxw: size-=4
    f=F(font,size); st=stroke if stroke is not None else max(4,size//18); x0,y0,x1,y1=f.getbbox(txt,stroke_width=st); p=44
    im=Image.new('RGBA',(x1-x0+2*p,y1-y0+2*p),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((p-x0,p-y0),txt,font=f,fill=col+(255,),stroke_width=st,stroke_fill=(10,8,6,255))
    a=np.array(im).astype(np.float32); al=a[...,3]
    g=cv2.GaussianBlur(al,(0,0),14)*.85 if glow else cv2.GaussianBlur(al,(0,0),6)*.6
    oa=np.maximum(al,g); rgb=np.where(al[...,None]>0,a[...,:3],0)
    _f[key]=(rgb[...,::-1]*(al/255)[...,None],oa/255); return _f[key]
def put(fr,sp,cx,cy,s=1,o=1):
    rgb,al=sp
    if s!=1: rgb=cv2.resize(rgb,None,fx=s,fy=s); al=cv2.resize(al,None,fx=s,fy=s)
    h,w=al.shape; x=int(cx-w/2); y=int(cy-h/2); X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    r=rgb[Y0-y:Y1-y,X0-x:X1-x]; a=(al[Y0-y:Y1-y,X0-x:X1-x]*o)[...,None]
    fr[Y0:Y1,X0:X1]=np.clip(fr[Y0:Y1,X0:X1]*(1-a)+r*o,0,255).astype(np.uint8)
def pop(t,t0): x=(t-t0)/.2; return None if x<0 else (1.35-.35*ease(x),min(1,x*2.5))
def chip(txt): return spr(txt,34,(255,255,255),PO,False,1000,3)
# ---- special scenes
MP={z:cv2.imread(f'map{z}.png') for z in range(5,12)}
def mapz(t,d):
    z=5+6.15*io(t/2.15) if t<2.15 else 11.15+.1*(t-2.15); zi=min(11,int(z)); im=MP[zi]; s=2**(z-zi)
    M=np.float32([[s,0,W/2-im.shape[1]/2*s],[0,s,800-im.shape[0]/2*s]]); f=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    f=np.clip(f.astype(np.float32)*1.35+6,0,255).astype(np.uint8)
    if t>1.95:
        p=ease((t-1.95)/.25); y=800-int(160*(1-p)); S=2**(z-11); mx,my=int(540-376*S),int(800-266*S)
        cv2.circle(f,(mx,my),11,(255,255,255),-1,cv2.LINE_AA); put(f,spr('MANGALURU',46,CR,AN),mx+40,my-52)
        r=(t-2.2)*1.2%1
        if t>2.2: cv2.circle(f,(540,800),int(20+90*r),(10,214,255),4,cv2.LINE_AA)
        cv2.circle(f,(540,y-52),34,(40,52,235),-1,cv2.LINE_AA); cv2.fillPoly(f,[np.array([[509,y-38],[571,y-38],[540,y]])],(40,52,235),cv2.LINE_AA); cv2.circle(f,(540,y-52),13,(255,255,255),-1,cv2.LINE_AA)
        q=pop(t,2.15)
        if q: put(f,spr('ADYANADKA',140,YEL),540,960,*q)
    return f
def mkhill():
    sky=np.zeros((H,W,3),np.uint8)
    for y in range(H): sky[y]=(np.array([235,205,160])*(1-y/H)+np.array([200,225,245])*(y/H)).astype(np.uint8)
    tx=cv2.resize(load('zp09')[int(load('zp09').shape[0]*.55):],(W,H)); tx=np.clip(tx.astype(np.float32)*.82,0,255).astype(np.uint8)
    x=np.arange(0,W+1,20); top=(1010-620*np.exp(-((x-330)/330.)**2)-60*np.sin(x/90.)*np.exp(-((x-330)/500.)**2)).astype(int)
    poly=np.array([[a,b] for a,b in zip(x,top)]+[[W,H],[0,H]]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[poly],255)
    f=np.where(m[...,None]>0,tx,sky); g=np.array([[a,b] for a,b in zip(x,top)]); cv2.polylines(f,[g],False,(50,120,60),26,cv2.LINE_AA)
    w=np.zeros((H,W),np.uint8); xs=np.arange(0,520,10); up=780+50*np.sin(xs/80)+ (xs/520.)**3*190; cv2.fillPoly(w,[np.array([[a,int(b)] for a,b in zip(xs,up)]+[[520,1010],[0,1010]])],255)
    w=cv2.GaussianBlur(w,(0,0),10).astype(np.float32)/255*.72*(m/255.); f=(f*(1-w[...,None])+np.array([225,140,40])*w[...,None]).astype(np.uint8)
    return f,m
HB=None
def hill(t,d):
    global HB
    if HB is None: HB=mkhill()
    HM=HB[1]; f=HB[0].copy(); base=f.copy(); p=io((t-.1)/1.9); x=int(960-(960-430)*p)
    cv2.rectangle(f,(x,912),(1080,1002),(18,20,30),-1)
    for k in range(x,1080,46): cv2.line(f,(k,912),(k-8,906),(30,40,70),5)
    f=np.where(HM[...,None]>0,f,base)
    if t<2.05: cv2.circle(f,(x+26,952),26+int(3*math.sin(t*30)),(120,215,255),-1,cv2.LINE_AA)
    if t>2.0:
        q=io((t-2.0)/1.0); xe=int(430+545*q); pts=[[430,1002]]+[[k,int(978+5*math.sin(k/28-t*13))] for k in range(430,xe+1,8)]+[[xe,1002]]
        cv2.fillPoly(f,[np.array(pts)],(235,165,60),cv2.LINE_AA)
        if t>2.5:
            h=int(min(130,40+(t-2.5)*80)); cv2.rectangle(f,(905,1002),(1050,1170),(60,70,95),-1); cv2.rectangle(f,(917,1002),(1038,1158),(30,26,24),-1); cv2.rectangle(f,(917,1158-h),(1038,1158),(235,165,60),-1)
        for k in range(14):
            yy=(t*170+k*71)%200; xx=40+(k*97)%440; cv2.ellipse(f,(xx,int(775+yy)),(5,9),0,0,360,(255,225,160),-1,cv2.LINE_AA)
    if t<2.02: o=view(f,.55,.5,1.0+.05*t/2)
    else: o=view(f,.62,.5,1.25+.05*(t-2),W,H)
    if t<2.0: 
        q=pop(t,.15); 
        if q: put(o,spr('THE TUNNEL',120,YEL),540,330,*q)
    else:
        q=pop(t,2.3)
        if q: put(o,spr('WATER COMES BY ITSELF',110,BLU),540,330,*q)
    return o
def drip(t,d):
    b=view(load('gm12'),.85,.1,2.3+.05*t); g=np.zeros((H,W),np.float32); cv2.circle(g,(540,700),420,1,-1); g=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(135,240)),(0,0),22),(W,H))
    f=(b*(.05+.30*g[...,None])).astype(np.uint8); cv2.ellipse(f,(540,1290),(430,58),0,0,360,(38,26,16),-1,cv2.LINE_AA)
    for L in (1.48,2.24):
        fall=.42; st=L-fall; hang=st-.55
        if hang<t<L:
            if t<st: y=430+26*(t-hang)/.55; r=6+14*(t-hang)/.55
            else: y=456+(1285-456)*((t-st)/fall)**2; r=20
            str_=1.25 if t<st else 1.25+.9*(t-st)/fall
            cv2.ellipse(f,(540,int(y)),(int(r),int(r*str_)),0,0,360,(255,228,190),-1,cv2.LINE_AA); cv2.ellipse(f,(534,int(y-r*.3)),(max(2,int(r*.25)),max(2,int(r*.45))),0,0,360,(255,255,255),-1,cv2.LINE_AA)
        if t>=L:
            for k in range(4):
                q=(t-L)*1.15-k*.13
                if 0<q<1: 
                    c=int(230*(1-q)); cv2.ellipse(f,(540,1290),(int(420*q),int(56*q)),0,0,360,(c,int(c*.85),int(c*.6)),4,cv2.LINE_AA)
    return f
def rain(f,t):
    o=f.copy(); R=random.Random(4)
    for _ in range(150):
        x=R.random()*W*1.1; v=1500+R.random()*700; y=(R.random()*H+t*v)%(H+100)-50; l=34+R.random()*40
        cv2.line(o,(int(x),int(y)),(int(x-l*.16),int(y+l)),(235,225,215),2,cv2.LINE_AA)
    return cv2.addWeighted(o,.6,(f*.8).astype(np.uint8),.4,0)
# ---- timeline: start,img,cx,cy,z0,z1,title list,(opts)
T=lambda s,size=150,col=YEL,y=330,dt=.12,font=AN:(s,size,col,y,dt,font)
AI='AI image'; RB='Photo: Rashtrapati Bhavan'; DH='Real photo, credits in caption'; IC='Photo: ICAR-CCARI, Goa'; RP='Real photo, credits in caption'
A=lambda *a,**k:('img',a,k); C=lambda *a,**k:('card',a,k)
S=[
(0.0,A('gp01',.55,.5,1.0,1.12),[T('THEY CALLED HIM',110,CR,300,-1),T('MAD',260,RED,490,-1)]),
(1.62,A('gm02',.42,.72,1.45,1.6),[T('THEY CALLED HIM',110,CR,300,-1),T('MAD',260,RED,490,-1)]),
(3.26,C('r05',.5,.45,1,1.06,(700,1000),RB),[T('PRESIDENT OF INDIA',110,YEL,250,.75)]),
(5.42,C('r06',.5,.5,1,1.07,(1000,800),RB),[T('PADMA SHRI 2022',150,YEL,300,-1)]),
(6.42,A('gp04',.5,.5,1.0,1.08),[]),
(7.9,A('gm04',.52,.5,1.25,1.35),[T('ONE MAN',190,YEL,330,.5)]),
(9.36,A('gp04',.5,.33,1.75,1.95),[T('WHO?',280,YEL,420,.0)]),
(11.35,A('gm05',.5,.5,1.25,1.1),[T('ಊರು ಕಥೆ',200,YEL,560,.15,KN),T('OORU KATHE',110,CR,770,.25)]),
(13.2,A('zp05',.5,.5,1.0,1.1),[T('FOLLOW',190,YEL,560,.05),T('@oorukathe',84,CR,740,.15,PO)]),
(15.0,('fn',mapz,'Map: Sentinel-2 cloudless by EOX'),[T('TULUNADU',150,CR,330,1.2)]),
(18.15,C('r07',.5,.42,1,1.08,(900,900),RP),[T('AMAI MAHALINGA NAIK',124,YEL,290,1.05)]),
(21.1,C('r09',.72,.5,1.15,1.2,(1000,760),IC),[T('NO SCHOOL',170,YEL,300,.15)]),
(22.1,A('gp06',.5,.4,1.0,1.1),[]),
(23.35,A('gm06',.5,.42,1.1,1.2),[]),
(24.35,A('gp07',.5,.35,1.05,1.15),[T('DAILY WAGES',150,YEL,1180,.1)]),
(25.5,A('gp08',.5,.45,1.0,1.08),[T('1978',260,YEL,330,.3)]),
(28.05,A('gm08',.5,.45,1.15,1.25),[T('2 ACRES',210,YEL,330,.35)]),
(29.55,A('gp08',.35,.28,1.8,1.95),[T('FREE!',290,GRN,360,.05)]),
(30.85,A('gp08',.78,.42,1.7,1.85),[T('LUCKY MAN?',170,YEL,330,.35)]),
(32.35,A('gm09',.5,.5,1.3,1.2),[T('WAIT...',230,RED,400,.02)]),
(33.35,A('zp09',.5,.5,1.0,1.1),[T('DRY HILL',200,YEL,360,.5)]),
(34.95,A('gm09',.4,.85,1.9,2.05),[T('HARD ROCK',190,YEL,360,.05)]),
(35.85,A('zp10',.5,.62,1.1,1.25),[T('0 DROPS',210,BLU,330,.35),T('OF WATER',130,CR,520,.8)]),
(37.7,A('zp09',.3,.75,1.7,1.85),[T('BOREWELL = MONEY',130,YEL,360,.1)]),
(38.98,A('zp10',.5,.6,1.5,1.7),[T('2 HANDS',220,YEL,340,.2)]),
(40.35,A('gm11',.45,.6,1.05,1.2),[T('AN OLD IDEA',160,YEL,330,.6)]),
(42.05,A('zp11',.45,.6,1.25,1.5),[T('FROM OUR SIDE',140,CR,330,.1)]),
(43.22,C('r10',.48,.5,1.15,1.25,(1000,900),RP),[T('ಸುರಂಗ',210,YEL,255,.05,KN),]),
(44.1,('fn',hill,'Illustration, not to scale'),[]),
(48.25,C('r04',.55,.5,1,1.12,(1000,760),RP),[T('NO PUMP',190,YEL,300,.1)]),
(49.08,C('r08',.45,.5,1,1.08,(1000,800),RP),[T('NO CURRENT BILL',150,YEL,300,.1)]),
(50.3,A('gm07',.5,.45,1.1,1.2),[T('DAY',220,YEL,330,.05),T('FOR OTHERS',110,CR,520,.7)]),
(51.3,A('zp07',.5,.4,1.3,1.45),[T('DAY',220,YEL,330,-1),T('FOR OTHERS',110,CR,520,-.2)]),
(52.28,A('gm01',.5,.6,1.1,1.2),[T('NIGHT',220,BLU,330,.05)]),
(53.2,A('zp01',.5,.5,1.2,1.35),[T('NIGHT',220,BLU,330,-1),T('FOR HIMSELF',110,CR,520,.1)]),
(54.45,A('gp12',.5,.45,1.0,1.06),[T('TUNNEL 1',170,YEL,560,.05)]),
(55.3,A('gm12',.5,.5,1.1,1.2),[T('30 METRES',170,YEL,560,.05)]),
(56.4,A('zp11',.4,.6,1.9,2.0),[T('DRY',290,RED,620,.03)]),
(57.2,A('gm11',.43,.72,1.7,1.9),[T('TUNNEL 2',170,YEL,560,0),T('DRY',230,RED,780,.74)]),
(58.52,A('gm12',.65,.4,1.6,1.75),[T('TUNNEL 3',170,YEL,560,0),T('DRY',230,RED,780,.8)]),
(59.54,A('gp12',.7,.4,1.7,1.85),[T('TUNNEL 4',170,YEL,560,0),T('DRY',230,RED,780,1.0)]),
(61.9,A('gp15',.45,.55,1.0,1.12),[T('TUNNEL 5',170,YEL,560,.0),T('DRY',250,RED,1180,1.18)]),
(63.85,A('zp02',.68,.72,1.7,1.85),[T('PEOPLE LAUGHED',140,CR,330,.1)]),
(64.95,A('gm02',.33,.72,1.9,2.05),[T('I WOULD STOP AT 2',130,YEL,330,.5)]),
(66.45,A('gp12',.4,.55,1.25,1.5),[T('TUNNEL 6',210,YEL,560,.9)]),
(68.1,('fn',drip,'Illustration'),[]),
(70.95,C('r03',.42,.5,1,1.12,(1000,900),RP),[T('WATER!',290,BLU,290,.04)]),
(71.85,C('r01',.4,.5,1,1.1,(1000,820),DH),[T('HE DID NOT SIT',150,YEL,300,.7)]),
(73.58,A('gp19',.5,.45,1.0,1.08),['count']),
(75.5,A('gp19',.42,.28,1.75,1.9),['count2']),
(76.8,A('zp09',.6,.65,1.35,1.5),[T('300 PITS',210,YEL,330,.28),],'rain'),
(78.3,A('zp09',.25,.8,1.9,2.05),[T('300 PITS',210,YEL,330,-1),T('TO SAVE THE RAIN',110,CR,520,.05)],'rain'),
(79.9,A('gp22',.72,.38,1.5,1.35),[T('SAME DRY HILL',160,YEL,330,.9)]),
(82.45,A('gp22',.45,.3,2.3,2.4),[T('ARECA',230,GRN,330,.0)]),
(83.0,A('gm06',.55,.12,1.7,1.8),[T('COCONUT',220,GRN,330,0)]),
(83.64,A('gp22',.9,.63,2.4,2.5),[T('BANANA',230,GRN,330,0)]),
(84.22,A('gp22',.08,.32,2.4,2.5),[T('PEPPER',230,GRN,330,0)]),
(84.82,C('r02',.5,.35,1,1.1,(760,1000),RP),[T('1,000+ VISITORS A YEAR',110,YEL,265,.3)]),
(87.0,A('gp04',.5,.5,1.0,1.12),[T('SO... WHO?',200,YEL,330,.5)]),
(88.6,A('gm04',.52,.4,1.7,1.9),[T('SO... WHO?',200,YEL,330,-1)]),
(90.02,A('gp08',.25,.4,1.5,1.62),[T('ಮಹಾಬಲ ಭಟ್',150,YEL,300,.05,KN),T('MAHABALA BHAT',110,CR,480,.15)]),
(91.9,A('gm08',.5,.4,1.25,1.35),[T('THE LANDLORD',150,YEL,330,.05)]),
(93.45,A('gp08',.5,.45,1.0,1.08),[]),
(94.72,A('zp09',.5,.4,1.25,1.4),[T('ONE GAVE',130,CR,300,.05),T('LAND',270,YEL,500,.9)]),
(96.25,C('r03',.35,.75,1.5,1.75,(1000,900),RP),[T('ONE GAVE WATER',150,BLU,290,.6)]),
(98.1,A('gm05',.5,.45,1.1,1.25),[T('THIS IS',110,CR,300,.05),T('TULUNADU',220,YEL,480,.35)]),
(99.65,A('gm11',.3,.35,1.8,1.95),[T('RED STONE OUTSIDE',130,CR,330,.05)]),
(100.9,C('r08',.3,.35,1.5,1.65,(1000,900),RP),[T('WATER INSIDE',170,BLU,290,.05)]),
(102.15,A('gp12',.55,.4,1.15,1.35),[T('KEEP DIGGING',180,YEL,330,.6)]),
(103.75,C('r09',.76,.45,1.5,1.6,(1000,900),IC),[T('BE HONEST...',160,YEL,280,.2)]),
(105.05,A('gp15',.45,.6,1.3,1.4),['nums']),
(107.15,A('gp15',.3,.55,1.6,1.7),[T('COMMENT',200,YEL,330,.05),T('YOUR NUMBER',130,CR,520,.3)]),
(108.3,A('gp01',.55,.5,1.0,1.1),[T('SEND THIS',200,YEL,330,.05),T('to a friend about to give up',66,CR,500,.3,PO)]),
(110.1,A('gp15',.5,.5,1.05,1.0),[T('DON\'T GIVE UP',180,YEL,330,.4)]),
(111.35,A('gp22',.5,.5,1.0,1.06),[T('YOUR OORU\'S STORY?',130,YEL,330,.3)]),
(113.6,A('zp05',.5,.45,1.15,1.25),[T('ಊರು ಕಥೆ',200,YEL,480,.1,KN),T('FOLLOW @oorukathe',100,CR,680,.5)]),
]
FIX={'Borwell':'Borewell','30':'30','meters.':'metres.','Mahabalabhat.':'Mahabala Bhat.','Tudunadu.':'Tulunadu.','Uru':'Ooru','Kathay':'Kathe','5':'5,000',',000':''}
wd=[[FIX.get(w,w),a,b] for w,a,b in json.load(open('words.json'))]; wd=[w for w in wd if w[0]]
G=[];cur=[]
for i,w in enumerate(wd):
    cur.append(w); L=len(' '.join(x[0] for x in cur)); nx=wd[i+1] if i+1<len(wd) else None
    if nx is None or w[0][-1] in '.?!,' or L+len(nx[0])>19 or nx[1]-w[2]>.5: G.append(cur);cur=[]
def caption(f,t):
    for i,g in enumerate(G):
        e=min(g[-1][2]+.35,G[i+1][0][1] if i+1<len(G) else 999)
        if g[0][1]-.04<=t<e:
            on=max([j for j,w in enumerate(g) if w[1]-.04<=t] or [0]); k=('cap',i,on)
            if k not in _f:
                fn=F(PO,70); sp=fn.getlength(' '); ws=[fn.getlength(w[0]) for w in g]; tot=sum(ws)+sp*(len(g)-1)
                im=Image.new('RGBA',(int(tot)+120,190),(0,0,0,0)); d=ImageDraw.Draw(im); x=60
                for j,(w,l) in enumerate(zip(g,ws)):
                    d.text((x,125),w[0],font=fn,anchor='ls',fill=(YEL if j==on else (255,255,255))+(255,),stroke_width=7,stroke_fill=(8,6,5,255)); x+=l+sp
                A_=np.array(im).astype(np.float32); al=A_[...,3]; gl=cv2.GaussianBlur(al,(0,0),8)*.6
                _f[k]=(A_[...,2::-1]*(al/255)[...,None],np.maximum(al,gl)/255)
            put(f,_f[k],W/2,1400)
            return
X=[(56.44,1),(57.94,2),(59.32,3),(60.54,4),(63.1,5)]
def counter(f,t):
    if not 54.45<=t<71.0 or 63.8<t<66.4 or 68.1<=t: return
    for i in range(6):
        x=165+150*i; cv2.circle(f,(x,300),54,(24,20,18),-1,cv2.LINE_AA); cv2.circle(f,(x,300),54,(235,240,245),4,cv2.LINE_AA)
        hit=next((a for a,n in X if n==i+1),None)
        if hit is not None and t>=hit:
            s=1+.8*(1-ease((t-hit)/.18)); r=int(30*s)
            for a,b in ((-1,-1),(-1,1)): cv2.line(f,(x+a*r,300+b*r),(x-a*r,300-b*r),(40,52,235),15,cv2.LINE_AA)
        else: put(f,spr(str(i+1),58,YEL if i==5 and t>67.4 else CR,AN,False),x,300)
VG=np.ones((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W]; VG=np.clip(1.06-.34*(((xx-540)/760)**2+((yy-960)/1200)**2)**1.3,.55,1)[...,None]
BOT=np.ones((H,1,1),np.float32); BOT[1250:1560,0,0]=1-.28*np.sin(np.linspace(0,math.pi,310)); SH=(VG*BOT).astype(np.float32)
def scene(i,t):
    s=S[i]; st=s[0]; en=S[i+1][0] if i+1<len(S) else D; u=min(1,max(0,(t-st)/(en-st))); k=s[1]
    if k[0]=='img': n,cx,cy,z0,z1=k[1][:5]; f=view(load(n),cx,cy,z0+(z1-z0)*u); cr=AI
    elif k[0]=='card': n,cx,cy,z0,z1,bx,cr=k[1]; f=card(n,u,z0,z1,cx,cy,bx,t-st)
    else: f=k[1](t-st,en-st); cr=k[2]
    if len(s)>3: f=rain(f,t-st)
    f=(f*SH).astype(np.uint8)
    return f,cr
def frame(n):
    t=n/FPS; i=max(j for j in range(len(S)) if S[j][0]<=t+1e-6); s=S[i]; f,cr=scene(i,t); dt=t-s[0]
    if i and dt<.13 and s[1][0]!='card' and i not in HARD:
        p,_=scene(i-1,s[0]-.001); a=dt/.13; f=cv2.addWeighted(f,a,p,1-a,0)
    for x in s[2]:
        if x in('count','count2'):
            v=int(5000*io((t-74.2)/1.5)); put(f,spr(f'{v:,}',290,YEL),540,330); put(f,spr('STONES, ALONE',130,CR),540,540)
        elif x=='nums':
            put(f,spr('HOW MANY TIMES?',150,YEL),540,300)
            for j in range(6):
                q=pop(t,105.25+.16*j)
                if q: X0=270+270*(j%3);Y0=560+230*(j//3); cv2.circle(f,(X0,Y0),int(84*q[0]),(30,24,20),-1,cv2.LINE_AA); cv2.circle(f,(X0,Y0),int(84*q[0]),(10,214,255),7,cv2.LINE_AA); put(f,spr(str(j+1),110,CR,AN,False),X0,Y0)
        else:
            q=pop(dt,x[4]) if x[4]>=0 else (1,1)
            if q: put(f,spr(x[0],x[1],x[2],x[5]),540,x[3],*q)
    counter(f,t); caption(f,t); c=chip(cr); put(f,c,60+c[1].shape[1]/2-30,1510,1,.9)
    return f
HARD={i for i,s in enumerate(S) if s[0] in(0.0,70.95,68.1)}
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]] or [ (s[0]+(S[i+1][0] if i+1<len(S) else D))/2+.15 for i,s in enumerate(S)]
        fs=[cv2.resize(frame(int(t*FPS)),(216,384),interpolation=cv2.INTER_AREA) for t in ts]
        while len(fs)%10: fs.append(np.zeros((384,216,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(fs[k:k+10]) for k in range(0,len(fs),10)]))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n).tobytes())
        p.stdin.close(); p.wait()
