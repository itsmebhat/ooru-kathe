# Carved things: walls, tools, temple, elephant, lamp, phone, doors...
from people import *
import random
STONE2=(.80,.30,.16); GRAN=(.20,.20,.24); PALE=(1.35,1.08,.74); TR=(.62,.22,.12)
def blocks(s,x0,y0,x1,y1,bh=150,bw=330,seed=1,d=9,w=5):
    r=random.Random(seed); y=y0;i=0
    while y<y1:
        s.line([(x0,y),(x1,y)],w,d,m='sub',p='smooth',c=DK,ca=.35); x=x0+(bw*.5 if i%2 else bw*.1)+r.uniform(-30,30)
        while x<x1: s.line([(x,y),(x+r.uniform(-3,3),y+bh)],w,d,m='sub',p='smooth',c=DK,ca=.35); x+=bw*r.uniform(.8,1.2)
        y+=bh;i+=1
def petals(s,x0,x1,y,h=70,w=78,up=1,z=20,sh=0):
    n=int((x1-x0)/w)+2
    for i in range(-1,n):
        X=x0+i*w+sh%w; s.poly(f'M{X-w*.48},{y} C{X-w*.5},{y+h*.65*up} {X-w*.16},{y+h*.8*up} {X},{y+h*up} C{X+w*.16},{y+h*.8*up} {X+w*.5},{y+h*.65*up} {X+w*.48},{y}Z',20,18,z=z); s.poly(f'M{X-w*.24},{y} C{X-w*.25},{y+h*.42*up} {X-w*.08},{y+h*.55*up} {X},{y+h*.66*up} C{X+w*.08},{y+h*.55*up} {X+w*.25},{y+h*.42*up} {X+w*.24},{y}Z',9,8,m='sub')
def band(s,y,h,z=26,b=16,**o): s.rect(-200,y,1480,h,30,b,z=z,**o)
def beadrow(s,y,r=11,z=40,sh=0,x0=-20,x1=1100):
    x=x0+sh%(r*2.5)
    while x<x1: s.ell(x,y,r,r,r*1.3,z=z); x+=r*2.5
def pilaster(s,x,y0,y1,w=110,z=30):
    s.rect(x-w/2,y0,w,y1-y0,50,18,z=z); s.rect(x-w/2-22,y0,w+44,46,62,16,z=z); s.rect(x-w/2-12,y0+52,w+24,30,58,14,z=z); s.rect(x-w/2-22,y1-60,w+44,60,62,16,z=z)
    s.ell(x,y0+126,w*.56,40,50,z=z+26); m=(y0+y1)/2; s.ell(x,m,w*.34,w*.34,16,z=z+48,gr=(2,7,10,x,m,0,0)); s.ell(x,m,w*.1,w*.1,16,z=z+62); s.rect(x-w*.3,m+70,w*.6,y1-m-170,8,6,m='sub'); s.rect(x-w*.3,y0+186,w*.6,m-y0-260,8,6,m='sub')
def chisel(s,x,y,a,z=60,l=210,sc=1):  # tip at x,y ; a = direction from tip to head
    with s.at(x,y,sc,a,1,z):
        s.poly([(0,-13),(0,13),(40,9),(40,-9)],12,8,c=GRAN,g=.5,ro=.2); s.cap(36,0,10,l,0,12,1,c=GRAN,g=.5,ro=.2); s.cap(l-6,0,16,l+8,0,15,1,c=GRAN,g=.5,ro=.2)
def mallet(s,x,y,a,z=60,sc=1,l=190):  # hand at x,y ; handle goes along a, head at the end
    W=(.33,.15,.06)
    with s.at(x,y,sc,a,1,z):
        s.cap(-46,0,13,l,0,14,1,c=W,ro=.3); s.poly([(l-52,-78),(l+52,-70),(l+52,70),(l-52,78)],62,46,z=6,c=W,ro=.4,gr=(1,4,17,0,0,0,0)); s.rect(l-58,-52,116,14,68,8,z=6,c=(.18,.08,.03)); s.rect(l-58,38,116,14,68,8,z=6,c=(.18,.08,.03))
def swing(t,hits,up=-52,T=.5):  # mallet angle offset: 0 at the hit, up between hits
    n=min([h for h in hits if h>=t-.001],default=None); l=max([h for h in hits if h<=t],default=None); a=0
    if n is None: a=eo(cl((t-l)/.35))*.7
    else:
        k=n-t; d=(t-l) if l is not None else 9; a=(min(k/.09,1) if k<.09 else 1)*(eo(cl(d/.28)))
    return up*a
def since(t,hits): l=max([h for h in hits if h<=t],default=-9); return t-l
def elephant(s,x,y,sc,w=0,z=0,flip=1,up=0,**K):
    r0=s.ro;s.ro=.3
    with s.at(x,y,sc,0,flip,z):
        for bx,p,zz in((-88,0,6),(74,2.2,6),(-122,3.1,30),(104,5.2,30)):
            d=S(w+p)*20; s.cap(bx,-120,34,bx+d*.5,-60,28,1,z=zz-6,**K); s.cap(bx+d*.5,-60,28,bx+d,-14,30,1,z=zz-4,**K)
            for i in(-1,0,1): s.ell(bx+d+i*15,-2,8,8,14,z=zz+12)
        s.ell(-12,-178,168,96,84,z=14,**K); s.cap(-172,-200,9,-192,-110+S(w)*6,6,1,z=16,**K); s.ell(-193,-98+S(w)*6,9,18,12,z=16,**K)
        s.poly('M-100,-272 Q-10,-296 70,-268 L84,-150 Q-10,-122 -112,-150Z',16,14,z=88,gr=(1,5,30,0,0,45,0),**K); s.line('M-112,-154 Q-10,-126 84,-154',9,14,z=96,**K)
        s.ell(160,-232,78,82,80,z=36,k=10,**K); s.ell(178,-272,42,34,40,z=66,k=16,**K)
        P=[(214,-196,30),(238,-140,26),(244,-84,21),(236,-40,17),(258,-14,14)] if not up else [(214,-206,30),(258,-190,25),(284,-228,20),(282,-280,16),(258,-302,13)]
        for a,b in zip(P,P[1:]): s.cap(*a,*b,1,z=66,k=4,gr=(3,4,9,a[0],a[1],0,0),**K)
        s.cap(196,-178,12,262,-158,6,1,z=84,c=PALE,ca=.8); s.poly('M118,-292 C60,-300 38,-230 58,-176 C76,-140 110,-150 128,-190Z',34,30,z=92,gr=(2,6,22,150,-290,0,0),**K)
        s.ell(192,-246,10,7,9,z=112,c=(.04,.02,.02)); s.line('M176,-256 Q192,-266 208,-254',4,8,m='add')
    s.ro=r0
def lampstand(s,x,y,sc=1,z=20):
    with s.at(x,y,sc,0,1,z):
        s.ell(0,0,80,24,30,z=0,ro=.2); s.cap(0,-10,16,0,-210,11,1,z=20,ro=.2)
        for yy,r in((-40,24),(-110,20),(-170,24)): s.ell(0,yy,r,13,26,z=20,ro=.2)
        s.poly('M-70,-236 Q0,-262 70,-236 C62,-190 -62,-190 -70,-236Z',40,24,z=18,ro=.2)
def flame(post,x,y,t,sc=1,seed=0): post.append(('flame',x,y,sc,t+seed*3.7))
def phone(s,x,y,w,h,r=0,z=60,scr=(.03,.04,.07),body=(.03,.03,.04)):
    with s.at(x,y,1,r,1,z):
        def rr(a,b,q): 
            o=[]
            for cx,cy,g in((a-q,-b+q,-90),(a-q,b-q,0),(-a+q,b-q,90),(-a+q,-b+q,180)):
                for i in range(7): o.append((cx+q*math.cos(math.radians(g+i*15)),cy+q*math.sin(math.radians(g+i*15))))
            return o
        s.poly(rr(w/2,h/2,w*.12),40,14,c=body,g=.6,ro=.03); s.poly(rr(w/2-16,h/2-16,w*.10),4,4,m='sub',c=scr,ro=.03)
def palm(s,x,y,h,lean=60,t=0,z=10,sc=1):
    tx,ty=x+lean+S(t*1.3+x)*8,y-h; P=flat(f'M{x},{y} Q{x},{y-h*.6} {tx},{ty}',8)
    for i in range(len(P)-1): s.cap(*P[i],15*sc-i*.5,*P[i+1],14*sc-i*.5,1,z=z,gr=(3,4,11,x,y,0,0),ro=.4)
    for i,a in enumerate((-175,-150,-120,-90,-60,-30,-5,20,160)):
        q=math.radians(a+S(t*1.7+i)*4); l=190*sc; dx,dy=math.cos(q),math.sin(q); mx,my=tx+dx*l*.6,ty+dy*l*.6-26*sc; ex,ey=tx+dx*l,ty+dy*l+46*sc
        c=flat(f'M{tx},{ty} Q{mx},{my} {ex},{ey}',10); n=len(c); up=[];dn=[]
        for j,(u,v) in enumerate(c): k=S(j/(n-1)*math.pi*.92+.12)*30*sc*(1 if j%2 else .55); up.append((u-dy*k*.4,v-abs(dx)*k*.5-6));dn.append((u+dy*k*.4,v+abs(dx)*k+6))
        s.poly(up+dn[::-1],16,12,z=z+16+i%3*5,ro=.3); s.line(c,3.5,7,m='add')
    for q in(-1,0,1): s.ell(tx+q*20*sc,ty+16*sc,15*sc,17*sc,24,z=z+36)
def vimana(s,x,y,w,h,z=10,n=5,style='d'):
    r0=s.ro;s.ro=.5
    with s.at(x,y,1,0,1,z):
        bh=h*.34; s.rect(-w/2,-bh,w,bh,46,20,z=4)
        for q in(-.4,-.14,.14,.4): s.rect(q*w-w*.035,-bh+10,w*.07,bh-20,26,8,z=36)
        s.poly([(-w*.075,0),(-w*.075,-bh*.62),(w*.075,-bh*.62),(w*.075,0)],40,8,z=0,m='over',c=(.05,.02,.015)); s.rect(-w*.56,-bh-14,w*1.12,30,40,12,z=30)
        if style=='d':
            for i in range(n):
                k=i/n; ww=w*(1-.62*k); yy=-bh-(h-bh)*.86*k; hh=(h-bh)*.86/n; s.rect(-ww/2,yy-hh,ww,hh,44,18,z=6); s.rect(-ww*.54,yy-hh*.42,ww*1.08,hh*.22,34,9,z=26)
                m=max(5-i,2)
                for j in range(m): X=(-.5+(j+.5)/m)*ww*.94; s.ell(X,yy-hh*.72,ww/m*.36,hh*.34,24,z=40); s.ell(X,yy-hh*.66,ww/m*.13,hh*.17,14,m='sub',c=DK,ca=.6)
            yy=-bh-(h-bh)*.86; s.ell(0,yy-6,w*.23,(h-bh)*.12,50,z=24,gr=(1,5,18,0,0,0,0)); s.cap(0,yy-(h-bh)*.12,9,0,yy-(h-bh)*.2,5,1,z=40); s.ell(0,yy-(h-bh)*.13,15,12,20,z=40)
        else:
            s.poly(f'M{-w*.44},{-bh} C{-w*.42},{-h*.7} {-w*.26},{-h*.9} {-w*.12},{-h*.93} H{w*.12} C{w*.26},{-h*.9} {w*.42},{-h*.7} {w*.44},{-bh}Z',52,30,z=6,gr=(1,8,(h-bh)/11,0,0,90,0))
            s.poly(f'M{-w*.15},{-bh} C{-w*.14},{-h*.7} {-w*.09},{-h*.86} {-w*.05},{-h*.92} H{w*.05} C{w*.09},{-h*.86} {w*.14},{-h*.7} {w*.15},{-bh}Z',18,12,m='add'); s.ell(0,-h*.955,w*.19,h*.032,46,z=24,gr=(1,6,13,0,0,0,0)); s.cap(0,-h*.98,8,0,-h*1.02,4,1,z=36)
    s.ro=r0
def scribble(s,x,y,w,n,sz=46,seed=2,k=1,c=DK,ca=.6):  # invented marks, not real letters
    r=random.Random(seed); m=int(w/sz/.95)
    for j in range(n):
        for i in range(m):
            a=r.random(); 
            if (j*m+i)/(n*m)>k: return
            X=x+i*sz*.95;Y=y+j*sz*1.45
            if a<.1: continue
            u=sz*.32; d=[f'M{X-u},{Y} C{X-u},{Y-u*1.4} {X+u},{Y-u*1.4} {X+u},{Y} L{X+u},{Y+u}',f'M{X-u},{Y+u} L{X-u},{Y-u} Q{X+u},{Y-u} {X+u*.6},{Y+u*.6}',f'M{X},{Y-u} C{X+u*1.4},{Y-u} {X+u},{Y+u} {X-u*.3},{Y+u*.7} C{X-u*1.2},{Y+u*.3} {X-u*.4},{Y-u*.2} {X+u*.2},{Y+u*.1}',f'M{X-u},{Y-u*.2} L{X+u},{Y-u*.2}',f'M{X-u},{Y+u*.8} Q{X},{Y-u*2} {X+u},{Y+u*.8}'][int(a*50)%5]
            s.line(d,4.6,9,m='sub',c=c,ca=ca)
def speech(s,x,y,w,h,txt,k=1,tail=(0,90),z=60,**o):
    if k<=0: return
    with s.at(x,y,k,o.get('r',0),1,z):
        s.poly([(-20,h*.3),(26,h*.3),tail],20,8,c=PALE,ca=.7,ro=.3); s.poly(f'M{-w/2},{-h*.1} C{-w/2},{-h*.55} {w/2},{-h*.55} {w/2},{-h*.1} C{w/2},{h*.55} {-w/2},{h*.55} {-w/2},{-h*.1}Z',32,20,c=PALE,ca=.7,ro=.3); s.text(txt,0,0,o.get('size',60),h=9,b=9,m='sub',c=(.20,.06,.02),w=w*.8)
