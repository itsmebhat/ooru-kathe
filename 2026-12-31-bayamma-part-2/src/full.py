import cv2,numpy as np,subprocess,math,json,re,sys,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/work/bm2'); cv2.setNumThreads(1)
W,H,F=1080,1920,30
CAPS=json.load(open('caps.json'))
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
# image, crop(x,y,w), start, camera(cx,cy,z0,z1,sway), texts[(s,size,x,y,color,time,mode,occluded)], opts. 'mNN' = stop-motion frames
F0=(0,0,940)
S=[
('p11',F0,0,(560,560,1.0,1.08,20),[("ಬಾಯಮ್ಮ",250,540,1150,Y,-1,'still',0),("HER HUSBAND = 4 NAMES?!",150,540,1370,C,-1,'still',0)],{}),
('door',(250,120,560),1.42,(560,560,1.12,1.0,10),[('EVERYWHERE',210,540,1330,Y,1.86,'pop',0)],{}),
('parbu',(215,505,385),2.72,(480,400,1.0,1.14,12),[('HER HUSBAND?',200,540,1310,Y,3.3,'pop',0)],{}),
('m01',F0,4.18,(540,700,1.0,1.08,0),[('NAME CHANGES',185,540,1170,Y,4.5,'pop',0),('EVERY FEW KM',165,540,1360,C,5.3,'rise',0)],{'mo':(0,11,8)}),
('p10',F0,6.86,(560,700,1.0,1.12,24),[('ALL HIS NAMES',190,540,300,C,7.12,'pop',0)],{}),
('p02',F0,8.26,(560,760,1.0,1.12,16),[('ONE SECRET',240,540,1330,Y,8.64,'pop',0)],{}),
('p02b',F0,9.9,(560,760,1.12,1.18,10),[('WAIT FOR IT',220,540,1330,C,10.04,'pop',0)],{'cut':1}),
('shop',(60,0,665),10.96,(330,1120,1.0,1.16,26),[('ಮಂಗಳೂರು',150,540,330,C,11.16,'rise',0),('ಪರ್ಬು',330,540,560,Y,12.36,'pop',0)],{'shake':12.36}),
('shop',(60,420,430),13.18,(500,900,1.0,1.10,14),[('ಪರ್ಬುಲೆ!',270,540,430,Y,13.24,'pop',0),('TAKE YOUR CHANGE!',135,540,1340,C,13.96,'rise',0)],{'shake':13.24}),
('p03',F0,15.06,(560,760,1.0,1.10,26),[('ಮಲ್ಪೆ',230,540,1280,C,15.8,'pop',0)],{}),
('p03',(170,330,560),17.4,(560,560,1.0,1.12,14),[('ನಾಯ್ಕೆರ್',300,540,1290,Y,18.02,'pop',0)],{'shake':18.02}),
('p04',F0,19.2,(560,700,1.0,1.10,26),[('ಬ್ರಹ್ಮಾವರ',190,540,1290,C,19.66,'pop',0)],{}),
('p04',(290,330,600),20.72,(440,520,1.0,1.12,14),[('ನಾಯ್ಕ್‌ರು',310,540,1290,Y,21.5,'pop',0)],{'shake':21.5}),
('p05',F0,22.5,(560,900,1.0,1.08,24),[('ಗೋವಾ',260,540,1290,C,22.88,'pop',0)],{}),
('p05',(380,110,540),23.66,(560,600,1.0,1.12,14),[('ಪಾತ್ರಾಂವ್!',280,540,1290,Y,23.72,'pop',0)],{'shake':23.72}),
('p06',F0,24.72,(480,560,1.0,1.10,24),[('4 NAMES',330,540,1300,Y,25.82,'pop',0)],{}),
('p06b',(120,180,600),26.88,(540,640,1.0,1.12,14),[('NOT ON HIS',160,540,1200,C,27.4,'rise',0),('AADHAAR CARD!',190,540,1380,Y,28.5,'pop',0)],{}),
('p07',F0,29.1,(560,1000,1.0,1.10,24),[('YOU PEOPLE',220,540,300,Y,30.72,'pop',0),('TOLD US',220,540,520,C,31.2,'pop',0)],{}),
('p07',(330,900,430),31.72,(560,600,1.0,1.08,10),[],{'dark':.42,'bub':[(31.8,'Our village they are called as baimma and nayaker...❤️',330),(32.15,"From Brahmavara towards north, upto Baindur Parbule is Naikru. In Goa Pathram",720)]}),
('box',(45,5,665),32.92,(560,1080,1.0,1.10,20),[('THE SECRET?',230,540,400,Y,33.9,'pop',0)],{'glow':1}),
('box',(130,300,500),34.62,(560,560,1.0,1.18,14),[('WHAT EACH',190,540,1160,C,35.12,'rise',0),('NAME MEANS',220,540,1360,Y,35.5,'pop',0)],{'glow':1}),
('throne',(45,5,665),36.5,(520,980,1.0,1.10,26),[('ಪರ್ಬು',250,540,330,C,36.68,'pop',0),('= ಪ್ರಭು',250,540,570,Y,38.08,'pop',0)],{'src':'Source: Tulu Research blog'}),
('throne',(215,425,385),38.88,(560,420,1.12,1.0,12),[('LORD',430,540,1270,Y,39.0,'pop',0)],{'shake':39.0}),
('p08',F0,39.76,(540,700,1.0,1.10,26),[('ನಾಯ್ಕೆರ್',210,540,1160,C,39.94,'pop',0),('ನಾಯ್ಕ್‌ರು',210,540,1360,C,40.98,'pop',0)],{}),
('p10',(100,420,540),41.9,(560,560,1.0,1.10,14),[('= ನಾಯಕ',250,540,1330,Y,42.6,'pop',0)],{}),
('p08',(170,300,580),43.9,(560,560,1.0,1.10,14),[('LEADER',360,540,1300,Y,44.0,'pop',0)],{'shake':44.0}),
('p05',F0,45.0,(560,800,1.08,1.0,24),[('ಪಾತ್ರಾಂವ್',240,540,1160,C,45.06,'pop',0),('PORTUGUESE',220,540,1370,Y,46.56,'pop',0)],{'src':'patrão: Cambridge Dictionary'}),
('p09',F0,47.44,(540,760,1.0,1.16,20),[('BOSS',470,540,1290,Y,48.04,'pop',0)],{'shake':48.04}),
('m09',F0,49.1,(540,720,1.15,1.25,0),[('SEE IT?',240,540,1310,C,49.2,'pop',0)],{'mo':(3,8,9)}),
('p04',F0,50.02,(560,700,1.1,1.16,20),[('DIFFERENT ಊರು',175,540,1290,C,50.32,'pop',0)],{}),
('p03',F0,51.0,(560,700,1.1,1.16,20),[('DIFFERENT NAME',175,540,1290,C,51.06,'pop',0)],{}),
('p08',F0,51.92,(540,700,1.0,1.08,24),[('EVERYWHERE',220,540,1180,C,52.04,'pop',0)],{}),
('m09',F0,53.0,(540,720,1.0,1.12,0),[('THE BOSS!',330,540,1300,Y,53.84,'pop',0)],{'mo':(0,11,8),'shake':53.9}),
('door',(60,20,850),54.66,(560,560,1.0,1.08,20),[('AND ಬಾಯಮ್ಮ?',210,540,1330,Y,54.96,'pop',0)],{}),
('p11',(180,60,560),55.86,(560,600,1.0,1.08,12),[],{}),
('young_smile',F0,57.0,(560,300,1.05,1.0,14),[('ELDER SISTER',205,540,1330,Y,57.34,'pop',0)],{'melt':1}),
('p11',F0,58.72,(560,560,1.0,1.10,20),[('NO LORD',200,540,960,C,58.96,'pop',0),('NO LEADER',200,540,1150,C,59.78,'pop',0),('NO BOSS',200,540,1340,RD,60.7,'pop',0)],{}),
('p12',F0,61.38,(560,760,1.0,1.12,26),[('ASK HIM',210,540,1160,C,62.88,'rise',0),('SOMETHING',230,540,1370,Y,63.4,'pop',0)],{}),
('p13',F0,64.06,(560,800,1.0,1.10,26),[('"ONE MINUTE!"',210,540,1300,Y,64.96,'pop',0)],{}),
('p13b',(180,460,640),65.54,(540,540,1.0,1.10,14),[('"I WILL ASK HER"',185,540,1300,C,65.64,'pop',0)],{'shake':65.9}),
('p14',F0,66.96,(520,700,1.0,1.08,24),[],{}),
('m14',F0,67.72,(540,760,1.0,1.07,0),[('REAL BOSS!',310,540,1300,Y,67.94,'pop',0)],{'mo':(4,11,8),'shake':67.94}),
('p11b',F0,68.9,(560,560,1.0,1.10,20),[('YOUR HOUSE',210,540,1160,C,69.38,'pop',0),('ALSO, NO?',240,540,1370,Y,69.9,'pop',0)],{}),
('p01',F0,70.62,(560,700,1.0,1.10,26),[('IN YOUR ಊರು?',200,540,1290,Y,71.7,'pop',0)],{}),
('friends',(45,0,665),72.52,(540,1150,1.0,1.10,24),[('COMMENT',260,540,340,Y,72.62,'pop',0),('NAME + PLACE',190,540,560,C,73.3,'pop',0)],{}),
('p15',F0,74.58,(500,760,1.0,1.08,20),[('SEND TO ONE HUSBAND',160,540,1310,C,74.9,'rise',0)],{}),
('p15',(60,330,620),76.18,(500,560,1.0,1.10,12),[('THINKS HE IS',170,540,1150,C,76.64,'pop',0),('THE BOSS 😎'[:8],290,540,1360,Y,77.86,'pop',0)],{}),
('p16b',F0,78.36,(560,700,1.0,1.08,20),[('FOLLOW',210,540,1160,C,78.5,'pop',0),('@oorukathe',190,540,1370,Y,78.96,'pop',0)],{}),
]
END=80.1; ST=[s[2] for s in S]+[END]
BB={}
def bubble(t):
    if t not in BB:
        f=ImageFont.truetype(SANS,50); t2=t.replace('❤️','').strip(); w=[];l=''
        for q in t2.split():
            if f.getlength(l+' '+q)>820: w.append(l);l=q
            else: l=(l+' '+q).strip()
        w.append(l); h=66*len(w)+110; im=Image.new('RGBA',(W,h+20),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((70,8,1010,h),42,fill=(252,250,245,255)); d.text((110,34),'From your comments',font=ImageFont.truetype(SANS,30),fill=(190,120,20,255))
        for i,q in enumerate(w): d.text((110,80+66*i),q,font=f,fill=(30,26,24,255))
        BB[t]=np.array(im).astype(np.float32)
    return BB[t]
def load(n):
    im=cv2.imread('A.png' if 0 else n+'.png')
    if n=='family': m=np.zeros(im.shape[:2],np.uint8); cv2.circle(m,(453,681),3,255,-1); im=cv2.inpaint(im,m,3,cv2.INPAINT_TELEA)
    if n=='sweets2': pass
    return im
def prep(k):
    n,(x,y,w),*_=S[k]
    if n[0]=='m':
        a,b,_f=S[k][5]['mo']; L=[cv2.imread(f'mo/{n[1:]}_{i:02d}.jpg') for i in range(a,b+1)]
        return L,np.zeros((H,W),np.float32),0.,None,[(text(*q[:5]),)+tuple(q[5:]) for q in S[k][4]],None
    h=int(w*H/W); im=load(n)
    if h>im.shape[0]: im=cv2.copyMakeBorder(im,0,h-im.shape[0],0,0,cv2.BORDER_REFLECT)
    y=min(y,im.shape[0]-h); assert y>=0 and x+w<=im.shape[1],(n,im.shape,x,y,w,h)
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
    if 'mo' in op:
        n=len(im); q=u*op['mo'][2]; q=q%(2*n-2); q=q if q<=n-1 else 2*n-2-q; i=int(q); f_=0; im=im[i] if f_<=0 or i+1>=n else cv2.addWeighted(im[i],1-f_,im[i+1],f_,0)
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
    for (b0,bt,by) in op.get('bub',[]):
        v=T0-b0
        if v>=0: a=bubble(bt).copy(); a[...,3]*=min(1,v/.12); put(fr,a,int(by+60*(1-back(v/.3))))
    put(fr,lab,130)
    if sr is not None: put(fr,sr,1690)
    nc=op.get('nocap')
    if not(nc and nc[0]<=T0<nc[1]): caption(fr,T0)
    return fr
def at(T0):
    k=max(i for i in range(len(S)) if ST[i]<=T0+1e-6); fr=frame(k,T0); L=.42 if S[k][5].get('melt') else (.06 if S[k][5].get('cut') else .1); u=(T0-ST[k])/L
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
