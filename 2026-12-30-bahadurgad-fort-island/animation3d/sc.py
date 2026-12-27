import numpy as np,cv2,ctypes as C,json,sys,math,os
from PIL import Image,ImageDraw,ImageFont
F='/home/claude/work/fort/';lib=C.CDLL('./r.so');fp=np.ctypeslib.ndpointer(np.float32,flags='C')
lib.setmaps.argtypes=[fp]*5;lib.setocean.argtypes=[fp,fp,C.c_float];lib.settext.argtypes=[C.c_int,fp,C.c_int,C.c_int];lib.seah.argtypes=[C.c_float]*3;lib.seah.restype=C.c_float
class PP(C.Structure):_fields_=[('W',C.c_int),('H',C.c_int),('cam',C.c_float*3),('R',C.c_float*9),('foc',C.c_float),('time',C.c_float),('moon',C.c_float*3),('mcol',C.c_float*3),('flash',C.c_float),('fx',C.c_float),('fz',C.c_float),('storm',C.c_float),('amp',C.c_float),('fog',C.c_float),('expo',C.c_float),('nl',C.c_int),('L',C.c_float*280),('nt',C.c_int),('T',C.c_float*32),('day',C.c_float)]
lib.render.argtypes=[C.POINTER(PP),fp,fp];lib.tris.argtypes=[C.POINTER(PP),fp,C.c_int,fp,fp];lib.parts.argtypes=[C.POINTER(PP),fp,C.c_int,fp,fp]
rng=np.random.default_rng(11);GW,GH=900,1150
def spec(n,p,lo=1):
    k=np.fft.fftfreq(n)*n;r=np.hypot(k[:,None],k[None]);r[0,0]=1;a=np.fft.fft2(rng.standard_normal((n,n)))*r**(-p)*(r>=lo);a=np.fft.ifft2(a).real;return (a/a.std()).astype(np.float32)
NZ=np.clip(spec(1024,1.55)*.5,-1.6,1.6)
# canopy blobs
CN=np.zeros((1024,1024),np.float32);yy,xx=np.mgrid[0:1024,0:1024].astype(np.float32)
for i in range(1500):
    x,y=rng.uniform(0,1024,2);r=rng.uniform(15,34);h=rng.uniform(.45,1);R=int(r)+1;xs=(np.arange(int(x)-R,int(x)+R+1));ys=(np.arange(int(y)-R,int(y)+R+1));d=((xs[None]-x)**2+(ys[:,None]-y)**2)/r**2;b=h*np.sqrt(np.clip(1-d,0,1));ix=np.ix_(ys%1024,xs%1024);CN[ix]=np.maximum(CN[ix],b)
CN=np.ascontiguousarray(CN+np.clip(NZ,-1,1)*.05,dtype=np.float32)
land=np.load(F+'land2.npy');n,lab=cv2.connectedComponents(land);main=lab==lab[300,700]
din=cv2.distanceTransform(land,cv2.DIST_L2,5);dout=cv2.distanceTransform(1-land,cv2.DIST_L2,5)
sd=np.where(land>0,din,-dout);sd=cv2.GaussianBlur(sd.astype(np.float32),(0,0),1.6);lowf=cv2.resize(NZ[:256,:256],(GW,GH),interpolation=cv2.INTER_CUBIC)
TB=np.where(sd>0,13.5*(1-np.exp(-np.maximum(sd,0)/17))*(1+.28*lowf)+.35*np.minimum(sd,3),np.maximum(sd*.42,-4)).astype(np.float32)
TB[main]=np.minimum(sd[main]*.22,1.6);TB=cv2.GaussianBlur(TB,(0,0),1.1)
VG=np.clip((sd-4.5)/5,0,1).astype(np.float32);VG[main]=np.clip((sd[main]-9)/5,0,1)*.9-np.clip(1-sd[main]/9,0,1);VG=cv2.GaussianBlur(VG,(0,0),1)
# shelter from the wave simulation
if not os.path.exists('sh.npy'):
    h=np.memmap(F+'h.raw',np.uint8,'r').reshape(-1,GH,GW)[::6].astype(np.float32)-128;e=np.sqrt((h**2).mean(0));e=cv2.GaussianBlur(e,(0,0),9);e/=np.median(e[300:900,60:200]);np.save('sh.npy',e.astype(np.float32))
SH=np.load('sh.npy');SH=np.clip((SH-.30)/.62,.10,1.05).astype(np.float32)
_w=np.clip((262-np.arange(GW))/45,0,1)[None]*np.clip((760-np.arange(GH))/60,0,1)[:,None];SH=SH*(1-_w)+np.maximum(SH,1.0)*_w;SH=cv2.GaussianBlur(SH.astype(np.float32),(0,0),5)
A_=lambda a:np.ascontiguousarray(a,dtype=np.float32)
TB,VG,SH,NZ=map(A_,(TB,VG,SH,NZ));lib.setmaps(TB,SH,VG,NZ,CN)
# ocean spectrum
N=512;OL=200.;k=np.fft.fftfreq(N)*N*2*np.pi/OL;kx,kz=np.meshgrid(k,k);K=np.hypot(kx,kz);K[0,0]=1;wd=np.array([.93,.37]);cs=(kx*wd[0]+kz*wd[1])/K;kp=2*np.pi/46
Ph=np.exp(-1.25*(kp/K)**2)/K**3.7*np.where(cs>0,cs**6,.02*cs**2)*np.exp(-(K*.16)**2);Ph[0,0]=0
h0=(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))*np.sqrt(Ph/2);h0c=np.conj(np.roll(np.flip(h0),(1,1),(0,1)));om=np.sqrt(9.8*K)*.62;nrm=None;FO=None
gx,gy=np.meshgrid(np.arange(N,dtype=np.float32),np.arange(N,dtype=np.float32))
def ocean(t,chop=.95):
    global nrm,FO
    H=h0*np.exp(1j*om*t)+h0c*np.exp(-1j*om*t);h=np.fft.ifft2(H).real
    if nrm is None:nrm=h.std()
    h=(h/nrm*1.0).astype(np.float32);Dx=(np.fft.ifft2(-1j*kx/K*H).real/nrm).astype(np.float32)*-chop;Dz=(np.fft.ifft2(-1j*kz/K*H).real/nrm).astype(np.float32)*-chop
    s=N/OL;J=(1+np.gradient(Dx,axis=1)*s)*(1+np.gradient(Dz,axis=0)*s)-(np.gradient(Dx,axis=0)*s)*(np.gradient(Dz,axis=1)*s)
    u,v=gx,gy
    rm=lambda a,x,y:cv2.remap(a,x%N,y%N,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    for _ in range(4):
        a,b=rm(Dx,u,v),rm(Dz,u,v);u=gx-a*s;v=gy-b*s
    h=rm(h,u,v);f=np.clip((.52-rm(J.astype(np.float32),u,v))*2.2,0,1.2);FO=f if FO is None else np.maximum(FO*.93,f);h=A_(h);fo=A_(cv2.GaussianBlur(FO,(0,0),.8));ocean.k=(h,fo);lib.setocean(h,fo,OL)
def textmap(i,s,sz=300,sub=None):
    kn=any(ord(c)>0xc00 and ord(c)<0xd00 for c in s);f=ImageFont.truetype('/root/.fonts/NotoSansKannada-Bold.ttf' if kn else F+'BC.ttf',sz);rs=s[0]=='₹';s0=s;s=s[1:] if rs else s;b=f.getbbox(s);f2=ImageFont.truetype('/root/.fonts/NotoSansKannada-Bold.ttf',sz);o=int(f2.getlength('₹'))+8 if rs else 0;w,h=int(b[2]-b[0]+20+o),int(b[3]-b[1]+20);im=Image.new('L',(w,h));dr=ImageDraw.Draw(im);dr.text((10-b[0]+o,10-b[1]),s,font=f,fill=255)
    if rs:dr.text((10,10-b[1]),'₹',font=f2,fill=255)
    s=s0;a=A_(np.array(im)/255.);textmap.k=getattr(textmap,'k',{});textmap.k[(i,s)]=a;lib.settext(i,a,w,h);return w/h
_x=np.array([(-2.2,.72,.95),(-1.2,.86,.85),(0,.88,.86),(1.1,.70,1.05),(1.9,.34,1.35),(2.5,.02,1.65)])
from scipy.interpolate import PchipInterpolator as _P
ST=[(float(x),float(_P(_x[:,0],_x[:,1])(x)),float(_P(_x[:,0],_x[:,2])(x))) for x in np.linspace(-2.2,2.5,15)]
def boat(c,yaw,pit,rol,sc,col,lamp=1):
    # hull loft; local x forward, y up, z right
    st=ST;T=[]
    def tri(a,b,d,cl,em=0,mo=0):T.append((a,b,d,cl,em,mo))
    def q(a,b,d,e,cl,em=0):tri(a,b,d,cl,em);tri(a,d,e,cl,em)
    W_=(.62,.60,.55);wood=(.36,.24,.13)
    for (x0,w0,h0),(x1,w1,h1) in zip(st,st[1:]):
        for s in(-1,1):
            q((x0,-.35,s*w0*.45),(x1,-.30,s*w1*.40),(x1,h1*.62,s*w1*.95),(x0,h0*.62,s*w0*.95),col,-1);q((x0,h0*.62,s*w0*.95),(x1,h1*.62,s*w1*.95),(x1,h1,s*w1),(x0,h0,s*w0),W_,-1)
        q((x0,h0*.7,-w0*.93),(x1,h1*.7,-w1*.93),(x1,h1*.7,w1*.93),(x0,h0*.7,w0*.93),wood)
    x0,w0,h0=st[0];q((x0,-.35,-w0*.45),(x0,-.35,w0*.45),(x0,h0,w0),(x0,h0,-w0),col)
    def box(a,b,cl,em=0):
        (x0,y0,z0),(x1,y1,z1)=a,b;q((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),cl,em);q((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),cl,em);q((x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0),cl,em);q((x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0),cl,em);q((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1),cl,em)
    box((-1.7,.6,-.5),(-.5,1.75,.5),W_,-2);box((-1.82,1.75,-.62),(-.38,1.86,.62),col);box((-.52,1.15,-.38),(-.49,1.6,.38),(1,.72,.35),1.5*lamp);box((-1.45,1.15,-.515),(-.8,1.6,.515),(1,.72,.35),1.2*lamp);box((.55,.6,-.05),(.65,3.1,.05),(.4,.4,.4),-2);box((-.4,2.55,-.03),(.6,2.62,.03),(.4,.4,.4));box((.5,3.05,-.1),(.7,3.25,.1),(1,.85,.55),9*lamp)
    # stripe, rail, flags, nets, tyres, name board
    for (x0,w0,h0),(x1,w1,h1) in zip(st,st[1:]):
        for s in(-1,1):
            q((x0,h0*.50,s*w0*.965),(x1,h1*.50,s*w1*.965),(x1,h1*.58,s*w1*.985),(x0,h0*.58,s*w0*.985),(.85,.62,.10),-1);q((x0,h0+.22,s*w0*.97),(x1,h1+.22,s*w1*.97),(x1,h1+.26,s*w1*.97),(x0,h0+.26,s*w0*.97),(.5,.5,.5))
            q((x0,h0,s*w0*.97),(x0+.03,h0,s*w0*.97),(x0+.03,h0+.24,s*w0*.97),(x0,h0+.24,s*w0*.97),(.5,.5,.5))
    for i,(x,z,h) in enumerate(((-2.0,-.3,.95),(-1.95,.25,.9),(.95,.1,.95),(.9,-.2,.9),(.1,.35,.95))):box((x,.6,z-.22),(x+.42,h+.12,z+.22),((.04,.22,.12),(.05,.12,.30),(.30,.16,.05))[i%3])
    fl_=lambda x,y,z,cl:(tri((x,y,z),(x-.62,y-.12,z+.06),(x,y-.30,z),cl))
    fl_(.55,3.0,0,(.95,.35,.05));fl_(-.45,2.5,.45,(.75,.05,.05));fl_(-1.75,2.5,-.45,(.9,.7,.08));box((-.47,1.8,.43),(-.44,2.52,.46),(.4,.4,.4));box((-1.77,1.8,-.47),(-1.74,2.52,-.44),(.4,.4,.4))
    q((.6,3.0,0),(.62,3.0,.02),(2.42,1.66,.02),(2.4,1.66,0),(.35,.35,.35),-2);q((.6,3.0,0),(.62,3.0,.02),(-1.9,1.9,.02),(-1.92,1.9,0),(.35,.35,.35),-2)
    a=[];cy,sy,cp,sp,cr_,sr=math.cos(yaw),math.sin(yaw),math.cos(pit),math.sin(pit),math.cos(rol),math.sin(rol)
    M=np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]])@np.array([[cp,-sp,0],[sp,cp,0],[0,0,1]])@np.array([[1,0,0],[0,cr_,-sr],[0,sr,cr_]])
    for t in T:
        p=(np.array(t[:3],float)*sc)@M.T+c;a.append(np.r_[p.ravel(),t[3],t[4],t[5]])
    lp=(np.array([.6,3.15,0])*sc)@M.T+c;return np.array(a,np.float32),lp
def look(o,t,roll=0):
    o,t=np.array(o,float),np.array(t,float);f=t-o;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);c,s=math.cos(roll),math.sin(roll);return np.r_[r*c+u*s,u*c-r*s,f]
