from sc import *
W,H=810,1440;D=17.4;NF=int(D*30)
RING=json.loads(open(F+'ring.js').read().split('=',1)[1])
io=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)));sm=lambda t,a,b:io((t-a)/(b-a));mixv=lambda a,b,k:[p+(q-p)*k for p,q in zip(a,b)]
G0,GT=np.array([560,6.,590]),np.array([372,13.,505]);gd=(GT-G0)*[1,0,1];gd/=np.linalg.norm(gd);gr=np.cross(gd,[0,1,0])
COL=[(.05,.20,.42),(.45,.07,.05),(.05,.28,.18),(.50,.28,.05),(.22,.12,.38)]
BO=[(24,4.2,2.9,1.25),(35,-7.5,2.35,1.25),(46,8.5,2.6,1.2),(52,-1.5,3.1,1.2),(64,-15,2.2,1.2),(72,13,2.75,1.2),(80,-6,2.5,1.2),(92,21,2.9,1.2),(98,3,2.3,1.2),(112,-22,2.6,1.2),(118,12,2.8,1.2),(130,-9,2.4,1.2)]
BP=[(*(G0+gd*d+gr*o)[[0,2]],y,s,COL[i%5]) for i,(d,o,y,s) in enumerate(BO)]
sdv=cv2.GaussianBlur(np.where(land>0,din,-dout).astype(np.float32),(0,0),1.6);yy,xx=np.where((np.abs(sdv)<1)&(SH>.55)&~main&(np.arange(GW)[None]<470));ix=np.random.default_rng(2).permutation(len(yy))[:230];SP=np.c_[xx[ix],yy[ix]].astype(float);sr=np.random.default_rng(5);SPp=sr.uniform(0,3,(len(SP),2));SR=sr.uniform(-1,1,(len(SP),44,4))
def spray(t,g):
    out=[]
    for i,(x,z) in enumerate(SP):
        per=2.1+SPp[i,1]*.5;a=(t+SPp[i,0])%per
        if a>1.7:continue
        for r in SR[i]:
            vy=8.5+5.5*r[0];y=.8+vy*a*1.5-5.4*a*a*1.4
            if y<0:continue
            out.append((x+r[1]*(.6+4.4*a)+a*3.2,y,z+r[2]*(.6+4.4*a)+a*1.2,(.16+.62*a)*(1+.5*r[3]),g*.34*(1-a/1.7)**1.3*(.6+.4*r[3]),1.))
    return A_(np.array(out,np.float32).reshape(-1,6))
FL=[(8.72,.95),(8.86,.6),(10.25,.7),(11.55,.95),(11.7,.5),(12.75,.55),(15.55,.75),(15.68,.45),(16.75,.5)]
flash=lambda t:min(1,sum(g*math.exp(-(t-a)*7.5) for a,g in FL if t>=a))
def txt(i,s,c,h,face,col,al=1,dp=None):
    asp=textmap(i,s);n=np.array(face)-c;n[1]=0;n/=np.linalg.norm(n);r=np.cross([0,1,0],n);return [*c,*r,0,1,0,h*asp,h,dp or h*.2,*col,al]
YEL=(1.25,.80,.10);RED=(1.35,.10,.06)
A0,A1=(472,5.2,475),(455,5.0,469);ad=np.array([306-472,0,506-475.]);ad/=np.linalg.norm(ad)
def frame(n):
    t=n/30;ocean(20+t*1.0);p=PP();p.W,p.H=W,H;p.time=t+3;fl=(-1,-.2);fogk=.0016;moon=(-.90,.19,-.13);mc=(.62,.74,.86);storm=0;amp=.55;tx=[];boats=[];ex=.85;TR=[];L=[];spr=0;rain=0;fence=0;fov=62;roll=0
    if t<4.6:
        k=t/4.6;cam=mixv(A0,A1,k);tg=(306,11+1.5*k,506);roll=.012*math.sin(t*1.1);c=np.array(A0)*[1,0,1]+ad*66
        if t<2.45:
            up=io(t/.35+.35);tx=[txt(0,'8 PEOPLE',c+[0,4.7-7*(1-up),0],7.5,A0,YEL)]
        else:
            up=io((t-2.95)/.35);tx=[txt(0,'POLICE CASE',c+np.cross(ad,[0,1,0])*3.4+[0,3.4-11*(1-up),0],5.7,A0,RED)]
        q=(np.array(A0)*[1,0,1]+ad*(24+5*t)+np.cross(ad,[0,1,0])*(-5.2+1.9*t));boats=[(q[0],q[2],math.atan2(ad[2],ad[0]),1.15,COL[0])]
    elif t<7.0:
        k=(t-4.6)/2.4;an=.62+.42*k;R=205-42*k;cam=(306+R*math.cos(an),104-26*k,506+R*math.sin(an));tg=(306,4,506);fov=55;amp=.8;ex=1.05;storm=.15;fence=io((t-4.75)/.9);up=io((t-5.65)/.3);tx=[txt(0,'30 YEARS',np.array([306,8+30*up,506.]),19.5,cam,YEL,1,4)] if t>5.6 else []
    elif t<8.6:
        k=(t-7)/1.6;cam=mixv((455,10,585),(438,9,577),k);tg=(318,17,508);fov=60;fence=1;ex=.72;storm=.3;d=np.array([318-455,0,508-585.]);d/=np.linalg.norm(d);c=np.array([455,0,585.])+d*70;up=io((t-7.02)/.25);tx=[txt(0,'WHOM?',c+[0,5.8-10*(1-up),0],11.2,(455,0,585),YEL),txt(1,'FOR',c+[0,18.6-10*(1-up),0],11.2,(455,0,585),YEL)]
    elif t<13.2:
        u=(t-8.6)/4.6;k=io((u-.30)/.62)
        P0,P1,P2,P3=map(np.array,((168,6.5,478.),(196,8.,488.),(232,74,520.),(322,96.,628.)));a=u*.0
        s=min(1,u/.42);c1=P0+(P1-P0)*s;cam=(1-k)**2*c1+2*k*(1-k)*P2+k*k*P3;tg=np.array([306,13,508.])*(1-k)+np.array([486,-8,540.])*k;cam=cam+[0,.7*math.sin(t*2.1)*(1-k),0];roll=.03*math.sin(t*1.6)*(1-k)
        amp=2.5-1.0*k;storm=.9;fl=(.95,.25);mc=tuple(x*.42 for x in mc);moon=(-.55,.42,.35);spr=1;rain=1;boats=BP;ex=.92;fogk=.0019;fov=66
    else:
        k=(t-13.2)/4.2;cam=G0+gr*(3.5-7*k)+gd*5*k;tg=GT+gr*(1-2*k);fov=50;amp=1.3;storm=.8;fl=(-.95,-.3);mc=tuple(x*.36 for x in mc);boats=BP;rain=.55;ex=.95;fogk=.0022;spr=.9
    p.cam[:]=[float(x) for x in cam];p.R[:]=look(cam,tg,roll);p.foc=H/2/math.tan(math.radians(fov)/2);m=np.array(moon)/np.linalg.norm(moon);p.moon[:]=m;p.mcol[:]=mc;p.flash=flash(t) if t>8.6 else 0;p.fx,p.fz=fl;p.storm=storm;p.amp=amp;p.fog=fogk
    for i,(x,z,yaw,sc,col) in enumerate(boats):
        cx,sx=math.cos(yaw),math.sin(yaw);h=[lib.seah(x+cx*a,z+sx*a,amp) for a in(-2.4,0,2.4)];y=sum(h)/3;hr=lib.seah(x-sx,z+cx,amp)-lib.seah(x+sx,z-cx,amp);tr,lp=boat(np.array([x,y+.12,z]),yaw,math.atan2(h[2]-h[0],4.8)*.8,-hr*.35+.03*math.sin(t*1.5+i),sc,col);TR.append(tr);L.append([*lp,1,.68,.34,15*sc])
        if t<4.6 and t>2.45:
            s=int(t*5)%2;L.append([lp[0]+.6,lp[1]+.8,lp[2],*((1,.03,.03) if s else (.04,.14,1)),150]);L.append([c[0]-ad[0]*14,9,c[2]-ad[2]*14,*((1,.03,.03) if s else (.04,.14,1)),260])
    if fence:
        q=np.array(RING,float);q2=np.roll(q,-1,0);hh=15*fence;ts=[]
        for j in range(7):
            y0,y1=j/7*hh-1,(j+1)/7*hh-1;g=(1-j/7)**1.7*(.40+.07*math.sin(t*9))
            for a,b in zip(q,q2):
                for tri in (((a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1])),((a[0],y0,a[1]),(b[0],y1,b[1]),(a[0],y1,a[1]))):ts.append(np.r_[np.ravel(tri),1,.09,.05,g,1])
        FE=A_(np.array(ts,np.float32));
        for j in range(0,len(q),max(1,len(q)//9)):L.append([q[j][0],5,q[j][1],1,.07,.04,70*fence])
    L=L[:40];p.nl=len(L)
    if L:p.L[:len(L)*7]=np.ravel(L).tolist()
    p.nt=len(tx)
    for i,q in enumerate(tx):p.T[i*16:i*16+16]=[float(v) for v in q]
    a=np.zeros((H,W,3),np.float32);dep=np.zeros((H,W),np.float32);lib.render(p,a,dep)
    if TR:T=A_(np.concatenate(TR));lib.tris(p,T,len(T),a,dep)
    if fence:lib.tris(p,FE,len(FE),a,dep)
    if spr:S=spray(t,spr);lib.parts(p,S,len(S),a,dep)
    # lamp glare
    Rm=np.array(p.R[:]).reshape(3,3);cam=np.array(p.cam[:]);gl=np.zeros_like(a)
    for q in L:
        if q[6]>200 or (fence and not boats):continue
        v=np.array(q[:3])-cam;z=v@Rm[2]
        if z<1:continue
        X=W/2+v@Rm[0]/z*p.foc;Y=H/2-v@Rm[1]/z*p.foc
        if 0<=X<W and 0<=Y<H and dep[int(Y),int(X)]>np.linalg.norm(v)-1.2:
            r=min(9,max(2.2,.30/z*p.foc));cv2.circle(gl,(int(X),int(Y)),int(r),[float(c*5) for c in q[3:6]],-1,cv2.LINE_AA)
    a+=cv2.GaussianBlur(gl,(0,0),2)*.5+cv2.GaussianBlur(gl,(0,0),13)*1.5+cv2.GaussianBlur(cv2.resize(gl,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),14).repeat(4,0).repeat(4,1)[:H,:W].__class__(1) if False else cv2.GaussianBlur(gl,(0,0),2)*.5+cv2.GaussianBlur(gl,(0,0),13)*1.05
    # lightning bolt
    for i,(s,g) in enumerate(FL):
        if 0<=t-s<.14 and g>.6:
            rb=np.random.default_rng(40+i);d=np.array([fl[0],0,fl[1]]);d/=np.linalg.norm(d);v=d+np.array([0,.02,0]);z=v@Rm[2]
            if z>.2:
                x=W/2+v@Rm[0]/z*p.foc+rb.uniform(-160,160);y1=H/2-v@Rm[1]/z*p.foc;pts=[(x+rb.uniform(-60,60),y1-620)]
                while pts[-1][1]<y1:pts.append((pts[-1][0]+rb.normal(0,17),pts[-1][1]+rb.uniform(14,34)))
                m=np.zeros((H,W),np.float32);cv2.polylines(m,[np.int32(pts)],False,1.,3,cv2.LINE_AA)
                for _ in range(4):
                    j=rb.integers(4,len(pts)-3);b=[pts[j]];sg=rb.choice([-1,1])
                    for _ in range(9):b.append((b[-1][0]+sg*rb.uniform(4,24),b[-1][1]+rb.uniform(8,24)))
                    cv2.polylines(m,[np.int32(b)],False,.5,1,cv2.LINE_AA)
                m=(m*5+cv2.GaussianBlur(m,(0,0),9)*7)*(dep>1e8);a+=m[...,None]*np.float32([.8,.9,1.15])*g
    b=cv2.GaussianBlur(np.clip(a-.8,0,5),(0,0),20)*.4+cv2.GaussianBlur(np.clip(a-.9,0,5),(0,0),6)*.3;a=(a+b)*ex;a=a*(2.51*a+.03)/(a*(2.43*a+.59)+.14);a=np.clip(a,0,1)**(1/2.2)
    sat=.62 if t>=8.6 else .86;lu=a@np.float32([.3,.59,.11]);a=lu[...,None]+(a-lu[...,None])*np.where(a[...,:1]>a[...,2:]*1.25,.98,sat).astype(np.float32)
    a=a*np.float32([.965,1.0,1.02])+(1-a)*np.float32([-.012,.002,.012])
    if rain:
        r=np.random.default_rng(n);m=np.zeros((H,W),np.float32)
        for q,(ln,w,al) in enumerate(((26,1,.22),(60,1,.30),(130,2,.20))):
            for _ in range(int((420,170,34)[q]*rain)):
                x,y=r.uniform(-60,W),r.uniform(-80,H);cv2.line(m,(int(x),int(y)),(int(x+ln*.22),int(y+ln)),al,w,cv2.LINE_AA)
        a+=(cv2.GaussianBlur(m,(0,0),.7)*(.34+.5*p.flash))[...,None]*np.float32([.8,.9,1])
    yv,xv=np.ogrid[0:H,0:W];vg=1-.34*(((xv/W-.5)*1.5)**2+((yv/H-.5)*1.25)**2);a=a*vg[...,None].astype(np.float32);a=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_CUBIC);bl=cv2.GaussianBlur(a,(0,0),1.4);a=a+(a-bl)*.55+np.random.default_rng(n).normal(0,.011,(1920,1080,1)).astype(np.float32)
    return (np.clip(a,0,1)*255).astype(np.uint8)[...,::-1]
if __name__=='__main__':
    if sys.argv[1]=='s':
        fr=[cv2.resize(frame(round(float(x)*30)),(400,711)) for x in sys.argv[2:]];c=6;fr+=[fr[0]*0]*(-len(fr)%c);cv2.imwrite('t.jpg',np.vstack([np.hstack(fr[i:i+c]) for i in range(0,len(fr),c)]))
    else:
        os.makedirs('bg',exist_ok=True)
        for n in range(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 1):
            if not os.path.exists(f'bg/{n:04}.jpg'):cv2.imwrite(f'bg/{n:04}.jpg',frame(n),[1,93])
