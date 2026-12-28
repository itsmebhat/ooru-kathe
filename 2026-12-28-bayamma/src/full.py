import cv2,numpy as np,subprocess,math,json,re,sys,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/work/bayamma'); cv2.setNumThreads(1)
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
lab=Image.new('RGBA',(W,H),(0,0,0,0)); _d=ImageDraw.Draw(lab); _f=ImageFont.truetype(SANS,25); _d.text((64,232),'AI illustration',font=_f,fill=(255,250,235,215),stroke_width=2,stroke_fill=(0,0,0,140)); lab=np.array(lab)[210:275].astype(np.float32)
def srcl(s):
    im=Image.new('RGBA',(W,60),(0,0,0,0)); ImageDraw.Draw(im).text((540,30),s,font=ImageFont.truetype(SANS,29),fill=(255,250,235,235),anchor='mm',stroke_width=3,stroke_fill=(0,0,0,170)); return np.array(im).astype(np.float32)
def put(fr,a,y): r=fr[y:y+a.shape[0]]; al=a[...,3:]/255; r[:]=r*(1-al)+a[...,2::-1]*al
# image, crop(x,y,w), start, camera(cx,cy,z0,z1,sway), texts[(s,size,x,y,color,time,mode,occluded)], opts
S=[
('door',(60,20,850),0,(560,560,1.0,1.10,20),[('ಬಾಯಮ್ಮ',290,540,1140,Y,-1,'still',0),('MEANS WHAT?!',160,540,1370,C,-1,'still',0)],{}),
('shock',(20,0,665),A['dont'],(500,960,1.0,1.12,24),[('WHAT DID',170,540,400,C,A['dont']+.1,'pop',0),('YOU SAY?!',210,540,590,Y,A['dont']+.75,'pop',0)],{}),
('boy',(170,470,405),A['tulu'],(560,470,1.0,1.18,14),[('ಬಾಯಿ = MOUTH',200,540,1240,Y,A['tulu']+1.1,'pop',0)],{}),
('shock',(150,385,440),A['so'],(506,560,1.0,1.15,12),[('MOUTH ಅಮ್ಮ?!',200,540,1330,Y,A['so']+.5,'pop',0)],{'shake':A['so']+.5}),
('friends',(45,0,665),A['no'],(540,1150,1.0,1.14,24),[('NO!',330,540,450,RD,A['no'],'pop',0),('ASK ANYONE',150,540,690,C,A['no']+.75,'rise',0)],{}),
('whisper',(45,0,665),A['nei']+.9,(560,1040,1.0,1.16,26),[('EVERYBODY SAYS IT',150,540,330,C,A['nei']+1,'rise',0),('HARDLY ANYONE KNOWS',170,540,500,Y,A['hard'],'pop',0)],{}),
('box',(45,5,665),A['today'],(560,1080,1.0,1.18,20),[('THE TRUTH',250,540,400,Y,A['today']+.4,'pop',0)],{'glow':1}),
('door',(250,120,560),A['after'],(560,660,1.14,1.0,10),[('NEVER THE SAME AGAIN',150,540,1330,C,A['after']+1.3,'rise',0)],{}),
('parbu',(45,5,665),A['first'],(544,1010,1.0,1.12,26),[('HER HUSBAND',210,540,430,Y,A['first']+.8,'pop',0)],{}),
('parbu',(215,505,385),A['bec'],(480,400,1.0,1.14,12),[('EVEN BIGGER?!',190,540,1290,C,A['bec']+2.4,'pop',0)],{}),
('shop',(60,0,665),A['parbu'],(330,1120,1.0,1.18,26),[('ಪರ್ಬುಲೆ!',270,540,520,Y,A['pl'],'pop',0),('TEN RUPEES BALANCE!',122,540,1330,C,A['pl']+.7,'rise',0)],{'shake':A['pl']}),
('parbu',(45,5,665),A['res'],(544,1000,1.12,1.22,18),[('ಪರ್ಬು',250,540,360,C,A['res']+.4,'rise',0),('= ಪ್ರಭು ?',260,540,650,Y,A['res']+4.0,'pop',0)],{'dark':.62,'src':'Source: Tulu Research blog'}),
('throne',(45,5,665),A['pm'],(520,980,1.16,1.0,26),[('LORD',470,540,430,Y,A['lord'],'pop',1)],{'shake':A['lord'],'occ':((480,900,600,1200),(80,560,200,800))}),
('throne',(215,425,385),A['ten'],(700,420,1.0,1.14,12),[('TEN RUPEES,',190,540,1120,C,A['ten'],'pop',0),('MY LORD',230,540,1330,Y,A['my'],'pop',0)],{}),
('door',(250,120,560),A['sif']-.05,(560,560,1.0,1.16,10),[('SO WHO IS SHE?',190,540,1330,Y,A['who']-.1,'pop',0)],{'dark':.55}),
('dusk',(45,5,665),A['gate'],(560,1080,1.0,1.10,26),[],{}),
('family',(45,0,665),A['ins'],(540,1100,1.0,1.14,24),[('KONKANI',260,540,420,Y,A['ins']+1.4,'pop',0)],{}),
('boy',(45,0,665),A['some'],(560,1000,1.0,1.18,24),[('ಬಾಯಿ!',340,540,450,Y,A['bai'],'pop',0)],{'shake':A['bai']}),
('friends',(210,445,415),A['nob'],(560,700,1.0,1.10,14),[('NOBODY OPENS',160,540,1160,C,A['nob']+.15,'rise',0),('THE MOUTH',200,540,1340,Y,A['nob']+.8,'pop',0)],{}),
('door',(0,0,940),A['one'],(600,900,1.0,1.08,26),[('SHE COMES OUT!',180,540,1330,Y,A['one']+.35,'pop',0)],{}),
('whisper',(45,300,540),A['dw']+.5,(560,560,1.0,1.14,20),[('TULU NEIGHBOURS',170,540,1230,C,A['dw']+1.6,'rise',0),('HEARD IT DAILY',160,540,1390,Y,A['dw']+3.4,'pop',0)],{'src':'Source: Daijiworld, 5 Dec 2026'}),
('sweets2',(130,0,814),A['took'],(540,640,1.0,1.12,22),[('ಬಾಯಿ',165,285,1230,C,A['took']+1.0,'pop',0),('+ ಅಮ್ಮ',165,765,1230,Y,A['added']+1.4,'pop',0)],{'src':'Source: Daijiworld, 5 Dec 2026'}),
('shop',(60,0,665),A['whole'],(600,1000,1.18,1.0,26),[('WHOLE ಊರು COPIED',170,540,480,Y,A['whole']+.5,'pop',0)],{}),
('friends',(45,0,665),A['asked'],(540,1200,1.12,1.22,20),[('NOBODY ASKED!',200,540,470,C,A['asked']+.1,'pop',0)],{}),
('box',(130,300,500),A['truth'],(560,560,1.0,1.22,14),[('THE TRUTH IS...',190,540,1240,Y,A['truth']+.5,'pop',0)],{'glow':1}),
('door',(250,120,560),A['kon'],(560,560,1.0,1.18,10),[('ಬಾಯಿ = MOUTH',180,540,1330,C,A['kon']+.5,'rise',0)],{'strike':A['kon']+1.7}),
('young_smile',(0,0,940),A['es']-.35,(560,300,1.05,1.0,14),[('ELDER SISTER',215,540,1560,Y,A['es'],'pop',0)],{'melt':1,'nocap':(A['es']-.4,A['diff']-.05)}),
('dusk',(45,5,665),A['diff'],(560,1080,1.12,1.0,26),[('DIFFERENT HOUSE',160,540,330,C,A['diff']+.2,'rise',0),('DIFFERENT LANGUAGE',160,540,500,C,A['lang'],'rise',0)],{}),
('sibs',(0,0,940),A['years'],(560,560,1.0,1.14,26),[('ಅಕ್ಕ',380,540,1230,Y,A['years']+2.35,'pop',0)],{}),
('sweets',(0,0,940),A['every'],(540,860,1.0,1.16,26),[('YOUR ಬಾಯಮ್ಮ STORY?',170,540,350,Y,A['every']+.5,'pop',0),('COMMENT',230,540,1330,C,A['tell']+.4,'pop',0)],{}),
('friends',(45,0,665),A['share'],(700,1150,1.1,1.0,24),[('SEND TO THAT FRIEND',160,540,480,Y,A['share']+.4,'pop',0)],{}),
('shock',(20,0,665),A['still'],(500,960,1.1,1.0,24),[('WHO STILL',160,540,400,C,A['still'],'rise',0),("DOESN'T KNOW",200,540,580,Y,A['still']+.4,'pop',0)],{}),
('young_gate',(45,0,665),A['fol']-.08,(620,780,1.0,1.08,20),[('FOLLOW',210,540,340,C,A['fol']-.1,'pop',0),('@oorukathe',170,540,1330,Y,A['fol']+.2,'pop',0)],{'nocap':(86,90)}),
]
END=87.9; ST=[s[2] for s in S]+[END]
def load(n):
    im=cv2.imread('A.png' if 0 else n+'.png')
    if n=='family': m=np.zeros(im.shape[:2],np.uint8); cv2.circle(m,(453,681),3,255,-1); im=cv2.inpaint(im,m,3,cv2.INPAINT_TELEA)
    if n=='sweets2': pass
    return im
def prep(k):
    n,(x,y,w),*_=S[k]; h=int(w*H/W); im=load(n); y=min(y,im.shape[0]-h); assert y>=0 and x+w<=im.shape[1],(n,im.shape,x,y,w,h)
    d=np.load(f'dep/{n}.npy'); d=cv2.resize(d,(im.shape[1],im.shape[0]))
    im=cv2.resize(im[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_LANCZOS4 if w<W else cv2.INTER_AREA); d=cv2.resize(d[y:y+h,x:x+w],(W,H)); d=(d-d.min())/(np.ptp(d)+1e-6)
    if w<620: b=cv2.GaussianBlur(im,(0,0),2.2); im=cv2.addWeighted(im,1.45,b,-.45,0)
    ds=cv2.GaussianBlur(cv2.dilate(d,np.ones((61,61))),(0,0),48); mk=None; o=S[k][5].get('occ')
    if o: a,b=[float(np.median(d[q[1]:q[3],q[0]:q[2]])) for q in o]; mk=cv2.GaussianBlur(np.clip((d-(b+(a-b)*.4))/((a-b)*.25),0,1),(0,0),1.5)
    return im,ds,float(ds.mean()),mk,[(text(*q[:5]),)+tuple(q[5:]) for q in S[k][4]],(srcl(S[k][5]['src']) if 'src' in S[k][5] else None)
PR={}
def frame(k,T0,over=1):
    if k not in PR:
        for q in list(PR):
            if q<k-1: del PR[q]
        PR[k]=prep(k)
    im,ds,dm,mk,tx,sr=PR[k]; op=S[k][5]; cx,cy,z0,z1,sw=S[k][3]; t=(T0-ST[k])/max(ST[k+1]-ST[k],.1); u=T0-ST[k]
    punch=.05*(1-ease(u/.35)) if k else 0; z=(z0+(z1-z0)*t+punch)*(1+.09*(ds-dm)*t); sx=(ds-.4)*sw*math.sin(t*3.2-.6); jx=jy=0
    if 'shake' in op and T0>op['shake']: q=T0-op['shake']; e=math.exp(-q*7)*16; jx,jy=e*math.sin(q*80),e*math.sin(q*67+1)
    X=((xx-cx)/z+cx+sx+jx).astype(np.float32); Yy=((yy-cy)/z+cy+jy).astype(np.float32)
    fr=cv2.remap(im,X,Yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32); oc=cv2.remap(mk,X,Yy,cv2.INTER_LINEAR) if mk is not None else None
    if 'dark' in op: fr*=op['dark']+.0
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
    put(fr,lab,130)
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
