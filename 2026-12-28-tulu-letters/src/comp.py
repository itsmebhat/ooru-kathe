import cv2,numpy as np,subprocess,math,json,re,sys,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/work/tl'); cv2.setNumThreads(1)
W,H,F=1080,1920,30
T=open('cap/timing.js').read(); CAPS=json.loads(re.search(r'CAPS=(.*?);\n',T)[1]); A=json.loads(re.search(r'const A=(.*?);\n',T)[1])
KN='/root/.fonts/NotoSansKannada-Black.ttf'; AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; BA='/root/.fonts/NotoSansKannada-Bold.ttf'
import glob
SANS=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if re.search(r'(Poppins|Montserrat|Barlow)-?(ExtraBold|Bold)\.ttf',f)]; SANS=SANS[0] if SANS else AN
Y=(255,208,64);C=(255,250,235);RD=(255,96,72)
runs=lambda s:re.findall(r'[\u0C80-\u0CFF\u200c\u200d]+|[^\u0C80-\u0CFF]+',s)
def draw(s,z,lat,kz=.86):
    L=[(q,ImageFont.truetype(KN if '\u0c80'<=q[0]<='\u0cff' else lat,int(z*(kz if '\u0c80'<=q[0]<='\u0cff' else 1)))) for q in runs(s)]
    return L,sum(f.getlength(q) for q,f in L)
def text(s,z,cx,cy,col,mw=960):
    L,w=draw(s,z,AN)
    if w>mw: z*=mw/w; L,w=draw(s,z,AN)
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); X=cx-w/2; by=cy+z*.36
    for q,f in L: d.text((X,by),q,font=f,fill=255,anchor='ls'); X+=f.getlength(q)
    a=np.array(im).astype(np.float32)/255; s=cv2.GaussianBlur(np.roll(a,int(z*.05),0),(0,0),z*.09+3)
    ys=np.where(a.max(1)>0)[0]; y0,y1=max(0,ys[0]-90),min(H,ys[-1]+90); return a[y0:y1],np.clip(s*1.25,0,1)[y0:y1],np.array(col[::-1],np.float32),(float(cx),float(cy-y0)),int(y0),int(y1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vig=np.clip(1.1-.5*(((xx-540)/950)**2+((yy-900)/1350)**2),.5,1)[...,None]
low=(1-.38*np.clip((yy-1380)/260,0,1))[...,None]
P=np.random.default_rng(3).random((46,5)); ease=lambda v:1-(1-min(max(v,0),1))**4
def back(v): v=min(max(v,0),1)-1; return 1+2.7*v**3+1.7*v**2
CC={}
def capt(i):
    if i not in CC:
        tk=CAPS[i][2]; z=74; f=lambda z:[draw(q[0],z,SANS,.98) for q in tk]
        g=f(z); sp=z*.26; tot=sum(w for _,w in g)+sp*(len(g)-1)
        if tot>930: z*=930/tot; g=f(z); sp=z*.26; tot=sum(w for _,w in g)+sp*(len(g)-1)
        X=540-tot/2; out=[]
        for (L,w),q in zip(g,tk):
            im=Image.new('RGBA',(W,190),(0,0,0,0)); d=ImageDraw.Draw(im); x0=X
            for s,ft in L: d.text((x0,120),s,font=ft,fill=(Y if q[1] else C)+(255,),anchor='ls',stroke_width=7,stroke_fill=(18,12,10,255)); x0+=ft.getlength(s)
            a=np.array(im).astype(np.float32); out.append((q[2],a[...,2::-1],a[...,3:]/255)); X+=w+sp
        CC[i]=out
    return CC[i]
CY=1500
def caption(fr,t):
    for i,c in enumerate(CAPS):
        if c[0]<=t<c[1]:
            for a,rgb,al in capt(i):
                if t>=a-.05:
                    k=min(1,(t-a+.05)/.1); dy=int((1-k)*14); r=fr[CY+dy:CY+dy+190]; r[:]=r*(1-al*k)+rgb*al*k
    return fr
lab=Image.new('RGBA',(W,H),(0,0,0,0)); _d=ImageDraw.Draw(lab); _f=ImageFont.truetype(SANS,25); _d.text((64,232),'3D illustration',font=_f,fill=(255,250,235,215),stroke_width=2,stroke_fill=(0,0,0,140)); lab=np.array(lab)[210:275].astype(np.float32)
def srcl(s):
    im=Image.new('RGBA',(W,60),(0,0,0,0)); ImageDraw.Draw(im).text((540,30),s,font=ImageFont.truetype(SANS,26),fill=(255,250,235,235),anchor='mm',stroke_width=3,stroke_fill=(0,0,0,170)); return np.array(im).astype(np.float32)
def put(fr,a,y): r=fr[y:y+a.shape[0]]; al=a[...,3:]/255; r[:]=r*(1-al)+a[...,2::-1]*al
# image, crop(x,y,w), start, camera(cx,cy,z0,z1,sway), texts[(s,size,x,y,color,time,mode,occluded)], opts
S=[
('01',(1.0,0,0),0,(520,900,1.0,1.10,1),[('WRITE IT IN',170,540,300,C,-1,'still',0),('ತುಳು',330,540,500,Y,-1,'still',0)],{}),
('02',(1.0,0,0),A['give'],(540,900,1.0,1.12,-1),[],{}),
('03a',(1.0,0,0),A['order'],(540,800,1.0,1.10,1),[],{}),
('03b',(1.0,0,0),A['accept'],(600,1150,1.12,1.02,1),[('ACCEPT IT!',240,540,270,Y,A['accept']+.05,'pop',0)],{'shake':A['accept']}),
('04a',(1.0,0,0),A['yes'],(540,1000,1.0,1.14,-1),[('YOUR ROAD',210,540,250,C,A['road'],'pop',0)],{}),
('04b',(1.0,0,0),A['water']-.05,(560,800,1.0,1.12,1),[('YOUR WATER',210,540,260,C,A['water'],'pop',0)],{}),
('04c',(1.0,0,0),A['ration']-.05,(500,900,1.0,1.12,-1),[('ALL IN ತುಳು',210,540,250,Y,A['all'],'pop',0)],{}),
('05',(1.0,0,0),A['but'],(560,900,1.0,1.20,1),[('1 CONDITION',240,540,330,Y,A['onec'],'pop',0)],{}),
('06',(1.0,0,0),A['when'],(540,1000,1.0,1.12,-1),[('HAPPY',190,285,290,Y,A['half1']+.95,'pop',0),('FIGHT',190,795,290,RD,A['half2']+1.35,'pop',0)],{'shake':A['half2']+1.35}),
('02',(1.10,.045,.09),A['first'],(540,700,1.0,1.10,1),[('WHAT CHANGED?',200,540,1330,Y,A['first']+.7,'pop',0)],{}),
('07a',(1.0,0,0),A['nov'],(540,900,1.0,1.12,1),[],{'shake':A['nov']}),
('07b',(1.0,0,0),A['gov'],(500,900,1.0,1.14,-1),[('GOVERNMENT ORDER',170,540,330,Y,A['gov']+1.4,'pop',0)],{'src':'Headline: Deccan Herald, November 2026'}),
('08',(1.0,0,0),A['only'],(520,1000,1.0,1.14,1),[('ONLY 2 DISTRICTS',180,540,260,C,A['only']+.9,'pop',0),('UDUPI',120,250,640,Y,A['udupi']+.4,'pop',0),('DAKSHINA KANNADA',120,560,1290,Y,A['dk'],'pop',0)],{}),
('09',(1.0,0,0),A['so'],(540,1050,1.0,1.14,1),[('ONE ಅಜ್ಜಿ',230,540,1330,Y,A['ajji']+.1,'pop',0)],{}),
('10',(1.0,0,0),A['line']-.4,(520,900,1.0,1.12,-1),[('REPAIR OUR ROAD',180,540,280,C,A['please'],'pop',0)],{}),
('11',(1.0,0,0),A['office'],(540,900,1.0,1.12,1),[('REPLY IN ತುಳು',200,540,270,Y,A['reply']+1.4,'pop',0),('+ ಕನ್ನಡ',200,540,480,C,A['along'],'pop',0)],{}),
('12a',(1.0,0,0),A['know'],(540,1500,1.0,1.14,-1),[],{}),
('12b',(1.0,0,0),A['tuka']-.1,(520,850,1.0,1.16,1),[('WE WILL SEE...',200,540,280,C,A['wesee'],'pop',0)],{}),
('13a',(1.0,0,0),A['whot'],(540,1000,1.0,1.08,1),[('WHO WILL TRANSLATE?',170,540,250,C,A['whot']+.5,'rise',0)],{'dark':.6}),
('13b',(1.0,0,0),A['twenty'],(540,1000,1.08,1.14,1),[('20 TRANSLATORS',210,540,250,Y,A['twenty'],'pop',0)],{'shake':A['twenty']}),
('13a',(1.0,0,0),A['two'],(540,1200,1.14,1.22,1),[('2 + 2 DC OFFICES',190,540,250,C,A['two'],'pop',0)],{}),
('13b',(1.0,0,0),A['onet'],(540,1000,1.12,1.0,-1),[('16 TALUK OFFICES',190,540,250,Y,A['onet'],'pop',0)],{}),
('14',(1.0,0,0),A['thirty']-.05,(560,900,1.0,1.10,1),[('₹30,000 A MONTH',190,540,230,Y,A['thirty']+.2,'pop',0)],{}),
('14',(1.35,.15,.18),A['imagine'],(560,900,1.0,1.14,-1),[('FOR KNOWING ತುಳು!',190,540,1330,C,A['imagine']+1.8,'pop',0)],{}),
('15',(1.0,0,0),A['now'],(540,900,1.0,1.16,1),[('THAT 1 CONDITION',180,540,260,Y,A['now']+.6,'pop',0)],{}),
('16',(1.0,0,0),A['you'],(540,1000,1.0,1.10,-1),[('WRITE ತುಳು IN',160,540,200,C,A['you']+.7,'rise',0),('KANNADA LETTERS',180,540,380,Y,A['tk']+1.2,'pop',0)],{}),
('17',(1.0,0,0),A['ask'],(540,1000,1.0,1.22,1),[('OTHER LETTERS?',210,540,330,C,A['other'],'pop',0)],{}),
('18',(1.0,0,0),A['has']-.1,(540,960,1.22,1.0,1),[('ITS OWN SCRIPT',200,540,230,C,A['has']+1.0,'pop',0),('ತುಳು ಲಿಪಿ',270,540,1270,Y,A['lipi'],'pop',0)],{'melt':1,'src':'Real Tigalari (Tulu script) palm leaf. Wikimedia Commons, CC BY-SA 3.0'}),
('19',(1.0,0,0),A['old'],(620,1000,1.0,1.14,-1),[('ON PALM LEAVES',190,540,1330,Y,A['palm'],'pop',0)],{'src':'Leaf photo: Wikimedia Commons, CC BY-SA 3.0'}),
('20',(1.0,0,0),A['then'],(540,1000,1.12,1.0,1),[('THEN PRINTING CAME',170,540,240,C,A['then']+.3,'pop',0)],{'shake':A['then']+.3}),
('21',(1.0,0,0),A['slow'],(540,960,1.0,1.10,1),[('WE FORGOT OUR OWN',180,540,900,C,A['slow']+1.1,'rise',0)],{'fade':1}),
('22',(1.0,0,0),A['lang'],(540,1000,1.0,1.14,1),[('LANGUAGE: INSIDE',180,540,1330,Y,A['lang']+.4,'pop',0)],{}),
('23',(1.0,0,0),A['script'],(540,1200,1.0,1.12,-1),[('SCRIPT: OUTSIDE',190,540,270,RD,A['outs'],'pop',0)],{}),
('24',(1.0,0,0),A['is'],(540,1000,1.0,1.08,.2),[('ENOUGH?',220,540,210,C,A['is']+.3,'pop',0),('OR ತುಳು ಲಿಪಿ TOO?',170,540,1330,Y,A['or'],'pop',0)],{}),
('25',(1.0,0,0),A['tell'],(540,900,1.0,1.12,-1),[('COMMENT',230,540,270,C,A['tell']+.4,'pop',0),('YOUR FIRST LINE',170,540,480,Y,A['fl']+1.0,'pop',0)],{}),
('26',(1.0,0,0),A['share'],(540,960,1.0,1.08,1),[('SEND TO THAT FRIEND',160,540,250,Y,A['share']+.4,'pop',0)],{}),
('26',(1.3,.12,.16),A['comp'],(540,960,1.14,1.0,-1),[('COMPLAINT ABOUT',160,540,1140,C,A['comp']+.5,'rise',0),('EVERYTHING!',230,540,1330,Y,A['comp']+1.6,'pop',0)],{}),
('01',(1.0,0,0),A['fol']-.08,(540,900,1.1,1.0,1),[('FOLLOW',210,540,270,C,A['fol']-.05,'pop',0),('@oorukathe',170,540,470,Y,A['fol']+.2,'pop',0)],{'nocap':(98,110)}),
]
END=100.55; ST=[s[2] for s in S]+[END]
def prep(k):
    n,(sc,ox,oy),*_=S[k]; im=cv2.imread(f'r/{n}.png'); z=np.load(f'r/{n}.npy'); h0,w0=im.shape[:2]; cw,ch=int(w0/sc),int(h0/sc); x,y=int(ox*w0),int(oy*h0); x=min(x,w0-cw); y=min(y,h0-ch)
    im=cv2.resize(im[y:y+ch,x:x+cw],(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(im,(0,0),1.6); im=cv2.addWeighted(im,1.35,b,-.35,0)
    q=1/np.clip(z,.5,60); zh,zw=z.shape; q=cv2.resize(q,(w0,h0))[y:y+ch,x:x+cw]; q=cv2.resize(q,(W,H)); q=np.clip((q-np.percentile(q,3))/(np.percentile(q,97)-np.percentile(q,3)+1e-6),0,1)
    q=cv2.GaussianBlur(cv2.dilate(q,np.ones((25,25))),(0,0),22); return im,q,float(q.mean()),None,[(text(*t[:5]),)+tuple(t[5:]) for t in S[k][4]],(srcl(S[k][5]['src']) if 'src' in S[k][5] else None)
PR={}
def frame(k,T0,over=1):
    if k not in PR:
        for q in list(PR):
            if q<k-1: del PR[q]
        PR[k]=prep(k)
    im,ds,dm,mk,tx,sr=PR[k]; op=S[k][5]; cx,cy,z0,z1,sw=S[k][3]; t=(T0-ST[k])/max(ST[k+1]-ST[k],.1); u=T0-ST[k]
    punch=.05*(1-ease(u/.35)) if k else 0; z=(z0+(z1-z0)*t+punch)*(1+(.11 if sw>.3 or sw<0 else .02)*(ds-dm)*t); sx=(ds-dm)*sw*46*(t-.5)*1.5; jx=jy=0
    if 'shake' in op and T0>op['shake']: q=T0-op['shake']; e=math.exp(-q*7)*16; jx,jy=e*math.sin(q*80),e*math.sin(q*67+1)
    X=((xx-cx)/z+cx+sx+jx).astype(np.float32); Yy=((yy-cy)/z+cy+jy).astype(np.float32)
    fr=cv2.remap(im,X,Yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32); oc=cv2.remap(mk,X,Yy,cv2.INTER_LINEAR) if mk is not None else None
    if 'dark' in op: fr*=op['dark']
    if 'fade' in op: fr*=1.35-.85*t
    fr*=1.12*(1+.018*math.sin(T0*11)*math.sin(T0*3.7))
    if 'glow' in op: g=.10+.06*math.sin(T0*5); fr=fr+np.array([40,130,255],np.float32)*(np.exp(-(((xx-560)/520)**2+((yy-1000)/420)**2))*g*2)[...,None]
    fr*=vig*low
    du=np.zeros((H//2,W//2),np.float32)
    for a,b,c,e,s in P: cv2.circle(du,(int((a*W+30*math.sin(T0*.9+e*6))%W)//2,int((b*H-T0*34*(.4+c))%H)//2),1+int(c*1.2),.2+.4*e,-1,cv2.LINE_AA)
    fr+=cv2.resize(cv2.GaussianBlur(du,(0,0),.8),(W,H))[...,None]*np.array([120,190,240],np.float32)
    if not over: return fr
    for (a,s,col,c,y0,y1),st,mode,occ in tx:
        v=T0-st
        if v<0: continue
        sc={'pop':.6+.4*back(v/.28),'still':1.,'rise':.93+.07*ease(v/.4)}[mode]+.02*t; al=1 if mode=='still' else min(v/.1+.15,1)
        M=cv2.getRotationMatrix2D(c,(1.6*math.sin(v*42)*math.exp(-v*5) if mode=='pop' else 0),sc); aa=cv2.warpAffine(a,M,(W,y1-y0))*al; ss=cv2.warpAffine(s,M,(W,y1-y0))*al*.8
        if occ and oc is not None: aa=aa*(1-oc[y0:y1]); ss=ss*(1-oc[y0:y1])
        r=fr[y0:y1]; r*=(1-ss)[...,None]; r[:]=r*(1-aa[...,None])+col*aa[...,None]
    if 'strike' in op and T0>op['strike']: e=ease((T0-op['strike'])/.18); cv2.line(fr,(110,1370),(int(110+860*e),int(1370-80*e)),(20,16,14),40,cv2.LINE_AA); cv2.line(fr,(110,1370),(int(110+860*e),int(1370-80*e)),(56,60,232),24,cv2.LINE_AA)
    put(fr,lab,72)
    if sr is not None: put(fr,sr,1690)
    nc=op.get('nocap')
    if not(nc and nc[0]<=T0<nc[1]): caption(fr,T0)
    return fr
def at(T0):
    k=max(i for i in range(len(S)) if ST[i]<=T0+1e-6); fr=frame(k,T0); L=.42 if S[k][5].get('melt') else .1; u=(T0-ST[k])/L
    if k and u<1:
        p=frame(k-1,T0,0); e=u*u*(3-2*u); fr=p*(1-e)+fr*e
        if L>.2: fr+=65*math.sin(u*math.pi)
    return np.clip(fr,0,255).astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='dep':
        import torch; from transformers import AutoImageProcessor,AutoModelForDepthEstimation
        I='depth-anything/Depth-Anything-V2-Small-hf';p=AutoImageProcessor.from_pretrained(I);mo=AutoModelForDepthEstimation.from_pretrained(I);os.makedirs('dep',exist_ok=True)
        for n in {s[0] for s in S}:
            with torch.inference_mode(): d=mo(**p(images=Image.fromarray(cv2.imread(n+'.png')[...,::-1]),return_tensors='pt')).predicted_depth[0].numpy()
            np.save(f'dep/{n}.npy',d.astype(np.float32))
    elif m=='sheet':
        o=[]
        for k in range(len(S)): PR.clear(); T0=ST[k]+(ST[k+1]-ST[k])*.88; o.append(cv2.resize(at(T0),(216,384),interpolation=cv2.INTER_AREA))
        while len(o)%11: o.append(np.zeros_like(o[0]))
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(o[i:i+11]) for i in range(0,len(o),11)]))
    elif m=='still': cv2.imwrite(sys.argv[3],at(float(sys.argv[2])))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset veryfast -crf 14 -threads 1 -pix_fmt yuv420p part{a:05d}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): ff.stdin.write(at(i/F)[...,::-1].tobytes())
        ff.stdin.close(); ff.wait(); print('ok',a,b)
