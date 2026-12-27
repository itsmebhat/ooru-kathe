import sys
_a=sys.argv;sys.argv=['x','n']
import seq as Q
from seq import *
sys.argv=_a
D=103.6;NF=int(D*30);CI=np.array([306,0,506.])
CUT=[0,2.3,4.38,8.1,10.75,15.45,18.85,21.95,24.6,26.9,28.8,32.25,34.15,38.25,41.85,46.55,49.0,51.15,53.6,55.4,59.25,61.6,63.7,66.95,68.5,71.7,73.5,76.6,81.3,83.7,88.0,92.95,95.7,99.8,D]
BLUR=[(15.45,18.85),(41.85,46.55),(71.7,76.6)]
FLT=[(8.12,.8),(10.0,.5),(25.05,.95),(25.2,.55),(26.2,.6),(67.0,.95),(67.15,.5),(67.95,.8),(69.6,.6),(71.0,.7),(76.75,.9),(76.9,.5),(78.2,.8),(79.6,.7),(80.7,.85),(80.85,.5),(82.6,.55),(85.6,.4)]
Q.FL[:]=FLT;flash=lambda t:min(1,sum(g*math.exp(-(t-a)*7.5) for a,g in FLT if t>=a))
r_=np.random.default_rng(3)
# spray: many small droplets thrown up the west shore
SR2=r_.uniform(-1,1,(len(SP),120,4))
def spray(t,g):
    out=[]
    for i,(x,z) in enumerate(SP):
        per=2.1+SPp[i,1]*.5;a=(t+SPp[i,0])%per
        if a>1.75:continue
        r=SR2[i];vy=8.2+6.5*r[:,0];aa=np.maximum(a-(r[:,3]+1)*.10,0);y=.6+vy*aa*1.5-7.6*aa*aa;sp=(.5+4.0*aa);X=x+r[:,1]*sp+aa*3.4;Z=z+r[:,2]*sp+aa*1.2;big=(np.arange(120)%6==0)
        R=np.where(big,1.0+1.9*aa,.045+.07*aa);A=np.where(big,.10,.75)*g*np.clip(1-aa/1.7,0,1)**1.2*(.6+.4*r[:,3]);m=(y>0)&(aa>0)
        out.append(np.c_[X,y,Z,R,A,np.ones(120)][m])
    return A_(np.concatenate(out)) if out else np.zeros((0,6),np.float32)
def qd(o,a,b,c,d,col,em=0):o.append(np.r_[a,b,c,col,em,0]);o.append(np.r_[a,c,d,col,em,0])
# fort: laterite block walls, eight towers, gate
def mkfort():
    o=[];R=31;H_=13;pts=[(CI[0]+R*1.12*math.cos(a),CI[2]+R*math.sin(a)) for a in (np.arange(8)+.5)*math.pi/4];g=np.random.default_rng(9)
    def blk():k=g.uniform(.72,1.25);return np.array([.235,.105,.062])*k*(1+.12*g.uniform(-1,1,3))
    def wall(p,q,h,bw=2.6,bh=1.45,off=0):
        p,q=np.array(p),np.array(q);L=np.linalg.norm(q-p);n=max(2,int(L/bw));m=int(h/bh)
        for j in range(m):
            for i in range(n):
                a=p+(q-p)*(i+(j%2)*.5*(i>0))/n;b=p+(q-p)*min(1,(i+1+(j%2)*.5*(i<n-1))/n);y0,y1=j*bh,(j+1)*bh-.09;qd(o,(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1]),blk())
        for i in range(n):
            if i%2:continue
            a=p+(q-p)*i/n;b=p+(q-p)*(i+1)/n;qd(o,(a[0],m*bh,a[1]),(b[0],m*bh,b[1]),(b[0],m*bh+1.7,b[1]),(a[0],m*bh+1.7,a[1]),blk())
    for i in range(8):
        p,q=pts[i],pts[(i+1)%8];wall(p,q,H_);ip=[(CI[[0,2]]*.09+np.array(v)*.91) for v in(p,q)];y=H_-.6
        qd(o,(p[0],y,p[1]),(q[0],y,q[1]),(ip[1][0],y,ip[1][1]),(ip[0][0],y,ip[0][1]),(.20,.09,.055));wall(ip[0],ip[1],H_-.8,4,2)
        r=5.2;T=[(p[0]+r*math.cos(a),p[1]+r*math.sin(a)) for a in np.arange(12)*math.pi/6]
        for j in range(12):wall(T[j],T[(j+1)%12],H_+4.6,2.7)
        for j in range(12):o.append(np.r_[p[0],H_+3.8,p[1],T[j][0],H_+3.8,T[j][1],T[(j+1)%12][0],H_+3.8,T[(j+1)%12][1],.16,.075,.05,0,0])
    # gate facing the camera side (south east)
    p,q=np.array(pts[0]),np.array(pts[7]);m=(p+q)/2;d=(q-p)/np.linalg.norm(q-p);nn=np.array([m[0]-CI[0],m[1]-CI[2]]);nn/=np.linalg.norm(nn);e=m+nn*.25
    for w,h,c,k in((4.6,9.6,(.20,.09,.05),0),(3.4,8.2,(.05,.028,.016),.1)):
        a,b=e+nn*k-d*w,e+nn*k+d*w;qd(o,(a[0],0,a[1]),(b[0],0,b[1]),(b[0],h,b[1]),(a[0],h,a[1]),c)
    return A_(np.array(o,np.float32)),pts
TY=27;FORT,FP=mkfort()
def fort(up):
    global TY;TY=27-27*(1-up)
    F_=FORT.copy();F_[:,[1,4,7]]+=7.5-27*(1-up);return F_
RG=np.array(RING,float);rc=RG.mean(0)
def huts(k,t):
    o=[];L=[];n=18
    for i in range(n):
        p=RG[int(i*len(RG)/n)];u=(p-rc);u/=np.linalg.norm(u);c=p+u*5.5;kk=io((k*1.5-i/n*.5)/1.0) if k<1 else 1
        if kk<=0:continue
        y=2.6-9*(1-kk);s=3.0;ax=np.array([u[0],0,u[1]]);bx=np.array([-u[1],0,u[0]]);P=lambda a,b,h:tuple(np.array([c[0],y+h,c[1]])+ax*a*s+bx*b*s)
        for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):qd(o,P(a*.8-.06,b*.8,-2),P(a*.8+.06,b*.8,-2),P(a*.8+.06,b*.8,0),P(a*.8-.06,b*.8,0),(.2,.13,.08))
        qd(o,P(-1.3,-1.2,0),P(1.5,-1.2,0),P(1.5,1.2,0),P(-1.3,1.2,0),(.40,.26,.15))
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
            qd(o,P(*a,0),P(*b,0),P(*b,1.2),P(*a,1.2),(.55,.42,.28));f=lambda s_,h:tuple(np.array(P(*a,h))*(1-s_)+np.array(P(*b,h))*s_+ (ax*0));w=[np.array(v) for v in(f(.25,.3),f(.75,.3),f(.75,.95),f(.25,.95))];m=sum(w)/4-np.array([c[0],m0:=sum(v[1] for v in w)/4,c[1]]);m=m/np.linalg.norm(m)*.08;qd(o,*[tuple(v+m) for v in w],(1,.66,.28),1.7)
        ap=P(0,0,2.35)
        for a,b in(((-1.35,-1.35),(1.35,-1.35)),((1.35,-1.35),(1.35,1.35)),((1.35,1.35),(-1.35,1.35)),((-1.35,1.35),(-1.35,-1.35))):o.append(np.r_[P(*a,1.15),P(*b,1.15),ap,.38,.25,.12,0,0])
        L.append([c[0],y+2,c[1],1,.62,.28,16*kk])
    return A_(np.array(o,np.float32).reshape(-1,14)),L
def drone(c,yaw,t,s=1.):
    o=[];cy,sy=math.cos(yaw),math.sin(yaw);P=lambda x,y,z:(c[0]+s*(x*cy-z*sy),c[1]+s*y,c[2]+s*(x*sy+z*cy))
    def bx(a,b,cl,em=0):
        (x0,y0,z0),(x1,y1,z1)=a,b;v=lambda i:P((x0,x1)[i&1],(y0,y1)[i>>1&1],(z0,z1)[i>>2&1])
        for f in((0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)):qd(o,*[v(i) for i in f],cl,em)
    W_=(.22,.23,.25);bx((-.55,-.12,-.24),(.55,.16,.24),W_);bx((-.35,.16,-.16),(.3,.24,.16),(.35,.36,.38));bx((.42,-.34,-.12),(.66,-.1,.12),(.05,.05,.06));bx((.66,-.28,-.06),(.69,-.16,.06),(.1,.3,.6),1);bx((-.57,0,-.05),(-.55,.08,.05),(1,.08,.05),4*(int(t*4)%2))
    for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
        X,Z=a*.72,b*.72
        for e in(-.05,.05):qd(o,P(a*.4,.02,b*.18+e),P(X,.08,Z+e),P(X,.14,Z+e),P(a*.4,.10,b*.18+e),W_)
        qd(o,P(a*.4,.1,b*.18-.05),P(X,.14,Z-.05),P(X,.14,Z+.05),P(a*.4,.1,b*.18+.05),W_);bx((X-.07,.02,Z-.07),(X+.07,.24,Z+.07),(.2,.2,.22));bx((X-.03,-.38,Z-.03),(X+.03,.02,Z+.03),(.3,.3,.32))
        th=t*37+a+b*2
        for h in(0,math.pi/2,.4,.8):
            q=[(X+.52*math.cos(th+h+e),Z+.52*math.sin(th+h+e)) for e in(-.07,.07)];g=[(X-.52*math.cos(th+h+e),Z-.52*math.sin(th+h+e)) for e in(-.07,.07)];o.append(np.r_[P(X,.27,Z),P(q[0][0],.27,q[0][1]),P(q[1][0],.27,q[1][1]),.05,.05,.05,1.2,0]);o.append(np.r_[P(X,.27,Z),P(g[0][0],.27,g[0][1]),P(g[1][0],.27,g[1][1]),.05,.05,.05,1.2,0])
    return A_(np.array(o,np.float32))
# large fleet behind the island
FB=[];g_=np.random.default_rng(21)
for _ in range(4000):
    d,o=g_.uniform(14,185),g_.uniform(-62,58);x,z=(G0+gd*d*.75+gr*o+np.array([18,0,-6]))[[0,2]]
    if not(0<x<GW and 0<z<GH) or sdv[int(z),int(x)]>-9 or SH[int(z),int(x)]>.72:continue
    if all((x-b[0])**2+(z-b[1])**2>10.5**2 for b in FB):FB.append((x,z,g_.uniform(1.9,3.1),1.2,COL[len(FB)%5]))
    if len(FB)>=70:break
NIGHT=dict(day=0,moon=(-.90,.19,-.13),mc=(.62,.74,.86),storm=0,amp=.55,fog=.0016,ex=.95,fov=62,sat=.92)
DAY=dict(day=1,moon=(.35,.62,.55),mc=(2.1,1.9,1.55),storm=-.05,amp=.75,fog=.0006,ex=.60,sat=1.30)
DUSK=dict(day=.30,moon=(-.95,.10,.12),mc=(2.1,1.05,.45),storm=-.1,amp=.7,fog=.0016,ex=.86,sat=1.18)
STORM=dict(day=.05,moon=(-.55,.42,.35),mc=(.28,.33,.38),storm=.9,amp=2.2,fog=.0019,ex=1.06,rain=1,sat=.72)
WHITE=(1.0,1.0,.98);FIRE=(1.4,.42,.08)
def pop(t,a,d=.32):return io((t-a)/d*.65+.35) if t>=a else 0
def orb(an,R,y):return np.array([CI[0]+R*math.cos(an),y,CI[2]+R*math.sin(an)])
def face(c,cam):f=(np.array(c)-cam)*[1,0,1];return f/np.linalg.norm(f)
def T3(i,s,c,h,cam,col,t,a,rise=8,dp=None):
    u=pop(t,a)
    if not u:return None
    cc=np.array(c,float)+[0,-rise*(1-u),0];return txt(i,s,cc,h,cam,col,1,dp)
def scene(t):
    i=max(j for j in range(len(CUT)-1) if t>=CUT[j]);a,b=CUT[i],CUT[i+1];k=(t-a)/(b-a);S=dict(NIGHT);S.update(tx=[],boats=[],tr=[],L=[],fence=0,spr=0,rain=0,fl=(-1,-.2),roll=0,i=i,k=k,torch=0);X=S['tx'].append;ek=io(k)
    side=np.cross(ad,[0,1,0]);A0_=np.array(A0)
    if i in(0,1):
        q=t/4.38;S['cam']=mixv(A0,A1,q);S['tg']=(306,11+1.5*q,506);S['roll']=.012*math.sin(t*1.1);c=A0_*[1,0,1]+ad*66
        if i==0:X(T3(0,'8 PEOPLE',c+[0,4.7,0],7.5,A0,YEL,t,-.12,7))
        else:X(T3(0,'POLICE CASE',c+side*3.4+[0,3.4,0],5.7,A0,RED,t,2.75,11));S['pol']=c
        z=A0_*[1,0,1]+ad*(24+5*t)+side*(-5.2+1.9*t);S['boats']=[(z[0],z[2],math.atan2(ad[2],ad[0]),1.15,COL[0])]
    elif i==2:
        S.update(fov=55,amp=.8,ex=1.1,storm=.15,fence=io((t-4.7)/1.1));S['cam']=orb(.52+.5*k,215-46*k,108-28*k);S['tg']=(306,4,506);X(T3(0,'30 YEARS',(306,38,506),19.5,S['cam'],YEL,t,6.6,30,4))
    elif i==3:
        S.update(fov=60,storm=.6,fence=1,ex=.85,fl=(-1,-.45));o=np.array([455,0,585.]);S['cam']=mixv((455,10,585),(438,9,577),k);S['tg']=(318,17,508);d=face((318,0,508),o);c=o+d*70;X(T3(0,'FOR?',c+[0,5.8,0],11.6,o,YEL,t,9.75,12));X(T3(1,'WHAT',c+[0,18.8,0],11.6,o,YEL,t,8.55,20))
    elif i in(4,5):
        q=(t-10.75)/8.1;S.update(amp=.7,ex=.95);o=np.array([442,0,560.]);d=face((306,0,506),o);S['cam']=o-d*(26*q)+[0,5.5+3*q,0];S['tg']=(306,15,506);S['roll']=-.012*math.sin(t);c=o+d*52
        if i==4:
            if t<13.45:X(T3(0,'ಸರ್ಕಾರ',c+[0,5.2,0],8.4,o,WHITE,t,11.05,10))
            else:X(T3(0,'130 YEARS',c+[0,5.5,0],8.2,o,YEL,t,13.5,9));X(T3(1,'AGO',c+[0,15.2,0],7.0,o,YEL,t,14.85,14))
    elif i==6:
        S.update(DAY);S['cam']=np.array([70,150,610.])+np.array([22,-34,-22])*ek;S['tg']=np.array([420,0,432.]);S['fov']=58;X(T3(0,'BAHADURGAD',(306,40,506),17,S['cam'],YEL,t,19.55,40,5));X(T3(1,'MALPE',(640,34,395),25,S['cam'],WHITE,t,21.35,40,5))
    elif i==7:
        S.update(DAY,day=.75,amp=1.5,ex=.70);o=np.array([95,0,560.]);d=face((40,0,300),o);S['cam']=o+d*(16*k)+[0,4.6,0];S['tg']=o+d*90+[0,7,0];S['roll']=.03*math.sin(t*1.4);X(T3(0,'DARIYA',o+d*62+[0,6.0,0],9.6,o,YEL,t,22.05,12))
    elif i==8:
        S.update(STORM,amp=2.6,storm=.7);o=np.array([95,0,330.]);d=face((60,0,120),o);S['cam']=o+d*(9*k)+[0,6.4,0];S['tg']=o+d*90+[0,11,0];S['roll']=.05*math.sin(t*1.9);S['fl']=(d[0],d[2]);X(T3(0,'BAHADUR',o+d*64+[0,8.6,0],8.2,o,YEL,t,24.7,14))
    elif i==9:
        S.update(DUSK);o=np.array([438,0,582.]);d=face((306,0,506),o);S['cam']=o+d*10*k+[0,7+2*k,0];S['tg']=(306,20,506);S['tr'].append(fort(io((t-27.0)/1.5)));S['fov']=54;X(T3(0,'GAD',o+d*58+[0,6.4,0],11.5,o,YEL,t,27.0,12));S['torch']=io((t-28)/.6)
    elif i==10:
        S.update(DUSK);S['cam']=orb(.35+.75*k,150-18*k,66-14*k);S['tg']=(306,14,506);S['fov']=56;S['tr'].append(fort(1));S['torch']=1
        if t>30.4:X(T3(0,'IN THE SEA',(306,44,506),13.5,S['cam'],YEL,t,30.45,30,3))
    elif i==11:
        S.update(amp=.5,ex=1.05);o=np.array([410,0,560.]);d=face((306,0,506),o);S['cam']=o+d*7*k+[0,9,0];S['tg']=(306,24,506);S['fov']=58;S['tr'].append(fort(1));S['torch']=1.3;X(T3(0,'A RAJA?',o+d*42+[0,9.0,0],5.0,o,FIRE,t,33.0,10))
    elif i==12:
        S.update(DUSK,ex=.92);kk=io(k);S['cam']=mixv(tuple(orb(.10,92,30)),tuple(orb(-.62,78,44)),kk);S['tg']=(306,17,506);S['fov']=58;S['tr'].append(fort(.5+.5*io((t-36.6)/1.1)));S['torch']=io((t-37.3)/.5)
    elif i in(13,14):
        q=(t-38.25)/8.3;S.update(DUSK,day=.38,ex=.80);o=np.array([520,0,640.]);d=face((306,0,506),o);S['cam']=o+d*(26*q)+[0,7+3*q,0];S['tg']=(306,18,506);S['fov']=52;S['tr'].append(fort(1));S['torch']=.6
        if i==13:X(T3(0,'1801',o+d*82+[0,9.5,0],17,o,YEL,t,38.6,18))
    elif i==15:
        q=io((t-47.05)/1.5);S.update(DUSK);
        for n_ in('day','ex','fog','sat','storm','amp'):S[n_]=S[n_]*(1-q)+DAY[n_]*q
        S['mc']=mixv(DUSK['mc'],DAY['mc'],q);S['moon']=mixv(DUSK['moon'],DAY['moon'],q);S['cam']=orb(.62-.16*k,142-10*k,50);S['tg']=(306,12,506);S['fov']=56;S['tr'].append(fort(1-io((t-46.95)/1.25)));S['torch']=1-q;X(T3(0,'TODAY?',(306,43,506),17,S['cam'],YEL,t,46.9,26,4))
    elif i==16:
        S.update(DAY);S['cam']=orb(.55-.06*k,176-34*k,64-4*k);S['tg']=(306,20,506);S['fov']=54;d=(CI-S['cam']);d/=np.linalg.norm(d);rt=np.cross(d,[0,1,0]);rt/=np.linalg.norm(rt);c=S['cam']+d*(6.6+7*io(k*1.0))+rt*(2.3*(1-ek)-.5)+[0,1.35-.5*k+.12*math.sin(t*4),0];S['tr'].append(drone(c,math.atan2(d[2],d[0]),t,1.35))
    elif i==17:
        S.update(DAY,ex=.60);S['cam']=np.array([286+36*k,112-20*k,520-22*k]);S['tg']=np.array([S['cam'][0]+8,0,S['cam'][2]-17]);S['fov']=58;S['roll']=.05*k
    elif i in(18,19,20):
        q=(t-53.6)/8.0;S.update(DUSK,day=.42,ex=.80,mc=(1.9,1.1,.62));S['cam']=orb(1.0-.62*q,158-20*q,58-16*q);S['tg']=(306,8,506);S['fov']=57;h,L=huts(io((t-53.75)/1.4) if i==18 else 1,t);S['tr'].append(h);S['L']+=L
        if i==18:X(T3(0,'TOURISTS?',(306,38,506),13.6,S['cam'],YEL,t,54.5,26,3))
        elif i==19:X(T3(0,'₹158 CRORE',(306,38,506),13.6,S['cam'],YEL,t,57.95,28,3))
        else:X(T3(0,'ON HOLD',(306,38,506),15.5,S['cam'],RED,t,60.6,28,3))
    elif i==21:
        S.update(DUSK,ex=.9);S['cam']=G0+gr*(5-6*k)+gd*4*k+[0,1.5,0];S['tg']=GT+[0,1,0];S['fov']=54;S['amp']=.8;S['boats']=BP[2:];o=G0;X(T3(0,'5 JAN',G0*[1,0,1]+gd*50+[0,13.6,0],8.2,o,YEL,t,62.4,14))
    elif i==22:
        S.update(ex=1.0,storm=.35,amp=.8);S['cam']=orb(.30+.32*k,150-6*k,54);S['tg']=(306,13,506);S['fov']=57;f1=1-io((t-64.75)/.75);f2=1-io((t-66.15)/.7)
        if f1>0:S['tr'].append(fort(f1));S['torch']=f1
        if f2>0:h,L=huts(f2,t);S['tr'].append(h);S['L']+=[[*l[:6],l[6]*f2] for l in L]
        if t<65.35:X(T3(0,'NOT A RAJA',(306,43,506),13,S['cam'],RED,t,64.1,26,3))
        else:X(T3(0,'NOT TOURISTS',(306,43,506),11.4,S['cam'],RED,t,65.6,26,3))
    elif i==23:
        S.update(STORM,amp=1.6,rain=.6);S['fl']=(-1,-.45);o=np.array([455,0,585.]);S['cam']=mixv((455,10,585),(440,9,578),k);S['tg']=(318,17,508);S['fov']=60;d=face((318,0,508),o);c=o+d*70;X(T3(0,'WHOM?',c+[0,6.2,0],10.4,o,YEL,t,67.75,14));X(T3(1,'FOR',c+[0,18.0,0],10.4,o,YEL,t,67.35,20))
    elif i in(24,25,26):
        q=(t-68.5)/8.1;S.update(ex=.95,amp=.9,storm=.6,rain=.35);S['fl']=(-1,-.2);o=np.array([468,0,490.]);d=face((306,0,506),o);S['cam']=o+d*(14*q)+[0,7,0];S['tg']=(306,18,506);S['fov']=60
        if i==24:X(T3(0,'1895',o+d*60+[0,9.0,0],14,o,YEL,t,70.55,20))
    elif i==27:
        u=k;kk=io((u-.26)/.66);P0,P1,P2,P3=map(np.array,((168,6.5,478.),(196,8.,488.),(232,74,520.),(322,96.,628.)));s=min(1,u/.42);c1=P0+(P1-P0)*s;cam=(1-kk)**2*c1+2*kk*(1-kk)*P2+kk*kk*P3
        S.update(STORM,amp=2.5-1.0*kk,ex=1.02,fov=66,spr=1);S['fl']=(.95,.25);S['cam']=cam+[0,.7*math.sin(t*2.1)*(1-kk),0];S['tg']=np.array([306,13,508.])*(1-kk)+np.array([486,-8,540.])*kk;S['roll']=.03*math.sin(t*1.6)*(1-kk);S['boats']=BP+FB[:26]
    elif i in(28,29):
        q=(t-81.3)/6.7;S.update(STORM,amp=1.1,ex=1.12,rain=.45,spr=.9 if i==28 else 0);S['fl']=(-.95,-.3);S['cam']=G0+gr*(3.5-8*q)+gd*8*q;S['tg']=GT+gr*(1-2*q);S['fov']=52;S['boats']=BP
        if i==28:X(T3(0,'BOATS',G0*[1,0,1]+gd*56+[0,15.6,0],8.4,G0,YEL,t,82.75,16))
    elif i==30:
        S.update(DUSK,day=.36,ex=.86,amp=.5,fog=.0013);c=np.array([560,0,600.]);an=-.55+1.0*k;S['cam']=c+[math.cos(an+2.2)*15.5,3.9-.5*k,math.sin(an+2.2)*15.5];S['tg']=c+[0,1.6,0];S['fov']=50;S['boats']=[(c[0],c[2],2.75,1.7,COL[0])]+BP[1:7]
    elif i==31:
        S.update(ex=1.1,amp=.7,fog=.0013);S['cam']=np.array([330,60+30*k,640.])+np.array([-22,0,18])*k;S['tg']=np.array([474,0,594.]);S['fov']=56;S['nb']=int(4+66*io(k*1.05));S['boats']=FB[:S['nb']]
    elif i==32:
        S.update(DUSK,day=.42,ex=.84,amp=.65);o=np.array([500,0,600.]);d=face((306,0,506),o);r=np.cross(d,[0,1,0]);S['cam']=o+[0,4.6,0]+d*3*k;S['tg']=o+d*60+[0,8,0];S['fov']=52;m=4.2*(t-95.7);yaw=math.atan2(d[2],d[0]);S['boats']=[(*(o+d*(20+m)+r*-4.2)[[0,2]],yaw+.10,1.35,COL[1]),(*(o+d*(27+m*.95)+r*5.0)[[0,2]],yaw-.06,1.35,COL[2]),(*(o+d*(48+m*.8)+r*-13)[[0,2]],yaw,1.3,COL[3])]
        X(T3(0,'THEIR STORY',o+d*78+[0,18.5,0],6.7,o,YEL,t,98.45,16))
    else:
        S.update(DUSK,day=.42,ex=.84,amp=.65);o=np.array([500,0,600.]);d=face((306,0,506),o);r=np.cross(d,[0,1,0]);S['cam']=o+[0,5+1.4*k,0]-d*3*k;S['tg']=o+d*60+[0,10,0];S['fov']=54;m=3.0*(t-99.8);yaw=math.atan2(d[2],d[0]);S['boats']=[(*(o+d*(48+m)+r*-9)[[0,2]],yaw+.1,1.3,COL[1]),(*(o+d*(56+m)+r*9)[[0,2]],yaw-.1,1.3,COL[2])];X(T3(0,'ಊರು ಕಥೆ',o+d*70+[0,14.5,0],8.8,o,YEL,t,100.9,16))
    S['tx']=[x for x in S['tx'] if x is not None];return S
def frame(n,small=False):
    t=n/30;S=scene(t);W,H=(378,672) if small else (756,1344);ocean(20+t);p=PP();p.W,p.H=W,H;p.time=t+3;cam,tg=np.array(S['cam'],float),S['tg'];amp=S['amp'];fl=S['fl'];tx=S['tx'][:2];L=S['L'];TR=list(S['tr'])
    p.cam[:]=[float(x) for x in cam];p.R[:]=look(cam,tg,S['roll']);p.foc=H/2/math.tan(math.radians(S['fov'])/2);m=np.array(S['moon'],float);p.moon[:]=m/np.linalg.norm(m);p.mcol[:]=[float(x) for x in S['mc']];p.flash=flash(t);p.fx,p.fz=fl;p.storm=S['storm'];p.amp=amp;p.fog=S['fog'];p.day=S['day'];nf=len(TR);lib.setocean(*ocean.k,OL)
    lib.seah(0,0,amp);BL=[]
    for i,(x,z,yaw,sc,col) in enumerate(S['boats']):
        cx,sx=math.cos(yaw),math.sin(yaw);h=[lib.seah(x+cx*a,z+sx*a,amp) for a in(-2.4,0,2.4)];y=sum(h)/3;hr=lib.seah(x-sx,z+cx,amp)-lib.seah(x+sx,z-cx,amp);lamp=1 if S['day']<.5 else .2;tr,lp=boat(np.array([x,y+.12*sc,z]),yaw,math.atan2(h[2]-h[0],4.8)*.8,-hr*.35+.03*math.sin(t*1.5+i),sc,col,lamp);TR.append(tr);BL.append([*lp,1,.68,.34,15*sc*(1 if S['day']<.2 else .5)])
        if 'pol' in S:
            s=int(t*5)%2;c=S['pol'];q=((1,.03,.03) if s else (.04,.14,1));BL.append([lp[0]+.6,lp[1]+.8,lp[2],*q,150]);BL.append([c[0]-ad[0]*14,9,c[2]-ad[2]*14,*q,260])
    if S['torch']>0:
        for i,(x,z) in enumerate(FP):BL.append([x+(x-CI[0])*.2,TY,z+(z-CI[2])*.2,1,.45,.14,(34+7*math.sin(t*13+i*2))*S['torch']])
    L=sorted(BL+L,key=lambda q:sum((np.array(q[:3])-cam)**2));AL=L;fence=S['fence'];FE=None
    if fence:
        q=RG;q2=np.roll(q,-1,0);hh=15*fence;ts=[]
        for j in range(7):
            y0,y1=j/7*hh-1,(j+1)/7*hh-1;g=(1-j/7)**1.7*(.40+.07*math.sin(t*9))
            for a,b in zip(q,q2):
                for tri in (((a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1])),((a[0],y0,a[1]),(b[0],y1,b[1]),(a[0],y1,a[1]))):ts.append(np.r_[np.ravel(tri),1,.09,.05,g,1])
        FE=A_(np.array(ts,np.float32));FLi=[[q[j][0],5,q[j][1],1,.07,.04,70*fence] for j in range(0,len(q),max(1,len(q)//9))];L=FLi+L
    L=L[:40];p.nl=len(L)
    if L:p.L[:len(L)*7]=np.ravel(L).tolist()
    p.nt=len(tx)
    for i,q in enumerate(tx):p.T[i*16:i*16+16]=[float(v) for v in q]
    a=np.zeros((H,W,3),np.float32);dep=np.zeros((H,W),np.float32);lib.render(p,a,dep)
    if TR:T=A_(np.concatenate(TR));lib.tris(p,T,len(T),a,dep)
    if FE is not None:lib.tris(p,FE,len(FE),a,dep)
    if S['spr']:s=spray(t,S['spr']);lib.parts(p,s,len(s),a,dep)
    Rm=np.array(p.R[:]).reshape(3,3);gl=np.zeros_like(a);any_=0;s_=W/810
    for q in AL:
        if q[6]>200:continue
        v=np.array(q[:3])-cam;z=v@Rm[2]
        if z<1:continue
        X=W/2+v@Rm[0]/z*p.foc;Y=H/2-v@Rm[1]/z*p.foc
        if 0<=X<W and 0<=Y<H and dep[int(Y),int(X)]>np.linalg.norm(v)-1.6:
            r=min(9*s_,max(1.6*s_,.30/z*p.foc*(2.2 if q[4]<.5 else 1)));cv2.circle(gl,(int(X),int(Y)),max(1,int(r)),[float(c*5*(1-.6*S['day'])) for c in q[3:6]],-1,cv2.LINE_AA);any_=1
    if any_:
        qg=cv2.GaussianBlur(cv2.resize(gl,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),13*s_/4);a+=cv2.GaussianBlur(gl,(0,0),2*s_)*.5+cv2.resize(qg,(W,H),interpolation=cv2.INTER_LINEAR)*1.05
    for i,(s,g) in enumerate(FLT):
        if 0<=t-s<.14 and g>.55:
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
    ex=S['ex'];hd=cv2.resize(np.clip(a-.85,0,5),(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.resize(cv2.GaussianBlur(hd,(0,0),5)*.4+cv2.GaussianBlur(hd,(0,0),1.5)*.3,(W,H),interpolation=cv2.INTER_LINEAR);a=(a+b)*ex;a=a*(2.51*a+.03)/(a*(2.43*a+.59)+.14);a=np.clip(a,0,1)**(1/2.45)
    lu=a@np.float32([.3,.59,.11]);a=lu[...,None]+(a-lu[...,None])*np.where(a[...,:1]>a[...,2:]*1.25,max(1.08,S['sat']),S['sat']).astype(np.float32);ct=1.06+.16*S['day'];a=(a-.5)*ct+.5-.02*S['day']
    if S['rain']:
        r=np.random.default_rng(n);m=np.zeros((H,W),np.float32)
        for q,(ln,w,al) in enumerate(((26,1,.22),(60,1,.30),(130,2,.20))):
            for _ in range(int((420,170,34)[q]*S['rain'])):
                x,y=r.uniform(-60,W),r.uniform(-80,H);cv2.line(m,(int(x),int(y)),(int(x+ln*.22),int(y+ln)),al,w,cv2.LINE_AA)
        a+=(cv2.GaussianBlur(m,(0,0),.7)*(.34+.5*p.flash))[...,None]*np.float32([.8,.9,1])
    yv,xv=np.ogrid[0:H,0:W];vg=1-.30*(((xv/W-.5)*1.5)**2+((yv/H-.5)*1.25)**2);a=a*vg[...,None].astype(np.float32)
    u=(np.clip(a,0,1)*255).astype(np.uint8)[...,::-1]
    if small:return cv2.resize(u,(1080,1920),interpolation=cv2.INTER_CUBIC)
    u=cv2.resize(u,(1080,1920),interpolation=cv2.INTER_CUBIC);u=cv2.addWeighted(u,1.6,cv2.GaussianBlur(u,(0,0),1.5),-.6,0);k=n%7;return cv2.add(u,GR[k],dtype=cv2.CV_8U)
_g=np.random.default_rng(1);GR=[cv2.merge([x,x,x]) for x in (np.clip(_g.normal(0,2.6,(1920,1080)),-9,9).astype(np.int16) for _ in range(7))]
_ca=cv2.add
def _add(u,g,dtype=None):return np.clip(u.astype(np.int16)+g,0,255).astype(np.uint8)
cv2.add=_add
isb=lambda t:any(a+.45<t<b-.35 for a,b in BLUR)
if __name__=='__main__':
    if sys.argv[1]=='s':
        fr=[cv2.resize(frame(round(float(x)*30),isb(float(x))),(300,533),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];c=8;fr+=[fr[0]*0]*(-len(fr)%c);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(fr[i:i+c]) for i in range(0,len(fr),c)]))
    else:
        os.makedirs('bg2',exist_ok=True)
        for n in range(int(sys.argv[2]),min(NF,int(sys.argv[3]))):
            if not os.path.exists(f'bg2/{n:04}.jpg'):cv2.imwrite(f'bg2/{n:04}.jpg',frame(n,isb(n/30)),[1,91])
