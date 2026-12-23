# Carved people. Head origin = middle of the face, about 260 tall. Body origin = middle of the shoulders line.
import math
from stone import *
S=math.sin
def rgb(h): v=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return tuple(x**2.2 for x in v)
DK=(.10,.055,.03)
# o: look(x,y -1..1) lid 0..1 brow -1 sad..1 angry by lift mouth(smile smirk flat sad o open grin talk) talk 0..1 hair(knot wrap crop bunlow bald) beard must age tilt ; col = painted colours or None for bare stone
def head(s,x,y,sc,o,z=0):
    lk=o.get('look',(0,0)); X=lk[0]*15; Y=lk[1]*9; age=o.get('age',0); C=o.get('col') or {}; sk=C.get('skin'); hc=C.get('hair'); kw=lambda c:dict(c=c) if c else {}
    dk=o.get('dk',DK); hs=o.get('hair','knot'); eye=C.get('eye',(.98,.80,.56)) ; lid=o.get('lid',.2); wn=o.get('wide',1)
    r0=s.ro; s.ro=.16
    with s.at(x,y,sc,o.get('tilt',0),1,z):
        # ears
        for q in (-1,1):
            s.ell(q*97-X*.5,6,20,32,34,q*8,z=6,**kw(sk)); s.ell(q*97-X*.5,4,10,19,10,q*8,m='sub',c=dk,ca=.35)
            if o.get('ring',1): s.ell(q*99-X*.5,46,15,15,30,z=12,g=.5 if C else 0,**kw(C.get('gold'))); s.ell(q*99-X*.5,46,6,6,14,m='sub',c=dk,ca=.6)
        if hs=='knot': s.ell(X*-.4+o.get('knx',0),-150,46,40,62,z=10,gr=(3,7,11,X*-.4,-150,0,0),c=hc or o.get('hairc',(.30,.15,.06)),ca=.72 if not hc else 1)
        if hs=='bunlow':
            s.ell(92,66,40,44,46,z=4,gr=(3,7,11,92,66,0,0),c=hc or o.get('hairc',(.30,.15,.06)),ca=.72); [s.ell(92+44*math.cos(a*.42-.9),66+46*S(a*.42-.9),10,10,16,z=22,c=(1.3,1.15,.9),ca=.9) for a in range(8)]
        # skull and jaw
        s.ell(0,-18,98,112,84,k=6,z=10,**kw(sk)); s.ell(X*.35,48,76*wn,82,74,k=22,z=12,**kw(sk))
        for q in (-1,1): s.ell(q*50+X*.8,34+Y*.5,34,28,o.get('cheek',10),m='add',p='smooth')
        s.ell(X*.7,102+Y*.4,26,18,9,m='add',p='smooth')
        s.ell(X*.6,-66+Y*.3,74,34,6,m='add',p='smooth')
        # eyes
        for q in (-1,1):
            ex,ey=q*41+X,-14+Y; ew=33
            s.ell(ex,ey-2,45,32,15,m='sub',p='smooth')
            top=-22*(1-lid*.0); a=f'M-{ew},3 C-20,{top-3} 14,{top-4} {ew},-2 C18,18 -14,20 -{ew},3Z'
            if q<0: a=f'M-{ew},-2 C-14,{top-4} 20,{top-3} {ew},3 C14,20 -18,18 -{ew},-2Z'
            with s.at(ex,ey,1):
                shut=lid>=.93
                if not shut:
                    s.poly(a,17,17,m='add',c=eye,ca=.8 if C else .55)
                    px,py=lk[0]*11,lk[1]*7+lid*2-1; pr=15.5*o.get('pr',1)
                    s.ell(px,py,pr,pr,9,m='sub',p='round',c=C.get('iris',dk),ca=.97); s.ell(px-4.5,py-5,4.2,4.2,8,m='add',c=(1.5,1.35,1.1),ca=1)
                if lid>0.02 :
                    yl=-25+lid*44; pts=[(-ew-5,-3 if q<0 else 4)]+[(u,-24-10*math.cos(u/ew*1.4)) for u in(-24,-8,8,24)]+[(ew+5,4 if q<0 else -3)]+[(u,max(yl*(1-(u/(ew+5))**2)+ (2)*((u/(ew+5))**2),-24)) for u in(26,16,6,-4,-14,-26)]
                    s.poly(pts,15,11,m='add',**kw(sk))
                # lids: raised rims
                ut=f'M-{ew+4},{-1 if q<0 else 5} C-20,{top-6+lid*7} 18,{top-7+lid*7} {ew+4},{5 if q<0 else -1}'
                s.line(ut,6,7,m='add'); s.line(f'M-{ew+2},{1 if q<0 else 5} C-16,22 16,22 {ew+2},{5 if q<0 else 1}',4,3,m='add')
                if shut: s.line(f'M-{ew},2 C-16,{12 if not o.get("happy") else -12} 16,{12 if not o.get("happy") else -12} {ew},2',4,9,m='sub',c=dk,ca=.9)
                if age: s.line(f'M{q*(ew+6)},4 L{q*(ew+20)},-6',3,4,m='sub',c=dk,ca=.3); s.line(f'M{q*(ew+6)},9 L{q*(ew+22)},9',3,4,m='sub',c=dk,ca=.3); s.line('M-22,27 Q0,36 24,24',3.4,4,m='sub',c=dk,ca=.25)
            b=o.get('brow',0); b=b[0 if q<0 else 1] if isinstance(b,tuple) else b; by=o.get('by',0); by=by[0 if q<0 else 1] if isinstance(by,tuple) else by; yy=-54+Y*1.1-by*15
            s.line(f'M{q*78+X*.8},{yy+8-b*10} Q{q*50+X},{yy-13-b*3} {q*15+X},{yy+4+b*13}',o.get('bw',10),13,m='add',c=hc or dk,ca=.75 if C else .38,gr=(1,2.5,5,0,0,q*28,0))
        if o.get('frown') or o.get('brow',0)==1: s.line(f'M{X-7},{-62+Y} Q{X-3},{-50+Y} {X-7},{-40+Y}',3.5,6,m='sub',c=dk,ca=.4); s.line(f'M{X+7},{-62+Y} Q{X+3},{-50+Y} {X+7},{-40+Y}',3.5,6,m='sub',c=dk,ca=.4)
        if age: s.line(f'M-46,{-88+Y*.5} Q{X},{-98+Y*.5} 48,{-88+Y*.5}',3.4,5,m='sub',c=dk,ca=.3); s.line(f'M-38,{-74+Y*.5} Q{X},{-82+Y*.5} 40,{-74+Y*.5}',3,4,m='sub',c=dk,ca=.25)
        # nose
        nx=X*1.35; s.line([(X*1.05,-40+Y),(nx,8+Y),(nx,30+Y)],15,25,m='add',p='smooth'); s.ell(nx,29+Y,18,15,19,m='add',p='round')
        for q in(-1,1): s.ell(nx+q*17,34+Y,11,9,12,m='add'); s.ell(nx+q*10,42+Y,5.5,3.6,9,m='sub',c=dk,ca=.8)
        for q in(-1,1): s.line(f'M{nx+q*27},{32+Y} Q{X+q*(48)},{48+Y} {X+q*50},{70+Y}',3.6,4+age*3,m='sub',c=dk,ca=.18+.15*age)
        if hs=='bunlow': s.ell(X*.9,-62+Y,8,8,7,m='add',c=(.55,.06,.03),ca=.95); s.ell(nx+20,31+Y,5,5,9,m='add',c=GOLD,ca=1,g=1)
        # beard goes under the mouth
        my=74+Y*.9; mx=X*1.05; m=o.get('mouth','smile'); hk=dict(c=hc,ca=.95) if hc else dict(c=o.get('beardc',(.95,.80,.58)),ca=.7)
        if o.get('beard'):
            bl=o['beard']; jw=o.get('jaw',0)*14
            for zz,ex,gg in((30,0,11),(44,-17,9)): s.poly(f'M{-94-ex*.3},-2 C-90,34 -76,46 -56,46 C-40,54 -26,56 0,56 C26,56 40,54 56,46 C76,46 90,34 {94+ex*.3},-2 C{108+ex},70 {84+ex},{100+bl*.5+jw} {38+ex*.5},{122+bl+jw+ex} Q4,{150+bl+jw+ex} {-34-ex*.5},{122+bl+jw+ex} C{-84-ex},{100+bl*.5+jw} {-108-ex},70 {-94-ex*.3},-2Z',50,40,z=zz,k=0,gr=(1,gg,13 if ex else 17,mx,90,0,.0022 if ex else -.0012),**hk)
        jaw=0
        if m in('smile','smirk','flat','sad'):
            c={'smile':(-6,14,-6),'smirk':(3,11,-12),'flat':(2,2,2),'sad':(9,-8,9)}[m]; w=o.get('mw',30)
            s.line(f'M{mx-w+4},{my+c[0]-6} Q{mx-8},{my-13+c[1]*.4} {mx},{my-6+c[1]*.4} Q{mx+8},{my-13+c[1]*.4} {mx+w-4},{my+c[2]-6}',6.5,9,m='add',**kw(C.get('lip')))
            s.line(f'M{mx-w*.6},{my+8+c[0]*.3} Q{mx},{my+12+c[1]*.8} {mx+w*.6},{my+8+c[2]*.3}',9,11,m='add',**kw(C.get('lip')))
            s.line(f'M{mx-w},{my+c[0]} Q{mx},{my+c[1]} {mx+w},{my+c[2]}',4,11,m='sub',c=dk,ca=.95)
            if m!='flat' and m!='sad':
                for q,cc in((-1,c[0]),(1,c[2])): s.ell(mx+q*(w+3),my+cc,6,6,6,m='sub',p='smooth',c=dk,ca=.35)
        else:
            tk=o.get('talk',.6); w,h={'o':(15,20),'open':(33,8+26*tk),'grin':(37,24),'talk':(25,3+20*tk),'laugh':(38,36)}[m]
            top=f'{mx},{my-10-h*.15}'; path=f'M{mx-w},{my-8} Q{mx},{my-6-h*.10} {mx+w},{my-8} C{mx+w-2},{my+h} {mx-w+2},{my+h} {mx-w},{my-8}Z' if m!='o' else f'M{mx-w},{my+2} C{mx-w},{my-22} {mx+w},{my-22} {mx+w},{my+2} C{mx+w},{my+26} {mx-w},{my+26} {mx-w},{my+2}Z'
            s.line(path[:-1],7,9,m='add',**kw(C.get('lip'))); s.poly(path,22,8,m='sub',p='lin',c=(.05,.02,.015),ca=.98)
            if m!='o' and h>9: s.poly(f'M{mx-w+5},{my-7} Q{mx},{my-5-h*.1} {mx+w-5},{my-7} L{mx+w-9},{my+2 if m!="grin" else my+8} Q{mx},{my+5 if m!="grin" else my+13} {mx-w+9},{my+2 if m!="grin" else my+8}Z',25,5,m='add',c=(1.55,1.3,.95) if not C else (1.4,1.35,1.25),ca=.95)
            if m in('open','laugh') and h>18: s.ell(mx,my+h*.62,w*.55,h*.28,18,m='add',c=(.55,.2,.12) if not C else rgb('#c8505a'),ca=.8)
        if o.get('must')=='big': 
            for q in(-1,1): s.poly(f'M{mx},{my-24} C{mx+q*16},{my-30} {mx+q*40},{my-20} {mx+q*60},{my-2} Q{mx+q*58},{my+10} {mx+q*46},{my+4} C{mx+q*30},{my-6} {mx+q*12},{my-6} {mx},{my-12}Z',26,9,m='add',gr=(1,7,8,mx,my,60*q,.002),**hk)
        elif o.get('must')=='thin':
            for q in(-1,1): s.line(f'M{mx+q*4},{my-20} C{mx+q*16},{my-24} {mx+q*30},{my-18} {mx+q*43},{my-7}',6.3,12,m='add',c=hc or (.20,.09,.035),ca=.92,gr=(1,3,5,mx,my,60*q,0))
        # hair
        ht=dict(c=hc) if hc else dict(c=o.get('hairc',(.30,.15,.06)),ca=.72)
        if hs in('knot','crop','bunlow'):
            dn=-20 if hs!='crop' else -34
            s.poly(f'M-104,{dn+16} C-116,-110 -64,-150 0,-150 C64,-150 116,-110 104,{dn+16} C98,-40 92,-62 76,-76 Q{X*.8+10},-104 {X*.8},-88 Q{X*.8-10},-104 -76,-76 C-92,-62 -98,-40 -104,{dn+16}Z',34,20,z=62,k=5,gr=(1,8,12,X*.5,-60,0,.0035),**ht)
            if hs=='knot': s.line(f'M{X*-.4-36+o.get("knx",0)},-130 Q{X*-.4+o.get("knx",0)},-118 {X*-.4+36+o.get("knx",0)},-130',8,14,m='add',**kw(C.get('gold')))
        elif hs=='wrap':
            wc=dict(c=C['wrap']) if C.get('wrap') else dict(c=o.get('wrapc',(.90,.66,.42)),ca=.5)
            s.poly('M-110,-46 C-128,-128 -72,-172 2,-172 C76,-172 128,-128 110,-46 C70,-84 -70,-84 -110,-46Z',46,34,z=62,k=0,gr=(1,13,21,-150,-260,62,.0009),**wc)
            s.line('M-108,-50 C-66,-86 66,-86 108,-50',12,16,m='add',gr=(1,4,9,0,0,20,0)); s.ell(66,-130,30,24,40,-24,z=84,gr=(1,7,10,60,-130,50,0),**wc)
        elif hs=='bald': 
            for q in(-1,1): s.poly(f'M{q*100},-6 C{q*112},-50 {q*104},-80 {q*88},-92 C{q*92},-60 {q*88},-30 {q*86},-4Z',18,12,z=50,gr=(1,5,8,0,0,30,0),**ht)
        elif hs=='modern':
            s.poly(f'M-103,-10 C-112,-70 -108,-100 -96,-112 C-84,-168 0,-180 50,-164 C104,-152 118,-96 103,-10 C100,-50 94,-66 80,-84 C30,-72 -40,-78 -78,-92 C-92,-70 -98,-40 -103,-10Z',36,18,z=62,k=5,gr=(1,8,12,-20,-60,-24,.002),**ht)
        if o.get('specs'):
            for q in(-1,1): s.line([(q*42+X+36*math.cos(a/10*math.pi),-12+Y+33*math.sin(a/10*math.pi)) for a in range(21)],4.5,16,m='add',c=(.08,.06,.05),ca=.9)
            s.line(f'M{X-7},{-14+Y} Q{X},{-20+Y} {X+7},{-14+Y}',4,16,m='add',c=(.08,.06,.05),ca=.9)
    s.ro=r0
def ik(sx,sy,hx,hy,u,f,b):
    dx,dy=hx-sx,hy-sy;d=math.hypot(dx,dy) or 1;m=(u+f)*.995
    if d>m: hx=sx+dx*m/d;hy=sy+dy*m/d;dx,dy=hx-sx,hy-sy;d=m
    a=math.acos(cl((u*u+d*d-f*f)/(2*u*d),-1,1));g=math.atan2(dy,dx)+b*a; return sx+u*math.cos(g),sy+u*math.sin(g),hx,hy
# hand at x,y pointing along angle a (deg). kind fist grip open point flat
def hand(s,x,y,sc,a,kind='fist',z=0,flip=1,sk=None):
    K=dict(c=sk) if sk else {}
    with s.at(x,y,sc,a,1,z):
      with s.at(0,0,1,0,1):
        f=flip
        if kind in('fist','grip'):
            s.ell(24,0,34,30,34,z=2,k=6,**K)
            for i in range(4): yy=(-21+i*14)*f; s.cap(20,yy,9.5,46-abs(i-1.3)*2,yy,9.5,1.0,z=26 if kind=='fist' else 44,**K)
            s.cap(8,-24*f,10,38,-33*f,9,1.1,z=30 if kind=='fist' else 46,k=3,**K)
        elif kind=='point':
            s.ell(24,0,32,28,32,z=2,k=6,**K); s.cap(36,-16*f,10,92,-20*f,8,1.1,z=22,k=3,**K)
            for i in range(1,4): yy=(-16+i*14)*f; s.cap(20,yy,9,44,yy,9,1.0,z=24,**K)
            s.cap(10,-22*f,10,40,-2*f,9,1.1,z=34,**K)
        else:
            s.ell(28,0,36,31,26,z=2,k=6,**K); sp={'open':9,'flat':1.5}[kind]
            for i in range(4): an=math.radians((i-1.5)*sp)*f; yy=(-21+i*14)*f; l=[46,54,52,40][i]; s.cap(46,yy,9.5,50+l*math.cos(an),yy+l*math.sin(an),7.5,1,z=8,k=4,**K)
            s.cap(12,-22*f,11,52,(-54 if kind=='open' else -38)*f,8.5,1,z=10,k=4,**K)
def arm(s,sx,sy,hx,hy,b,o,kind='fist',ha=None,flip=1,z=30,sc=1,sk=None,band=True,gold=None,hz=None,sl=None):
    u,f=o; K=dict(c=sk) if sk else {}; ex,ey,hx,hy=ik(sx,sy,hx,hy,u,f,b); a=math.degrees(math.atan2(hy-ey,hx-ex)); hz=z+14 if hz is None else hz
    s.ell(sx,sy,42*sc,40*sc,42*sc,z=z-22,k=12,**(dict(c=sl) if sl else K)); s.cap(sx,sy,36*sc,ex,ey,27*sc,1,z=z-12,z2=z,k=10,**(dict(c=sl) if sl else K)); 
    mx,my=lp(ex,hx,.35),lp(ey,hy,.35); s.cap(ex,ey,27*sc,mx,my,28*sc,1,z=z,z2=lp(z,hz,.35),k=8,**K); s.cap(mx,my,28*sc,hx,hy,18*sc,1,z=lp(z,hz,.35),z2=hz,k=8,**K)
    if band:
        G=dict(c=gold) if gold else {}; bx,by=lp(sx,ex,.52),lp(sy,ey,.52); g=math.atan2(ey-sy,ex-sx)+math.pi/2; w=33*sc; s.cap(bx-math.cos(g)*w,by-math.sin(g)*w,8*sc,bx+math.cos(g)*w,by+math.sin(g)*w,8*sc,1.2,z=z+22*sc,**G)
        bx,by=lp(ex,hx,.86),lp(ey,hy,.86); g=math.radians(a)+math.pi/2; w=20*sc; s.cap(bx-math.cos(g)*w,by-math.sin(g)*w,7*sc,bx+math.cos(g)*w,by+math.sin(g)*w,7*sc,1.2,z=hz+13*sc,**G)
    hand(s,hx,hy,1.12*sc,a if ha is None else ha,kind,hz,flip,sk); return hx,hy,a
def beads(s,pts,r,z,h=1,**o):
    p=flat(pts,14)
    for a,b in p[::1]: s.ell(a,b,r,r,r*1.3*h,z=z,**o)
# torso: bust with waist cloth. o as head plus w(width) L R hand targets [x,y,bend,kind,angle,flip]
def body(s,x,y,sc,o,z=0,draw_head=True,arms=True):
    C=o.get('col') or {}; sk=C.get('skin'); K=dict(c=sk) if sk else {}; w=o.get('w',1); br=S(o.get('t',0)*2.1+x)*2.2; G=dict(c=C['gold']) if C.get('gold') else {}; cloth=dict(c=C['cloth']) if C.get('cloth') else dict(c=o.get('clothc',(.86,.62,.38)),ca=.4)
    r0=s.ro; s.ro=.27
    with s.at(x,y,sc,o.get('lean',0),1,z):
        if o.get('legs',1):
            hh=o.get('skirt',420)
            s.poly(f'M{-104*w},300 C{-150*w},380 {-168*w},480 {-172*w},{300+hh} L{172*w},{300+hh} C{168*w},480 {150*w},380 {104*w},300Z',70,60,z=58,gr=(1,11,34,0,60,0,.00022),**cloth)
        if o.get('shirt'): 
            sh=o['shirt']; s.poly(f'M-52,-46 C{-120*w},-34 {-150*w},-10 {-150*w},50 L{-122*w},340 Q0,372 {122*w},340 L{150*w},50 C{150*w},-10 {120*w},-34 52,-46Z',80,56,z=6,c=sh,gr=(1,3,60,0,-200,8,.0006)); s.line('M0,-20 V330',4,6,m='sub',c=DK,ca=.4)
            for yy in(50,130,210,290): s.ell(8,yy,7,7,8,m='add',c=(1,.95,.85))
        else:
            s.poly(f'M-46,-56 C{-100*w},-44 {-150*w},-26 {-152*w},40 C{-150*w},120 {-118*w},180 {-108*w},{min(300,o.get('tb',470)-20)} L{-100*w},{o.get('tb',470)} L{100*w},{o.get('tb',470)} L{108*w},{min(300,o.get('tb',470)-20)} C{118*w},180 {150*w},120 {152*w},40 C{150*w},-26 {100*w},-44 46,-56Z',112,128,z=6,**K)
            for q in(-1,1): s.ell(q*62*w,66+br,66*w,52,26,q*10,m='add',p='smooth'); s.line(f'M{q*16},{104+br} Q{q*64*w},{128+br} {q*116*w},{96+br}',5,5,m='sub',p='smooth',c=DK,ca=.18)
            s.line('M0,30 V96',5,6,m='sub',p='smooth',c=DK,ca=.2); s.line(f"M0,140 V{232 if not o.get('tb') else 180}",5,4,m='sub',p='smooth',c=DK,ca=.15); s.ell(0,262,8,11,9,m='sub',c=DK,ca=.6) if not o.get('tb') else None; s.ell(0,240,70,60,o.get('belly',10),m='add',p='smooth') if not o.get('tb') else None
            for q in(-1,1): s.line(f'M{q*12},-24 Q{q*60},-20 {q*110*w},-32',7,8,m='add',p='smooth')
        if o.get('legs',1) and not o.get('shirt'):
            s.line(f'M{-112*w},318 Q0,350 {112*w},318',24,22,z=112,gr=(1,5,12,0,0,86,0),**cloth); s.poly(f'M-30,330 Q0,344 30,330 L44,{300+hh*.8} Q0,{320+hh*.8} -36,{300+hh*.8}Z',22,16,m='add',gr=(1,7,15,0,0,0,0),**({k:v for k,v in cloth.items()}))
            s.ell(0,334,19,17,40,z=122,**G)
        if o.get('saree'): s.poly(f'M{-150*w},-20 C{-120*w},-52 -80,-60 -52,-50 C20,40 {130*w},150 {150*w},330 L{-120*w},372 C{-130*w},180 {-150*w},80 {-150*w},-20Z',96,60,z=8,c=o['saree'],gr=(1,7,26,-150,-60,42,.0003))
        if o.get('shawl'):
            for q in(-1,1): s.poly(f'M{q*50},-58 C{q*100},-54 {q*158*w},-30 {q*162*w},50 L{q*140*w},420 L{q*18},420 C{q*36},200 {q*66},60 {q*50},-58Z',112,60,z=10,c=o['shawl'],ca=.7,gr=(1,8,28,0,0,q*6,0))
        if o.get('neck',1) and not o.get('shirt'): beads(s,f'M-56,-34 Q0,{70+br} 56,-34',7.5,72,**G)
        s.cap(0,-70,40,0,-24,46,1,z=26,k=14,**K)
        if draw_head:
            hx,hy=o.get('hd',(0,0)); head(s,hx,-196+hy+br*.4,o.get('hs',1.24),o,z=o.get('hz',34))
        if o.get('tool'): o['tool'](s)
        if arms:
            for q,k in((-1,'L'),(1,'R')):
                a=o.get(k)
                if a: hx,hy,b=a[:3]; arm(s,q*130*w,8,hx,hy,b,o.get('al',(150,150)),a[3] if len(a)>3 else 'fist',a[4] if len(a)>4 else None,a[5] if len(a)>5 else 1,z=a[6] if len(a)>6 else 44,sk=sk,gold=C.get('gold'),band=not o.get('shirt') and o.get('band',1),sl=o.get('shirt'))
    s.ro=r0
DUGGI=dict(hair='wrap',beard=36,must='big',age=1,w=1.08,bw=13,brow=.7)
BALA=dict(hair='knot',must='thin',w=.94)
mix=lambda a,**b:{**a,**b}
