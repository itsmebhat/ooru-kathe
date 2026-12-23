# python3 main.py sheet out.jpg t1 t2 ... | still out.jpg t | cover out.jpg | video outdir from to      Env: SS (1.5 sharp, 1 fast) COL W N
import sys,os,json,time,random
from multiprocessing import Pool
import scenes as Z
from props import *
CAPS=json.loads(open(D+'/timing.js').read().split('=',1)[1].rstrip(' ;\n')) if os.path.exists(D+'/timing.js') else []
# ---- light and dust laid over the stone
rn=np.random.default_rng(5); yy,xx=np.mgrid[0:256,0:256].astype(np.float32); _g=np.exp(-(((xx-128)/52)**2+((yy-128)/52)**2))
_n=[cv2.resize(rn.random((8+4*i,8+4*i)).astype(np.float32),(256,256),interpolation=cv2.INTER_CUBIC) for i in range(4)]; PUFF=[np.clip(_g*(n*1.5-.05),0,1) for n in _n]; GLOW=np.clip(_g-.02,0,1)
def blend(im,sp,x,y,sz,col,a,mode='add'):
    if sz<2 or a<=0: return
    s=cv2.resize(sp,(int(sz),int(sz))); X,Y=int(x-sz/2),int(y-sz/2); x0,y0=max(X,0),max(Y,0);x1,y1=min(X+s.shape[1],1080),min(Y+s.shape[0],1920)
    if x1<=x0 or y1<=y0: return
    m=(s[y0-Y:y1-Y,x0-X:x1-X]*a)[...,None]; R=im[y0:y1,x0:x1].astype(np.float32); c=np.array(col,np.float32); R=R+(c-R)*m if mode=='mix' else R+(255-R)*(c/255)*m; im[y0:y1,x0:x1]=np.clip(R,0,255).astype(np.uint8)
_BEAM=None
def beamtex():
    global _BEAM
    if _BEAM is None:
        n=cv2.GaussianBlur(np.random.default_rng(2).random((1,900)).astype(np.float32),(0,0),16)[0]; n=(n-n.min())/(n.max()-n.min()); y,x=np.mgrid[0:480,0:540].astype(np.float32); _BEAM=n[np.clip((x*.86-y*.62+400),0,899).astype(int)]*np.clip(1-y/430,0,1)*np.clip(1-(x/620),0,1); 
    return _BEAM
def post(im,items):
    for p in items:
        k=p[0]
        if k=='chips':
            _,x,y,u,n,d,sd,c=p; r=random.Random(sd); c=c or (214,150,84)
            for i in range(n):
                a=r.uniform(-2.6,-.5) if d<0 else r.uniform(-1.4,.3) if d>0 else r.uniform(-3.1,0); v=r.uniform(260,900); X=x+math.cos(a)*v*u; Y=y+math.sin(a)*v*u+1500*u*u; z=r.uniform(7,24)*(1 if i%4 else 1.5); w=r.uniform(-9,9)*u+r.random()*6
                q=[(X+math.cos(w+j*2*math.pi/5)*z*f,Y+math.sin(w+j*2*math.pi/5)*z*f) for j,f in enumerate([r.uniform(.6,1.1) for _ in range(5)])]
                if Y>1980: continue
                P=lambda o:np.array([[int((a+o)*16),int((b+o)*16)] for a,b in q],np.int32); cv2.fillPoly(im,[P(5)],(58,28,14),cv2.LINE_AA,4); cv2.fillPoly(im,[P(0)],tuple(int(v*.62) for v in c),cv2.LINE_AA,4); h=[q[0],q[1],q[2],((q[0][0]+q[2][0])/2+z*.2,(q[0][1]+q[2][1])/2+z*.2)]; cv2.fillPoly(im,[np.array([[int(a*16),int(b*16)] for a,b in h],np.int32)],tuple(min(255,int(v*1.12)) for v in c),cv2.LINE_AA,4)
        elif k=='dust':
            _,x,y,u,s,sd=p
            for i in range(3): blend(im,PUFF[(i+sd)%4],x+(i-1)*70*u+30*u,y+60*u-i*18*u,(130+340*u)*s,(236,196,142),.42*math.exp(-u*3.4)*min(u*30,1),'mix')
        elif k=='motes':
            _,t,a=p; r=random.Random(3)
            for i in range(46): X=(r.random()*1080+t*r.uniform(-16,28)+S(t*.7+i)*20)%1080;Y=(r.random()*1920+t*r.uniform(-20,14))%1920;z=r.uniform(4,15); blend(im,GLOW,X,Y,z*2.2,(255,226,170),a*(.35+.35*S(t*1.7+i*2)))
        elif k=='beam':
            _,a,t=p; b=cv2.resize(beamtex(),(1080,960)); m=(b*a*(.42+.03*S(t*1.3)))[...,None]; R=im[:960].astype(np.float32); im[:960]=(R+(np.array((255,214,150),np.float32)-R)*m).astype(np.uint8)
        elif k=='flame':
            _,x,y,s,t=p; s=max(s,.01); blend(im,GLOW,x,y-36*s,330*s,(255,150,40),.75)
            for w,h,c in((23,84,(255,132,24)),(15,60,(255,196,70)),(8,34,(255,246,205))):
                q=[]; 
                for i in range(25): a=i/24*2*math.pi; v=(1-math.cos(a))/2; q.append((x+math.sin(a)*w*s*(1-v)**.75*(1.25)+S(t*11+v*3)*7*s*v+S(t*17)*2*s*v,y+6*s-h*s*v*(1+.10*S(t*14+1))))
                cv2.fillPoly(im,[np.array([[int(a*16),int(b*16)] for a,b in q],np.int32)],c,cv2.LINE_AA,4)
        elif k=='glow': _,x,y,r,a=p; blend(im,GLOW,x,y,r*3.2,(255,150,50),a)
        elif k=='glory':
            _,x,y,g,t=p
            if g<=0: continue
            for i in range(16):
                a=i/16*2*math.pi+t*.08; q=[(x,y),(x+math.cos(a-.07)*1000,y+math.sin(a-.07)*1000),(x+math.cos(a+.07)*1000,y+math.sin(a+.07)*1000)]; m=np.zeros((480,270),np.uint8); cv2.fillPoly(m,[np.array(q,np.float32).__truediv__(4).astype(np.int32)],255,cv2.LINE_AA)
                if i==0: M=np.zeros((480,270),np.float32)
                M+=m/255.
            Y,X=np.mgrid[0:480,0:270].astype(np.float32); d=np.hypot(X*4-x,Y*4-y); M=cv2.GaussianBlur(M,(0,0),3)*np.exp(-d/330)*.55*g; M=cv2.resize(M,(1080,1920))[...,None]; im[:]=(im+(255-im.astype(np.float32))*np.array((1,.80,.42),np.float32)*M).astype(np.uint8)
            blend(im,GLOW,x,y-20,1500,(255,196,96),.80*g); blend(im,GLOW,x,y-50,980,(255,240,200),1.0*g); blend(im,GLOW,x,y-60,700,(255,250,228),1.0*g)
        elif k=='embers':
            _,x,y,t=p; r=random.Random(8)
            for i in range(14): q=(t*r.uniform(.5,1.0)+r.random())%1; blend(im,GLOW,x+r.uniform(-50,50)+S(q*7+i)*24,y-q*330,12*(1-q)+4,(255,170,60),1.0*(1-q))
        elif k=='rain':
            _,t,y0,y1=p; r=random.Random(4); o=im.copy(); 
            for i in range(130): X=r.random()*1160;v=r.uniform(1500,2200);l=r.uniform(40,90);Y=y0+(r.random()*900+t*v)%(1050-y0+l+60)-l; a,b=(int(X-Y*.08+60),int(max(Y,y0))),(int(X-(Y+l)*.08+60),int(min(Y+l,1040))); (cv2.line(o,a,b,(214,226,234),2,cv2.LINE_AA) if 112<a[0]<968 and b[1]>a[1] else None)
            cv2.addWeighted(o,.55,im,.45,0,im)
        elif k=='birds':
            _,t,u=p
            for i in range(6): x,y=200+i*46+u*70+(i%2)*20,640+abs(i-2.5)*26-u*22; f=S(t*11+i)*13; cv2.polylines(im,[np.array([[x-24,y-f],[x-8,y+3],[x,y+6],[x+8,y+3],[x+24,y-f]],np.int32)],False,(60,20,14),4,cv2.LINE_AA)
def draw(i,t,pr=None):
    s,k=Z.SC[i][2](t,t-Z.SC[i][0]); im=np.ascontiguousarray(render(s,**k)); post(im,s.post); return im
# ---- scene changes made of stone
_SH={}
def shards(seed):
    if seed not in _SH:
        r=np.random.default_rng(seed); gx,gy=4,6; P=[[(min(max((x+(r.uniform(-.32,.32) if 0<x<gx else 0))*1080/gx,0),1080),min(max((y+(r.uniform(-.32,.32) if 0<y<gy else 0))*1920/gy,0),1920)) for x in range(gx+1)] for y in range(gy+1)]
        _SH[seed]=[[P[y][x],P[y][x+1],P[y+1][x+1],P[y+1][x]] if (x+y)%2 else q for y in range(gy) for x in range(gx) for q in ([[P[y][x],P[y][x+1],P[y+1][x+1],P[y+1][x]]] if (x+y)%2 else [[P[y][x],P[y][x+1],P[y+1][x]],[P[y][x+1],P[y+1][x+1],P[y+1][x]]])]
    return _SH[seed]
DUR={'cut':0,'crack':.62,'turn':.5,'slab':.42,'cutaway':.5}
def frame(t,cap_=True):
    i=len(Z.SC)-1
    while i and Z.SC[i][0]>t+1e-6: i-=1
    t0,tr,_=Z.SC[i]; d=DUR[tr]; k=(t-t0)/d if d else 1
    if not i or k>=1: im=draw(i,t)
    elif tr=='crack':
        a=draw(i-1,t0-.01); q=shards(i)
        if k<.30:
            im=a; r=random.Random(i); j=int(S(t*90)*5); im=np.roll(im,j,0)
            for p in q:
                n=len(p)
                for e in range(n):
                    if math.hypot(p[e][0]-540,p[e][1]-900)<k/.30*1300: A=tuple(int(v) for v in p[e]);Bq=tuple(int(v) for v in p[(e+1)%n]); cv2.line(im,A,Bq,(26,11,6),9,cv2.LINE_AA); cv2.line(im,(A[0]+5,A[1]+5),(Bq[0]+5,Bq[1]+5),(250,214,160),2,cv2.LINE_AA)
        else:
            im=draw(i,t); v0=(k-.30)/.70
            for n,p in enumerate(sorted(q,key=lambda p:-sum(c[1] for c in p)/len(p))):
                r=random.Random(n*7+i); cx,cy=[sum(c[m] for c in p)/len(p) for m in(0,1)]; v=max(0,v0-r.uniform(0,.22))/.78; dx,dy=(cx-540)*.5*v,-120*v+2700*v*v; g=r.uniform(-60,60)*v; sc=1-.15*v; M=cv2.getRotationMatrix2D((cx,cy),g,sc); M[:,2]+=(dx,dy); Q=(np.c_[np.array(p),np.ones(len(p))]@M.T).astype(np.float32)
                x0,y0=np.floor(Q.min(0)).astype(int);x1,y1=np.ceil(Q.max(0)).astype(int); x0,y0=max(x0-2,0),max(y0-2,0);x1,y1=min(x1+20,1080),min(y1+20,1920)
                if x1-x0<3 or y1-y0<3: continue
                M2=M.copy();M2[:,2]-=(x0,y0); w=cv2.warpAffine(a,M2,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((y1-y0,x1-x0),np.uint8); sh=m.copy(); cv2.fillPoly(m,[((Q-(x0,y0))*16).astype(np.int32)],255,cv2.LINE_AA,4); cv2.fillPoly(sh,[((Q-(x0,y0)+14)*16).astype(np.int32)],255,cv2.LINE_AA,4)
                R=im[y0:y1,x0:x1].astype(np.float32); R*=1-(sh/255.*.6)[...,None]; cv2.polylines(w,[((Q-(x0,y0)-1)*16).astype(np.int32)],True,(74,34,16),12,cv2.LINE_AA,4); cv2.polylines(w,[((Q-(x0,y0)+4)*16).astype(np.int32)],True,(242,196,134),3,cv2.LINE_AA,4); mm=(m/255.)[...,None]; im[y0:y1,x0:x1]=(R*(1-mm)+w*(1.0-.25*v)*mm).astype(np.uint8)
            for q_ in range(3): blend(im,PUFF[q_],250+q_*290,1500,900,(226,184,130),.5*S(min(v0,1)*math.pi),'mix')
    elif tr=='turn':  # one slab revolves
        e=io(k); c=math.cos(e*math.pi); a=draw(i-1,t0-.01) if c>0 else draw(i,t); w=abs(c); im=np.full((1920,1080,3),(20,9,6),np.uint8); W=1080*w; p=60*(1-w); si=1 if c>0 else -1
        if W>4:
            L_,R_=540-W/2,540+W/2; dst=np.float32([[L_,p*(1 if si>0 else -.2)],[R_,-p*.2 if si>0 else p],[R_,1920+p*.2 if si>0 else 1920-p],[L_,1920-p if si>0 else 1920+p*.2]]); M=cv2.getPerspectiveTransform(np.float32([[0,0],[1080,0],[1080,1920],[0,1920]]),dst); im=cv2.warpPerspective(a,M,(1080,1920),borderValue=(20,9,6)); im=(im*(.45+.55*w)).astype(np.uint8)
        th=int(90*math.sqrt(max(0,1-w*w)))
        if th>2: X=int(540+W/2) if si>0 else int(540-W/2); ed=cv2.resize((TXA[:480,:90]*200).astype(np.uint8),(th,1920)); x0=X if si>0 else X-th; x0=max(0,min(1080-th,x0)); im[:,x0:x0+th]=(ed[...,None]/255.*np.array((190,120,62))*.9).astype(np.uint8)
    elif tr=='slab':  # a new slab slides in and stops hard
        e=1-(1-k)**3 if k<1 else 1; b=draw(i,t); a=draw(i-1,t0-.01); o=int((1-e)*1920); im=np.empty_like(a); im[:]=(a*.9).astype(np.uint8); 
        if o<1920: im[o:]=b[:1920-o]
        if o>6: im[max(0,o-16):o]=(236,190,128); im[max(0,o-46):max(0,o-16)]=(im[max(0,o-46):max(0,o-16)]*.35).astype(np.uint8)
        for q_ in range(4): blend(im,PUFF[q_],120+q_*290,o,420,(236,196,142),.55*(1-k),'mix')
    else:  # cutaway: a hole with a broken edge opens
        a=draw(i-1,t0-.01); b=draw(i,t); e=k**1.4; r=random.Random(i); cx,cy=540,820; n=46; f=[1+r.uniform(-.13,.13) for _ in range(n)]; R0=e*1330
        P=lambda R:np.array([[int((cx+math.cos(j/n*6.2832)*R*f[j])*16),int((cy+math.sin(j/n*6.2832)*R*f[j]*1.1)*16)] for j in range(n)],np.int32)
        m=np.zeros((1920,1080),np.uint8); cv2.fillPoly(m,[P(R0)],255,cv2.LINE_AA,4); im=a; cv2.fillPoly(im,[P(R0+34)],(242,196,134),cv2.LINE_AA,4); cv2.fillPoly(im,[P(R0+22)],(92,44,22),cv2.LINE_AA,4); m=m[...,None]/255.; im=(im*(1-m)+b*m).astype(np.uint8)
        im=np.ascontiguousarray(im)
        for j in range(0,n,4): 
            x,y=cx+math.cos(j/n*6.2832)*R0,cy+math.sin(j/n*6.2832)*R0*1.1
            if -80<x<1160 and -80<y<2000: post(im,[('chips',x,y,.02+k*.12,4,0,j+i,None)])
            if j%8==0: blend(im,PUFF[j%4],x,y,340,(236,196,142),.5*(1-k*.5),'mix')
    im=np.ascontiguousarray(im); label(im)
    if cap_: cap(im,t)
    return im
# ---- captions and label (same look and timing rule as the Agoli reel)
_F={};_W={}
def font(z): z=int(z); _F[z]=_F.get(z) or ImageFont.truetype(D+'/fonts/baloo-800.ttf',z); return _F[z]
def word(s,z,p):
    k=(s,z,p)
    if k not in _W:
        f=font(z); w=f.getlength(s); q=int(z*.5); im=Image.new('RGBA',(int(w)+2*q,int(z*1.7)),(23,14,10,0)); d=ImageDraw.Draw(im); d.text((q,z*1.15),s,font=f,anchor='ls',fill=(255,196,46) if p else (250,238,210),stroke_width=int(z*.13),stroke_fill=(23,14,10)); _W[k]=(np.array(im),w)
    return _W[k]
def paste(im,sp,x,y,k=1):
    if k!=1: sp=cv2.resize(sp,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
    X,Y=int(x-sp.shape[1]/2),int(y-sp.shape[0]/2); x0,y0=max(X,0),max(Y,0); q=sp[y0-Y:1920-Y,x0-X:1080-X]; a=q[...,3:]/255.; R=im[y0:y0+q.shape[0],x0:x0+q.shape[1]]; R[:]=(R*(1-a)+q[...,:3]*a).astype(np.uint8)
def cap(im,t):
    c=next((c for c in CAPS if c[0]<=t<c[1]),None)
    if not c: return
    z=100; T=sum(font(z).getlength(q[0]) for q in c[2])+(len(c[2])-1)*z*.27
    if T>850: z=int(z*850/T); T=sum(font(z).getlength(q[0]) for q in c[2])+(len(c[2])-1)*z*.27
    X=540-T/2
    for s,p,a in c[2]:
        sp,w=word(s,z,p)
        if t>=a-.05: paste(im,sp,X+w/2,1425-z*.3,.72+.28*bk(sg(t,a-.05,.18)))
        X+=w+z*.27
_LB=None
def label(im):
    global _LB
    if _LB is None: q=Image.new('RGBA',(174,48),(0,0,0,0)); d=ImageDraw.Draw(q); d.rounded_rectangle((0,0,172,46),8,fill=(23,14,10,205)); d.text((17,33),'Illustration',font=font(29),anchor='ls',fill=(250,238,210,255)); _LB=np.array(q)
    paste(im,_LB,177,246)
def one(a):
    f,t=a
    if os.path.exists(f): return
    im=frame(t); cv2.imwrite(f+'.tmp.jpg',im[:,:,::-1],[1,94]); os.replace(f+'.tmp.jpg',f)
def small(a): t,w=a; return cv2.resize(frame(t),(w,w*16//9),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    cv2.setNumThreads(1); Z.SSF[0]=float(os.environ.get('SS','1.5')); N=int(os.environ.get('N',4)); mode,out,*a=sys.argv[1:]; T=time.time()
    if mode=='still': cv2.imwrite(out,frame(float(a[0]))[:,:,::-1],[1,94])
    elif mode=='cover': s,k=Z.cover(); im=np.ascontiguousarray(render(s,**k)); post(im,s.post); label(im); cv2.imwrite(out,im[:,:,::-1],[1,94])
    elif mode=='sheet':
        w=int(os.environ.get('W',360)); c=int(os.environ.get('COL',5))
        with Pool(N) as p: I=p.map(small,[(float(t),w) for t in a],1)
        while len(I)%c: I.append(np.zeros_like(I[0]))
        cv2.imwrite(out,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)])[:,:,::-1],[1,88])
    elif mode=='video':
        os.makedirs(out,exist_ok=True); f0,f1=round(float(a[0])*30),round(float(a[1])*30)
        with Pool(N) as p: list(p.imap_unordered(one,[(f'{out}/{i:05d}.jpg',i/30) for i in range(f0,f1)],4))
    print(f'{time.time()-T:.0f}s')
