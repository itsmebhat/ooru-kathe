# Drawing layer over engine.so. A Stage collects shapes (moved by a transform stack); render() lights them as carved stone.
import ctypes,numpy as np,cv2,math,os,re
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__)); NP=40; TS=2048
def _build():
    so,c=D+'/engine.so',D+'/engine.c'
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(c): os.system(f'gcc -O3 -march=native -ffast-math -shared -fPIC -o {so}.{os.getpid()} {c} -lm && mv {so}.{os.getpid()} {so}')
_build(); L=ctypes.CDLL(D+'/engine.so'); fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
# ---- stone texture (tileable): grain, pits, bedding bands, chisel strokes
def _tex():
    f='/tmp/stonetex3.npz'
    if os.path.exists(f):
        try: z=np.load(f); return z['h'],z['a'],z['c']
        except Exception: pass
    r=np.random.default_rng(7)
    def noise(sx,sy=None):
        q=np.fft.rfft2(r.normal(size=(TS,TS)).astype(np.float32)); fy=np.fft.fftfreq(TS)[:,None];fx=np.fft.rfftfreq(TS)[None]; sy=sy or sx
        o=np.fft.irfft2(q*np.exp(-2*np.pi**2*((fx*sx)**2+(fy*sy)**2)),s=(TS,TS)); return (o/o.std()).astype(np.float32)
    grain=noise(1.1)*.55+noise(3)*.5+noise(9)*.8; pits=-np.clip(noise(4)-1.75,0,3)*3.2; ch=np.zeros((TS,TS),np.float32)
    ang=noise(130)*.5-.9
    for i in range(9500):  # short parallel strokes, direction drifts slowly over the wall
        x,y=r.integers(0,TS,2); a=ang[y,x]+r.normal()*.12; l=r.uniform(12,34); dx,dy=math.cos(a)*l,math.sin(a)*l; v=float(-r.uniform(.7,2.0))
        for ox in ((0,TS) if x<60 else (0,-TS) if x>TS-60 else (0,)):
            for oy in ((0,TS) if y<60 else (0,-TS) if y>TS-60 else (0,)): cv2.line(ch,(int(x+ox-dx),int(y+oy-dy)),(int(x+ox+dx),int(y+oy+dy)),v,int(r.integers(2,5)),cv2.LINE_AA)
    ch=cv2.GaussianBlur(ch,(0,0),1.1,borderType=cv2.BORDER_WRAP) if False else cv2.GaussianBlur(ch,(0,0),1.1)
    h=(grain*.62+pits+ch*1.15).astype(np.float32)
    a=.5+.11*noise(60,14)+.10*noise(5)+.07*noise(1.2)+.07*noise(200,60); a=np.clip(a,0,1).astype(np.float32); c=(grain*.5+pits*.5).astype(np.float32)
    np.savez(f'{f}.{os.getpid()}.npz',h=h,a=a,c=c); os.replace(f'{f}.{os.getpid()}.npz',f); return h,a,c
TXH,TXA,_=_tex(); TXH=np.ascontiguousarray(TXH);TXA=np.ascontiguousarray(TXA)
# ---- text maps: distance to the edge of each letter
FONTS={'cinzel':'cinzel-900.ttf','slab':'alfa-slab.ttf','baloo':'baloo-800.ttf'}; _T={}; ATL=[np.zeros(1024,np.float32)]; _off=[1]
def textmap(s,font='slab',sp=0,px=200,grow=0):
    k=(s,font,sp,grow)
    if k in _T: return _T[k]
    f=ImageFont.truetype(f'{D}/fonts/{FONTS[font]}',px*2); w=int(sum(f.getlength(c)+sp*2*px for c in s))+80; im=Image.new('L',(w,int(px*2*1.5))); d=ImageDraw.Draw(im); X=40
    for i,c in enumerate(s): d.text((X,px*2*1.12),c,255,font=f,anchor='ls'); X+=f.getlength(s[i:i+2])-(f.getlength(s[i+1]) if i+1<len(s) else 0)+sp*2*px
    a=np.array(im)
    if grow: a=(cv2.distanceTransform((np.pad(a,60)<128).astype(np.uint8),cv2.DIST_L2,5)<grow*2).astype(np.uint8)*255
    ys,xs=np.where(a>0); a=a[max(ys.min()-6,0):ys.max()+7,max(xs.min()-6,0):xs.max()+7]; m=cv2.distanceTransform((a>127).astype(np.uint8),cv2.DIST_L2,5)
    m=cv2.resize(m,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA).astype(np.float32)/2; m=np.ascontiguousarray(m); off=_off[0]; n=(m.size+1023)//1024+1; b=np.zeros(n*1024,np.float32); b[:m.size]=m.ravel(); ATL.append(b); _off[0]+=n
    _T[k]=(off,m.shape[1],m.shape[0]); return _T[k]
# ---- paths: "M x,y L.. C.. Q.. Z" -> points
_P={}
def flat(d,n=9):
    if d in _P: return _P[d]
    tk=re.findall(r'[MLCQHVZ]|-?\d*\.?\d+(?:e-?\d+)?',d); o=[];i=0;c=None;cur=(0,0)
    def num():
        nonlocal i; v=float(tk[i]); i+=1; return v
    while i<len(tk):
        if tk[i].isalpha(): c=tk[i]; i+=1
        if c=='Z': continue
        if c in 'ML': cur=(num(),num()); o.append(cur)
        elif c=='H': cur=(num(),cur[1]); o.append(cur)
        elif c=='V': cur=(cur[0],num()); o.append(cur)
        elif c=='Q':
            a=(num(),num());b=(num(),num())
            for j in range(1,n+1): t=j/n;u=1-t;o.append((u*u*cur[0]+2*u*t*a[0]+t*t*b[0],u*u*cur[1]+2*u*t*a[1]+t*t*b[1]))
            cur=b
        elif c=='C':
            a=(num(),num());e=(num(),num());b=(num(),num())
            for j in range(1,n+1): t=j/n;u=1-t;o.append((u**3*cur[0]+3*u*u*t*a[0]+3*u*t*t*e[0]+t**3*b[0],u**3*cur[1]+3*u*u*t*a[1]+3*u*t*t*e[1]+t**3*b[1]))
            cur=b
    r=np.array(o,np.float32)
    if len(_P)<4000: _P[d]=r
    return r
MODE={'max':0,'add':1,'sub':2,'over':3,'paint':4}; PR={'round':0,'lin':1,'smooth':2}
class Stage:
    def __init__(s,base=(.86,.50,.215),SS=1.0): s.P=[];s.pts=[];s.np=0;s.M=[(1.0,0.0,0.0,0.0,1.0)];s.base=base;s.SS=SS;s.push(0,0,1,0)if 0 else None;s.zb=[0.0];s.M=[(SS,0.0,0.0,0.0,1)]; s.post=[]; s.ro=1.0
    # transform = scale,rot,tx,ty,flip
    def push(s,x=0,y=0,sc=1,r=0,flip=1,z=0):
        S,R,X,Y,F=s.M[-1]; nx,ny=s.xy(x,y); s.M.append((S*sc,R+math.radians(r)*F,nx,ny,F*flip)); s.zb.append(s.zb[-1]+z*S); return s
    def pop(s): s.M.pop(); s.zb.pop()
    def __enter__(s): return s
    def __exit__(s,*a): s.pop()
    at=push
    def xy(s,x,y):
        S,R,X,Y,F=s.M[-1]; x*=S*F;y*=S; c,q=math.cos(R),math.sin(R); return X+x*c-y*q,Y+x*q+y*c
    def _b(s,ty,o):
        p=np.zeros(NP,np.float32); S,R,X,Y,F=s.M[-1]; p[0]=ty;p[1]=MODE[o.get('m','max')];p[2]=o.get('k',0)*S;p[3]=PR[o.get('p','round')]; c=o.get('c')
        if c is not None: p[4:7]=c;p[7]=o.get('ca',1)
        p[8]=o.get('g',0); p[36]=o.get('ro',s.ro); gr=o.get('gr')
        if gr: # (type,amp,wavelength px or count,gx,gy,angle,curve)
            t,a,f,gx,gy,an,cv=gr; p[28]=t;p[29]=a*S; X0,Y0=s.xy(gx,gy);p[31]=X0;p[32]=Y0; p[30]=(math.pi/(f*S)) if t in(1,3) else f/2; q=R+math.radians(an)*F; p[33]=math.cos(q);p[34]=math.sin(q); p[35]=cv/S
        return p
    def _z(s,o): return s.zb[-1]+o.get('z',0)*s.M[-1][0]
    def ell(s,x,y,a,b,h,r=0,**o):
        p=s._b(0,o);S,R,_,_,F=s.M[-1];X,Y=s.xy(x,y);q=R+math.radians(r)*F;p[9:17]=X,Y,max(a*S,.5),max(b*S,.5),math.cos(q),math.sin(q),s._z(o) if o.get('m','max') in('max','over') else 0,h*S;s.P.append(p)
    def cap(s,x1,y1,r1,x2,y2,r2,fl=1,z2=None,**o):
        p=s._b(1,o);S=s.M[-1][0];z=s._z(o);p[9:18]=*s.xy(x1,y1),r1*S,*s.xy(x2,y2),r2*S,z,z if z2 is None else s.zb[-1]+z2*S,fl;s.P.append(p)
    def _pt(s,d):
        a=flat(d) if isinstance(d,str) else np.asarray(d,np.float32); S,R,X,Y,F=s.M[-1];c,q=math.cos(R),math.sin(R);x=a[:,0]*S*F;y=a[:,1]*S; b=np.stack([X+x*c-y*q,Y+x*q+y*c],1).astype(np.float32); i=s.np;s.pts.append(b);s.np+=len(b);return i,len(b)
    def poly(s,d,h,b,**o):
        p=s._b(2,o);S=s.M[-1][0];i,n=s._pt(d);p[9:14]=s._z(o) if o.get('m','max') in('max','over') else 0,h*S,b*S,i,n;s.P.append(p)
    def line(s,d,w,h,**o):
        p=s._b(3,o);S=s.M[-1][0];i,n=s._pt(d);p[9:14]=s._z(o) if o.get('m','max') in('max','over') else 0,h*S,w*S,i,n;s.P.append(p)
    def rect(s,x,y,w,h,ht,b,**o): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],ht,b,**o)
    def text(s,t,x,y,size,h=10,b=14,r=0,w=None,font='slab',sp=.02,grow=0,**o):
        off,tw,th=textmap(t,font,sp,grow=grow); S,R,_,_,F=s.M[-1]; k=size/200
        if w: k=min(k,w/tw)
        o.setdefault('p','lin'); p=s._b(4,o); X,Y=s.xy(x,y); q=R+math.radians(r); p[9:20]=X,Y,k*S,math.cos(q),math.sin(q),s._z(o) if o.get('m','max') in('max','over') else 0,h*S,b/k*.999 if o.get('abs') else b,off,tw,th; s.P.append(p); return tw*k,th*k
    # gold letters standing in a dark cut. k 0..1 or a list per letter = how far each letter is carved
    def gold(s,t,x,y,size,k=1,w=None,r=0,font='slab',c=None,g=.55,sp=.03,z=0,dark=(.085,.03,.012),h=15,grow=13):
        f=ImageFont.truetype(f'{D}/fonts/{FONTS[font]}',200); A=[f.getlength(q)+sp*200 for q in t]; T=sum(A)-sp*200; q=size/200
        if w: q=min(q,w/T)
        ks=k if isinstance(k,(list,tuple)) else [k]*len(t); X=-T/2; b=f.getbbox('H',anchor='ls'); 
        with s.at(x,y,1,r):
            P=[]
            for ch,a,kk in zip(t,A,ks):
                if ch!=' ' and kk>.01: bb=f.getbbox(ch,anchor='ls'); P.append((ch,(X+(bb[0]+bb[2])/2)*q,((bb[1]+bb[3])/2-(b[1]+b[3])/2)*q,min(kk,1)))
                X+=a
            for ch,px,py,kk in P: s.text(ch,px,py,q*200,h=h*kk,b=9,m='sub',grow=grow,c=dark,ca=.9*kk,ro=.4)
            for ch,px,py,kk in P: s.text(ch,px,py,q*200,h=(h+7)*kk,b=11,m='add',c=c or GOLD,ca=kk,g=g,ro=.35)
        return T*q
_atl=[None,0]
def render(st,W=1080,H=1920,light=(-.60,-.62,.66),key=(1.42,1.18,.88),amb=(.27,.235,.27),tex=(1,0,0),texamp=1.0,soft=10,ao=(1.0,1.1),pts=(),vig=.55,rev=None,flat_h=60,alb=.55,exp=1.15,shs=.93,rough=2.2):
    SS=st.SS; W=int(W*SS);H=int(H*SS)
    if _atl[1]!=len(ATL): _atl[0]=np.concatenate(ATL);_atl[1]=len(ATL)
    P=np.ascontiguousarray(np.stack(st.P)) if st.P else np.zeros((1,NP),np.float32); Q=np.ascontiguousarray(np.concatenate(st.pts)) if st.pts else np.zeros((1,2),np.float32)
    g=np.zeros(40+8*16,np.float32); l=np.array(light,float);l/=np.linalg.norm(l); z,tx,ty=tex
    g[0:3]=st.base;g[3]=1/(SS*z);g[4]=tx;g[5]=ty;g[6]=texamp*SS;g[7:10]=l;g[10:13]=key;g[13:16]=amb;g[16]=soft;g[17:19]=ao;g[19]=len(pts);g[20]=vig;g[21]=SS
    if rev: ty_,rx,ry,pr,wd,ns=rev; g[22]=ty_; g[23:28]=(rx*SS,ry*SS,pr*SS,wd*SS,ns*SS) if ty_==1 else (rx,ry,pr*SS,wd*SS,ns*SS)
    g[28]=flat_h*SS;g[29]=alb;g[30]=exp;g[31]=shs;g[32]=rough
    for i,p in enumerate(pts): x,y,zz,c,rg=p; g[40+8*i:47+8*i]=x*SS,y*SS,zz*SS,*c,rg*SS
    out=np.empty((H,W,3),np.uint8); L.render(W,H,fp(P),len(st.P),fp(Q),fp(_atl[0]),fp(TXH),fp(TXA),TS,fp(g),out.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)))
    if SS!=1: out=cv2.resize(out,(int(W/SS),int(H/SS)),interpolation=cv2.INTER_AREA)
    return out
# ---- easing
cl=lambda v,a=0.,b=1.:a if v<a else b if v>b else v
lp=lambda a,b,k:a+(b-a)*k
sg=lambda t,a,d:cl((t-a)/d)
eo=lambda k:1-(1-k)**3
io=lambda k:k*k*(3-2*k)
bk=lambda k:1+2.2*(k-1)**3+1.2*(k-1)**2 if k<1 else 1.
GOLD=(1.35,.70,.09)
