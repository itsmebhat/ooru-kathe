# python3 film.py out.mp4 [S05 S07 ...]  full film, or only these shots back to back. Clips S01-S03 stay real clips, the rest are pictures with depth movement
import sys,os,json,subprocess as sp,numpy as np,cv2,re
from cut import C
H=os.path.dirname(os.path.abspath(__file__)); B=H+'/..'; W0,H0=1920,804; FPS=24; WK=os.environ.get('WK','/tmp/kcfilm'); os.makedirs(WK,exist_ok=True); cv2.setNumThreads(int(os.environ.get('NT','2')))
J=json.load(open(H+'/subs.json')); FF=['ffmpeg','-v','error','-y']
# ---- timeline: voice time -> film time, with a silent hole for every group of lines missing in the voice
G=[] # voice is complete
sh=lambda t,k=0:t+sum(g['d'] for g in G if t>=g['at']-.02)
L=[]
for a,b,s in J['subs']: L.append([sh(a) if a>1 else a,sh(a)+(b-a),s,0])
for i,g in enumerate(G):
    t=g['at']+sum(q['d'] for q in G[:i])
    for s,d in g['lines']: L.append([t+.1,t+d-.15,s,1]); t+=d
L.sort(); END=round(J['end']+sum(g['d'] for g in G)+4,2) # last card stays a little
def start(p,after):
    return next((x for x in L if x[0]>=after-.01 and x[2].startswith(p[:len(p)])),None) or sys.exit('no line '+p)
T=[];t=-1
for k,p,m in C: t=start(p,t)[0]; T.append([k,t,m]); t+=.1
T[0][1]=0
for a,b in zip(T,T[1:]+[[0,END,0]]): a.append(b[1])
fr=lambda t:round(t*FPS)
if os.environ.get('SPLIT','1')=='1':
    from close import split; T=split(T,L)
UP=os.environ.get('UP','/home/claude/work/kc/up')+'/%s.jpg' # 4x sharper copies
# ---- noise helpers
rs=np.random.RandomState(4)
def fbm(h,w,s):
    r=np.random.RandomState(s); o=np.zeros((h,w),np.float32); a=1
    for q in (3,6,12,24): g=r.rand(q,q*2+0).astype(np.float32); g=np.hstack([g,g[:,:1]]); o+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); a*=.5
    o-=o.min(); return o/o.max()
MIST=np.hstack([fbm(H0,W0,3)]*2); 
def rainsheet(n,l,s):
    r=np.random.RandomState(s); im=np.zeros((H0,W0),np.float32)
    for _ in range(n):
        x,y=r.randint(0,W0),r.randint(0,H0); k=l*(.6+.8*r.rand()); v=.35+.65*r.rand()
        for o in (-H0,0,H0): cv2.line(im,(x,y+o),(int(x-k*.07),int(y+k)+o),float(v),1,cv2.LINE_AA)
    return cv2.GaussianBlur(im,(3,3),0)
RAIN=[rainsheet(420,46,1),rainsheet(170,90,2)]
YY,XX=np.mgrid[0:H0,0:W0].astype(np.float32)
def crop(a,c):
    h,w=a.shape[:2]; q=min(h,int(w*H0/W0)); y=(h-q)//2; a=a[y:y+q]; x,y,z=c; cw,ch=int(w/z),int(q/z); x0=int(min(max(x*w-cw/2,0),w-cw)); y0=int(min(max(y*q-ch/2,0),q-ch)); return a[y0:y0+ch,x0:x0+cw]
def depth(k,cr=None):
    f=UP[:-4]%k+'.npy'
    f=f if os.path.exists(f) else f'{WK}/{k}.npy'
    if not os.path.exists(f):
        import torch; from transformers import AutoImageProcessor,AutoModelForDepthEstimation; from PIL import Image; torch.set_num_threads(int(os.environ.get('NT','2')))
        global DM
        try: DM
        except NameError: DM=(AutoImageProcessor.from_pretrained('/opt/ai/da'),AutoModelForDepthEstimation.from_pretrained('/opt/ai/da'))
        im=Image.open(pic(k)).convert('RGB')
        with torch.no_grad(): d=DM[1](**DM[0](images=im,return_tensors='pt')).predicted_depth[0].numpy()
        d=(d-d.min())/(d.max()-d.min()); np.save(f,d.astype(np.float32))
    d=np.load(f)
    if cr: d=crop(d,cr)
    d=cv2.resize(d,(W0,H0),interpolation=cv2.INTER_CUBIC); d=cv2.dilate(d,np.ones((9,9),np.uint8)); return cv2.GaussianBlur(d,(0,0),7)
def pic(k):
    if os.path.exists(UP%k): return UP%k
    for e in ('/opt/ai/kc/pictures/%s.png',B+'/pictures/%s.jpg'):
        if os.path.exists(e%k): return e%k
def frames(k,mv,n,seed):
    cr=mv[4] if len(mv)>4 else None
    p=pic(k)
    if not p:
        im=np.zeros((H0,W0,3),np.uint8); cv2.putText(im,k,(840,420),0,3,(90,90,90),4,cv2.LINE_AA)
        for _ in range(n): yield im
        return
    im=cv2.imread(p); im=crop(im,cr or (.5,.5,1)); im=cv2.resize(im,(W0,H0),interpolation=cv2.INTER_AREA if im.shape[1]>W0 else cv2.INTER_LANCZOS4)
    im=cv2.addWeighted(im,1.2,cv2.GaussianBlur(im,(0,0),1.4),-.2,0); D=depth(k,cr); dx,dy,z,fx=mv[:4]; near=D-.45
    b,g,r=[im[...,i].astype(np.float32) for i in range(3)]; warm=np.clip((r-b-40)/80,0,1)*np.clip((r-120)/90,0,1); hot=cv2.GaussianBlur(np.clip((r-225)/25,0,1)*np.clip((g-150)/60,0,1)*np.clip((r-b-30)/60,0,1),(0,0),3); glow=cv2.GaussianBlur(warm,(0,0),40)
    green=cv2.GaussianBlur(np.clip((g-np.maximum(r,b)-2)/14,0,1),(0,0),4)*(.35+.65*D) if 'w' in fx else None; r1=np.random.RandomState(seed); ph=r1.rand(9)*7; du=r1.rand(70,5)
    for i in range(n):
        q=i/max(1,n-1); t=i/FPS; e=(q-.5)
        s=1/(1.035+(z*q if z>0 else -z*(1-q))); X=(XX-W0/2)*s+W0/2; Y=(YY-H0/2)*s+H0/2; hx=.8*np.sin(t*.9+ph[0])+.5*np.sin(t*1.7+ph[1]); hy=.6*np.sin(t*1.1+ph[2])
        X=X+(dx*e*1.6+hx)*near+dx*e*.5+hx*.6; Y=Y+(dy*e*1.6+hy)*near+dy*e*.5+hy*.6
        if green is not None: X=X+green*(1.9*np.sin(t*1.5+XX*.006+YY*.011+ph[3])+1.0*np.sin(t*2.7+XX*.017+ph[4])); Y=Y+green*.8*np.sin(t*1.9+XX*.01+ph[5])
        if 'f' in fx: X=X+hot*(3.0*np.sin(t*9+YY*.09)+2.0*np.sin(t*14+YY*.05+1)); Y=Y+hot*(2.5*np.sin(t*7+XX*.05+YY*.03))
        o=cv2.remap(im,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)
        if 'f' in fx: fl=.09*np.sin(t*8.1+ph[6])+.07*np.sin(t*13.7+ph[7])+.05*np.sin(t*21+ph[8]); o*=(1+fl*(.35*glow+.12))[...,None]
        if 'm' in fx: u=int(t*16+seed*97)%W0; u2=int(t*27+seed*41)%W0; a=(.6*MIST[:,u:u+W0]+.4*MIST[::-1,u2:u2+W0]); a=np.clip(a-.42,0,1)*(1-D)*.75; o=o*(1-a[...,None])+a[...,None]*np.array([200,196,188],np.float32)*min(1,.35+im.mean()/160)
        if 'r' in fx:
            for R,v,al in ((RAIN[0],1500,30),(RAIN[1],2100,42)): o+=np.roll(R,int(t*v+seed*131)%H0,0)[...,None]*al
        if 'd' in fx:
            l=np.zeros((H0,W0),np.float32)
            for x,y,a,sz,sp_ in du: cv2.circle(l,(int((x*W0+t*(12+20*a)+14*np.sin(t+a*9))%W0),int((y*H0-t*(6+18*sp_))%H0)),1+int(sz*2.2),float(.25+.75*abs(np.sin(t*.7+a*8))),-1,cv2.LINE_AA)
            o+=cv2.GaussianBlur(l,(0,0),1.5)[...,None]*np.array([90,130,160],np.float32)*(.25+.75*np.clip(im.mean()/110,0,1))*.55
        yield np.clip(o,0,255).astype(np.uint8)
GR="eq=contrast=0.96:saturation=0.88,colorbalance=rs=0.015:gs=-0.02:rm=0.02:gm=-0.015"
def shot(i,k,a,mv,b):
    n=fr(b)-fr(a); f=f'{WK}/{i:02}_{k}_{n}.mp4'; p=pic(k); key=json.dumps([mv,p and os.path.getmtime(p)]); kf=f+'.key'
    if os.path.exists(f) and os.path.exists(kf) and open(kf).read()==key: return f
    enc=['-frames:v',str(n),'-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-r','24',f]
    if mv==0:
        g=[s for s in json.load(open(H+'/gate1.json'))['shots'] if s['id']==k][0]; v=g['speed'] if k!='S02' else 1; slow=f"setpts=PTS/{v},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1," if v<1 else ''
        c=f"crop={g['zoomcrop']},scale=1920:804:flags=lanczos,unsharp=5:5:0.5" if g.get('zoomcrop') else f"scale=1920:1080:flags=lanczos,crop={g['crop']}"
        sp.run(FF+['-ss',str(g['in']),'-i',f'{B}/clips/{k}.mp4','-vf',f"{slow}{c},setsar=1,eq=gamma={g['gamma']},{GR},vignette=PI/7,noise=alls=7:allf=t,tpad=stop_mode=clone:stop=6",'-an',*enc],check=True)
    else:
        P=sp.Popen(FF+['-f','rawvideo','-pix_fmt','bgr24','-s',f'{W0}x{H0}','-r','24','-i','-','-vf',f"{GR},vignette=PI/7,noise=alls=7:allf=t",*enc],stdin=sp.PIPE)
        for x in frames(k,mv,n,i): P.stdin.write(x.tobytes())
        P.stdin.close(); P.wait()
    open(kf,'w').write(key); return f
if __name__=='__main__':
    out=sys.argv[1]; only=sys.argv[2:]
    if '--list' in only: [print(k,round(a,2),round(b-a,2)) for k,a,m,b in T]; print('end',END,'shortest',min(b-a for k,a,m,b in T)); sys.exit()
    if 'PART' in os.environ: # one of several workers, e.g. PART=0/4
        q,m_=map(int,os.environ['PART'].split('/')); [shot(i,k,a,m,b) for i,(k,a,m,b) in enumerate(T) if i%m_==q]; sys.exit()
    fs=[shot(i,k,a,m,b) for i,(k,a,m,b) in enumerate(T) if not only or k in only]; open(WK+'/l.txt','w').write(''.join(f"file '{f}'\n" for f in fs))
    if only: sp.run(FF+['-f','concat','-safe','0','-i',WK+'/l.txt','-c','copy',out],check=True); sys.exit()
    json.dump(dict(end=END,lines=L,gaps=G,cuts=[[k,a,b] for k,a,m,b in T]),open(WK+'/tl.json','w'),ensure_ascii=False); print('picture track ready',END)
