import cv2,numpy as np,json,sys,subprocess as sp
J=json.load(open('tl.json'));TG=json.load(open('tg.json'))['tags'];W,H,FPS=1080,1920,30;cv2.setNumThreads(1);NF=round(J['end']*FPS)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);xn=XX-W/2;yn=YY-H/2
def fbm(s):
    r=np.random.RandomState(s);o=0
    for i,q in enumerate((3,6,12,24)):o=o+cv2.resize(r.rand(q*2,q).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.5**i
    o-=o.min();return o/o.max()
MIST=np.hstack([fbm(3),fbm(3)[:,::-1]]*2)
def rain(n,l,s):
    r=np.random.RandomState(s);m=np.zeros((H,W),np.uint8)
    for _ in range(n):
        x,y=r.randint(0,W),r.randint(0,H);k=l*(.6+.8*r.rand());v=int(255*(.3+.6*r.rand()))
        for o in(-H,0,H):cv2.line(m,(x,y+o),(int(x-k*.07),int(y+k)+o),v,1,cv2.LINE_AA)
    return cv2.merge([cv2.GaussianBlur(m,(3,3),0)]*3)
RN=[(rain(520,70,1),1900,.22),(rain(210,140,2),2700,.30)]
vg=np.clip(1.06-.42*((xn/W*1.35)**2+(yn/H*1.15)**2)*2,0,1);sh=np.interp(YY[:,0],[0,1100,1330,1920],[1,1,.70,.50])[:,None];ts=np.interp(YY[:,0],[0,420],[.78,1])[:,None];VG=cv2.merge([(vg*sh*ts*255).astype(np.uint8)]*3)
gr=np.random.RandomState(1);GR=[cv2.merge([gr.normal(0,3.2,(H,W)).clip(-10,10).astype(np.int16)]*3) for _ in range(5)]
def load(n):
    a=cv2.imread(f'txt/{n}.png',-1);al=a[...,3];ys,xs=np.where(al>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return a[y0:y1,x0:x1,:3].astype(np.float32),(al[y0:y1,x0:x1,None]/255).astype(np.float32),y0,x0
TX={}
def put(f,n,o,dy=0):
    if n not in TX:TX[n]=load(n)
    c,a,y,x=TX[n];y=int(y+dy);h,w=a.shape[:2];r=f[y:y+h,x:x+w];r[:]=(r*(1-a*o)+c*a*o).astype(np.uint8)
ST={}
def src(k):
    if k not in ST:
        ST.clear();im=cv2.imread(f'up/{k}.jpg');d=np.load(f'up/{k}.npy');h=1500 if im.shape[1]>2000 else 2133
        d=cv2.resize(d,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC);d=cv2.GaussianBlur(cv2.dilate(d,np.ones((25,25),np.uint8)),(0,0),17);ST[k]=(im,d.astype(np.float32))
    return ST[k]
io=lambda x:x*x*(3-2*x)
def pic(i,t):
    k,a,b,x0,x1,z0,z1,fx=J['shots'][i];im,D=src(k);h,w=D.shape;q=min(1,max(0,(t-a)/(b-a)));e=.25*q+.75*io(q);cx=(x0+(x1-x0)*e)*4 if w>2000 else w/2;z=z0+(z1-z0)*q;s=(h/H)/z;cx=min(max(cx,W*s/2+30),w-W*s/2-30)
    X=xn*s+cx+1.6*np.sin(t*.9+i);Y=yn*s+h/2+1.2*np.sin(t*1.1+i*2)
    X=X.astype(np.float32);Y=Y.astype(np.float32)
    n=cv2.remap(D,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)-.45;sg=1 if i%2 else -1;p=(q-.5)*(34*sg if w<2000 else 40*np.sign(x1-x0+.1))
    X=X-n*p;Y=Y-n*(q-.5)*14*0
    if 'w' in fx:X=X+2*np.sin(t*1.5+YY*.011)*(n+.5)
    X=X.astype(np.float32);Y=Y.astype(np.float32)
    f=cv2.remap(im,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if 'f' in fx:f=cv2.convertScaleAbs(f,alpha=1+.035*np.sin(t*8.1+i)+.025*np.sin(t*13.7))
    if 'm' in fx:
        u=int(t*26+i*97)%W;m=np.clip(MIST[:,u:u+W]-.45,0,1)*np.clip(.62-n-.45*.4,0,1)*.85;f=(f*(1-m[...,None])+m[...,None]*np.array([205,202,195],np.float32)).astype(np.uint8)
    if 'r' in fx:
        for R,v,al in RN:f=cv2.scaleAdd(np.roll(R,int(t*v)%H,0),al,f)
    if 'd' in fx:
        r=np.random.RandomState(i);l=np.zeros((H//2,W//2,3),np.uint8)
        for _ in range(46):
            x,y,c,z_,v=r.rand(5);cv2.circle(l,(int((x*W+t*(10+20*c)+14*np.sin(t+c*9))%W)//2,int((y*H-t*(8+18*v))%H)//2),1+int(z_*1.6),tuple(int(q_*(.3+.7*abs(np.sin(t*.7+c*8)))) for q_ in(90,130,160)),-1,cv2.LINE_AA)
        f=cv2.add(f,cv2.resize(cv2.GaussianBlur(l,(0,0),1),(W,H)))
    return f
def frame(n):
    t=n/FPS;S=J['shots'];i=max(j for j in range(len(S)) if t>=S[j][1]-1e-3);f=pic(i,t);a,b=S[i][1:3]
    f=cv2.multiply(f,VG,scale=1/255);f=cv2.convertScaleAbs(f,alpha=1.12,beta=2)
    if b-t<.0:pass
    k=S[i][0]
    if k=='vS77' and 0<=t-a<.12:f=cv2.addWeighted(f,.6,np.full_like(f,255),.4*(1-(t-a)/.12),0)
    if t<.0:f[:]=0
    f=np.clip(f.astype(np.int16)+GR[n%5],0,255).astype(np.uint8)
    end=k=='S99'
    if not end:put(f,'base',.92)
    for q,(x,y) in TG.items():
        if x<=t<y:put(f,q,min(1,(t-x)/.22+(1 if q=='hook' else 0),(y-t)/.18),0 if q=='hook' else 26*(1-min(1,(t-x)/.3))**3)
    for j,(x,y,s) in enumerate(J['lines']):
        nx=J['lines'][j+1][0] if j+1<len(J['lines']) else 1e9;y=min(y+.25,nx-.02)
        if x-.03<=t<y:put(f,f'c{j}',min(1,(t-x+.06)/.12),14*(1-min(1,(t-x+.03)/.16)));break
    if J['end']-t<.3:f=cv2.convertScaleAbs(f,alpha=max(0,(J['end']-t)/.3))
    return f
if __name__=='__main__':
    if sys.argv[1]=='s':
        c=[cv2.resize(frame(round(float(x)*30)),(270,480),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];m=9;c+=[c[0]*0]*(-len(c)%m);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(c[i:i+m]) for i in range(0,len(c),m)]))
    else:
        a,b=int(sys.argv[2]),min(NF,int(sys.argv[3]));P=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',f'p{a:05}.mp4'],stdin=sp.PIPE)
        for n in range(a,b):P.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGR2RGB).tobytes())
        P.stdin.close();P.wait()
