from b import *
pi=math.pi
def paperm(t,r=.85): return mat('P'+t,tex=t,rough=r)
def cup(x,y): cyl(x,y,.35,.42,.7,mat('cup',(.55,.5,.42),.3),bv=.03); cyl(x,y,.69,.36,.02,mat('tea',(.22,.07,.02),.1))
def s01():
    reset(); table(); sheet(0,0,.01,2.85,4.03,paperm('letter'),.10,.10); lamp(-3.0,2.3,-.45,p=1500); pen(1.95,-1.0,.10,2.0); files(3.6,3.2,6,.2,3); cup(3.0,.7); area(5,-5,5,(0,0,0),160); cam(.25,-5.7,6.6,(.05,.35,0),46,4)
def s02():
    reset(); table(); files(-2.9,2.6,9,.08,1); files(2.9,3.0,12,-.1,2); files(0,4.6,7,.02,5); files(-3.1,-1.2,3,.3,8); box(0,1.35,.45,3.7,.16,.82,mat('pl',(.05,.03,.02),.3),bv=.03,rx=-.18); sheet(0,1.255,.45,3.5,.79,paperm('plate',.4),0,.0,rx=pi/2-.18); sheet(.1,-1.0,.01,2.1,2.97,paperm('letter'),-.16,.10,3); stamp(2.1,-.4,.0,.5); lamp(-1.9,2.0,-1.1,p=1500,h=4.2); area(4,-6,5,(0,0,1),260); cam(.2,-7.4,4.1,(0,.7,.75),44,5)
def s03a(b=0):
    reset(); table(); sheet(0,0,.01,2.85,4.03,paperm('stamped' if b else 'letter'),.06,.05); lamp(-2.9,2.0,-.5,p=1500); area(5,-5,5,(0,0,0),180)
    if b: stamp(1.7,.75,.02,.6)
    else: stamp(.18,-.85,1.15,.19)
    cam(.35,-5.3,4.3,(.1,-.45,.25),46,4)
def s03b(): s03a(1)
def s04a():
    reset(); box(0,0,-.2,30,30,.4,mat('mud',(.30,.10,.045),.95,bump=5),bv=0); box(0,4,.02,5.6,40,.08,mat('tar',(.045,.045,.05),.75,bump=22),bv=.03); w=mat('wh',(.7,.68,.6),.7)
    for y in (-3.4,3.0,6.2,9.4): box(0,y,.065,.22,1.7,.01,w,bv=0)
    sph(.15,-.2,.05,1.55,mat('hole',(.16,.075,.04),.9,bump=6),(1.05,.8,.02)); sph(.15,-.2,.075,1.3,mat('wat',(.05,.06,.07),.02,.0),(1.0,.75,.028)); g=random.Random(5)
    for i in range(70): a=g.uniform(0,2*pi); r=g.uniform(1.2,2.0); sph(.15+r*math.cos(a)*1.05,-.2+r*math.sin(a)*.8,.08,g.uniform(.03,.11),mat('st%d'%i,(.10,.07,.06),.9))
    for q in (-1,1):
        for i in range(8): cyl(q*4.2+g.uniform(-.6,.6),-2+i*2.6,.6,.05,1.2,mat('p%d%d'%(q,i),(.2,.12,.06),.8))
    spot(-5,3,7,(0,0,0),9000,size=75,soft=.5); area(4,8,5,(0,0,0),1600,(.4,.6,1),4); cam(.5,-7.0,4.4,(.1,.6,0),44,6)
def s04b():
    reset(); box(0,3.2,3,20,.4,14,mat('wall',(.30,.13,.07),.9,bump=4),bv=0); box(0,0,-.2,20,12,.4,mat('fl',(.16,.12,.10),.4,bump=6),bv=0); br=mat('brass',(.62,.38,.12),.22,1); cyl(0,2.3,3.4,.2,1.8,br,rx=pi/2,bv=.02); cyl(0,2.9,3.4,.42,.1,br,rx=pi/2); cyl(0,1.35,3.4,.27,.5,br,rx=pi/2,bv=.04); cyl(0,1.35,3.8,.09,.5,br); box(0,1.35,4.07,1.0,.16,.12,br,.3,.05); cyl(0,1.15,3.02,.17,.6,br,bv=.03); w=mat('wd',(.75,.88,1),.02,trans=1); sph(0,1.15,2.45,.11,w,(1,1,1.35)); pot=mat('cop',(.62,.24,.11),.28,1); sph(0,1.1,.75,1.0,pot,(1,1,.75)); cyl(0,1.1,1.5,.5,.4,pot,r2=.62); cyl(0,1.1,1.72,.6,.02,mat('dk',(.01,.01,.01),.6)); spot(-3.4,-3,7,(0,1.2,2.6),2600,size=46,soft=.3); area(4,-3,3,(0,1,2),260); cam(.5,-6.6,3.4,(0,1.2,2.45),44,4)
def s04c():
    reset(); table(); box(0,0,.06,3.7,2.35,.1,mat('bk',(.35,.2,.1),.8),.14,.02); sheet(0,0,.115,3.66,2.32,paperm('ration'),.14,.02); g=random.Random(3); m=mat('rice',(.80,.74,.60),.5); bpy.ops.mesh.primitive_uv_sphere_add(radius=.045,segments=10,ring_count=6); base=bpy.context.object; base.scale=(1,1,2.6); base.data.materials.append(m)
    for i in range(900):
        a=g.uniform(0,2*pi); r=abs(g.gauss(0,.62)); o=base.copy(); bpy.context.collection.objects.link(o); o.location=(1.5+r*math.cos(a),2.0+r*math.sin(a),.05+max(0,.75-r*.75)*g.uniform(.3,1)); o.rotation_euler=(g.uniform(0,3),g.uniform(0,3),g.uniform(0,3))
    lamp(-3,2.2,-.4,p=1500); area(5,-5,5,(0,0,0),180); cam(.3,-5.0,5.6,(.05,.35,.1),46,4)
def env(op=0):
    k=mat('kraft',(.50,.31,.15),.85,bump=40); box(0,0,.05,3.9,2.7,.08,k,0,.02); k2=mat('k2',(.58,.37,.19),.85,bump=40)
    def tri(P,z,m,h=.0):
        me=D.meshes.new('t'); me.from_pydata([(a,b,z+c) for a,b,c in P],[],[tuple(range(len(P)))]); o=D.objects.new('t',me); bpy.context.collection.objects.link(o); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02; add(o,m)
    tri([(-1.95,-1.35,0),(1.95,-1.35,0),(.12,.1,0),(-.12,.1,0)],.105,k)
    if not op: tri([(-1.95,1.35,0),(1.95,1.35,0),(.15,-.28,0),(-.15,-.28,0)],.14,k2)
    else: tri([(-1.95,1.35,0),(1.95,1.35,0),(.15,2.55,1.0),(-.15,2.55,1.0)],.14,k2); sheet(0,.7,.13,3.4,2.2,paperm('blank'),0,.05); point(0,1.0,.55,38,(1,.75,.4),.3)
    wx=mat('wax',(.42,.012,.015),.22)
    if not op:
        cyl(0,-.12,.2,.52,.16,wx,bv=.06); g=random.Random(2)
        for i in range(9): sph(.5*math.cos(i*.7),-.12+.5*math.sin(i*.7),.17,.13+.05*g.random(),wx,(1,1,.55))
        txt('1',0,-.12,.29,.62,wx,ext=.03)
    else:
        for q in (-1,1): cyl(q*.75,-1.9+.2*q,.09,.42,.15,wx,bv=.05,v=9)
def s05(): reset(); table(); env(); spot(-2.4,1.4,6,(0,0,0),1900,size=38,soft=.25); area(5,-5,4,(0,0,0),110); cam(.2,-4.7,5.6,(0,.1,.1),46,3.5)
def s15(): reset(); table(); env(1); spot(-2.4,1.4,6,(0,0,0),900,size=40,soft=.25); area(5,-5,4,(0,0,0),130); cam(.2,-5.4,4.6,(0,.45,.3),44,4)
def king(x,y,m,s=1):
    for z,r,h,r2 in [(.12,.72,.24,.70),(.32,.62,.18,.50),(.5,.5,.1,.5),(1.35,.44,1.6,.24),(2.2,.42,.10,.42),(2.32,.33,.12,.33),(2.72,.27,.7,.42),(3.12,.44,.10,.44),(3.24,.36,.16,.2)]: cyl(x,y,z*s,r*s,h*s,m,r2=r2*s,bv=.03*s)
    box(x,y,3.62*s,.11*s,.11*s,.62*s,m,0,.02); box(x,y,3.68*s,.40*s,.11*s,.11*s,m,0,.02)
def s06():
    reset(); a,b=mat('q1',(.50,.40,.27),.16),mat('q2',(.035,.02,.014),.14)
    for i in range(-6,7):
        for j in range(-6,9): box(i*1.35,j*1.35,-.1,1.35,1.35,.2,a if (i+j)%2 else b,0,.012)
    king(-1.25,.1,mat('g',(.80,.50,.14),.22,1)); king(1.25,.1,mat('r',(.45,.02,.02),.2,.1)); spot(-4,-3,7,(-.8,0,1.5),2600,(1,.75,.45),42,.3); spot(5,-2,6,(1,0,1.6),1900,(1,.35,.28),42,.3); area(0,7,5,(0,0,2),700,(.4,.6,1),4); cam(.0,-9.2,3.2,(0,0,1.95),44,4.5)
def s07a(): reset(); table(); box(0,.35,1.42,2.95,.12,2.95,mat('cb',(.12,.03,.02),.5),0,.03,rx=-.22); sheet(0,.27,1.42,2.75,2.75,paperm('cal'),0,0,rx=pi/2-.22); cyl(0,.05,2.95,.05,2.4,mat('ch',(.7,.7,.72),.15,1),ry=pi/2); lamp(-3,.2,-.7,p=1700,h=4.4); files(3.1,2.4,8,.1,4); files(-2.9,3.4,6,.1,9); area(4,-6,4,(0,0,1),230); cam(.35,-6.6,2.9,(0,.2,1.45),46,3.5)
def s07b(): reset(); table(); box(0,0,.03,4.3,4.3,.05,mat('nw',(.7,.67,.6),.9),.07,.01); sheet(0,0,.06,4.3,4.3,paperm('news'),.07,.05); lamp(-3.4,2.5,-.5,p=1700); cup(2.9,2.6); area(5,-5,5,(0,0,0),220); cam(.15,-6.5,7.7,(0,.55,0),44,4)
def s08():
    reset(); box(0,0,-.5,60,60,.1,mat('sea',(.012,.035,.055),.16,bump=1.2),bv=0); g=json.load(open(ROOT+'ka.json')); dk=mat('land',(.10,.115,.12),.75,bump=3); gd=mat('gold',(.95,.55,.12),.35,.3,em=.10); c0=(75.0,13.1)
    for f in g['features']:
        n=f['properties']['district']; hot=n in('Udupi','Dakshina Kannada'); G=f['geometry']; Ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for P in Ps:
            r=P[0]
            if len(r)<8: continue
            c=D.curves.new('d','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.42 if hot else .13; c.bevel_depth=.012; s=c.splines.new('POLY'); s.points.add(len(r)-1)
            for q,p in zip(s.points,r): q.co=((p[0]-c0[0])*2.6*.97,(p[1]-c0[1])*2.6,0,1)
            s.use_cyclic_u=True; o=D.objects.new('d',c); bpy.context.collection.objects.link(o); o.location.z=.42 if hot else 0; o.scale=(.985,.985,1) if 0 else (1,1,1); add(o,gd if hot else dk)
    spot(-6,-3,9,(0,0,0),4200,(1,.75,.45),62,.4); area(8,6,8,(1,0,0),900,(.4,.6,1),5); cam(-1.6,-7.6,10.2,(.55,.35,0),38,9)
def door(night=0,leaf=0):
    reset(); lt=mat('lat',(.36,.13,.07),.95,bump=5); g=random.Random(3); T=[mat('l%d'%i,(.34*k,.125*k,.065*k),.95,bump=6) for i,k in enumerate((.7,.85,1,1.15))]
    for j in range(16):
        for i in range(-9,10):
            x=i*1.02+(j%2)*.5; z=.3+j*.52
            if abs(x)<1.75 and z<5.0: continue
            box(x,3,z,.98,.6,.48,g.choice(T),0,.03)
    for q in (-1,1): box(q*1.42,2.9,2.45,.26,.75,4.9,wood((.07,.028,.012),(.17,.075,.03),.4),0,.03)
    box(0,2.9,5.0,3.1,.75,.28,wood((.07,.028,.012),(.17,.075,.03),.4),0,.03); dw=wood((.10,.04,.016),(.24,.10,.04),.4); box(-1.9,1.75,2.4,.12,1.4*1.0+.9,4.7,dw,.35,.02)
    box(0,2.55,5.95,3.7,.12,.86,mat('pl',(.05,.03,.02),.3),0,.03); sheet(0,2.47,5.95,3.5,.79,paperm('plate',.4),0,0,rx=pi/2)
    box(0,1,-.2,30,12,.4,mat('fl',(.13,.075,.055),.10 if night else .5,bump=2.5),bv=0); box(0,2.0,.06,4.2,1.3,.26,mat('step',(.20,.19,.18),.5,bump=8),0,.04)
    box(0,8,2.5,9,.2,6,mat('iw',(.62,.45,.24),.9),bv=0); box(0,5.9,.95,2.6,1.2,.1,dw,0,.02)
    for q in (-1.1,1.1): box(q,5.9,.45,.12,1,.9,dw,0,.01)
    files(.65,6.0,5,.1,2,1.0,.8,.9); sheet(-.45,5.6,1.02,.9,1.2,paperm('letter'),.1,.05,rx=.0); point(0,5.6,3.9,520,(1,.70,.36),.3)
    cyl(0,5.6,4.4,.35,.3,mat('sh',(.02,.10,.06),.3),r2=.1); area(-5,-6,7,(0,2,2),420 if night else 700,(.32,.5,1) if night else (.55,.7,1),4); return g
def umb(x,y):
    b=mat('um',(.012,.012,.016),.55); cyl(x,y,1.15,.20,2.0,b,ry=.16,r2=.06); cyl(x+.17,y,2.35,.035,.8,mat('w',(.3,.13,.05),.3),ry=.16); cyl(x-.18,y,.12,.015,.3,b,ry=.16)
def slip(x,y,rz=0):
    s=mat('sl',(.12,.035,.02),.5); t=mat('sv',(.30,.05,.05),.4)
    for q in (-.24,.24):
        sph(x+q,y,.24,.36,s,(.48,1.05,.12)); bpy.ops.mesh.primitive_torus_add(location=(x+q,y+.10,.19),major_radius=.155,minor_radius=.025,rotation=(pi/2,0,0)); add(bpy.context.object,t)
def s09(): door(); umb(1.25,1.72); slip(.35,1.75); spot(4,-6,7,(.6,1.8,1),1500,(1,.8,.55),40,.5); cam(.5,-8.6,3.0,(.05,2.2,2.55),44,6)
def s10(): reset(); table(); sheet(0,0,.01,2.85,4.03,paperm('letter'),.0,.06); pen(1.15,-1.15,.10,2.45); lamp(-2.8,2.2,-.4,p=1300); area(5,-4,4,(0,0,0),200); cam(-.05,-4.3,3.7,(-.05,.32,0),46,3)
def s11(): reset(); table(); sheet(-1.32,.2,.01,2.35,3.3,paperm('reply_t'),.09,.07,1); sheet(1.32,.1,.01,2.35,3.3,paperm('reply_k'),-.08,.07,5); stamp(0,-2.0,0,.1); lamp(-3.4,2.6,-.4,p=1700); lamp(3.6,2.6,pi+.4,p=700); area(4,-6,5,(0,0,0),200); cam(0,-7.6,8.6,(0,-.05,0),42,5)
def s12a():
    reset(); table()
    for i,(x,y,n,s) in enumerate([(-2.6,2.2,26,1),(0,3.0,33,2),(2.6,2.3,24,3),(-4.6,4.4,36,4),(4.7,4.6,34,5),(1.4,5.6,44,6),(-1.6,5.6,42,7),(-2.9,-.6,8,8),(3.0,-.5,6,9)]): files(x,y,n,random.Random(i).uniform(-.15,.15),s)
    sheet(0,-.7,.01,1.9,2.7,paperm('letter'),.12,.10,3); lamp(-1.2,-.1,-.2,p=1200,h=3.0); area(4,-7,8,(0,2,4),1000,(.4,.6,1),4); spot(-6,-5,9,(0,2,4),2600,(1,.72,.42),50,.5); cam(.2,-9.6,2.6,(.05,1.2,3.0),36,7)
def s12b(): reset(); table(); files(-3.2,2.6,9,.1,1); files(3.2,3.0,12,-.1,2); sheet(0,0,.01,2.85,4.03,paperm('tuka'),-.07,.10,6); stamp(2.0,-1.0,0,.7); lamp(-2.9,1.9,-.4,p=2200); area(5,-5,5,(0,0,0),180); cam(.3,-5.6,6.4,(.05,.3,0),46,4)
def grid(n):
    reset(); box(0,0,-.2,60,60,.4,mat('fl',(.05,.045,.05),.3,bump=2),bv=0); w=wood(); br=mat('br',(.55,.33,.1),.3,1); dk=mat('dk',(.02,.1,.06),.3); pp=mat('pp2',(.8,.76,.66),.9); bl=mat('bu',(1,.72,.4),em=30); ch=mat('chr',(.10,.05,.03),.5); O=[(c,r) for r in range(5) for c in range(4)]
    for i,(c,r) in enumerate(O):
        x,y=(c-1.5)*2.3,r*2.7-3.2; box(x,y,.82,1.6,.95,.08,w,0,.02)
        for a in (-.7,.7): box(x+a,y,.4,.07,.8,.8,w,0,.01)
        box(x+.1,y-.08,.875,.42,.58,.012,pp,.12,0); box(x,y+.95,.62,.62,.55,.07,ch,0,.02); box(x,y+1.2,1.05,.62,.07,.8,ch,0,.02); cyl(x-.55,y+.2,.9,.14,.05,br); cyl(x-.55,y+.2,1.2,.018,.65,br); cyl(x-.4,y+.15,1.5,.2,.18,dk,r2=.07)
        if i<n: o=sph(x-.4,y+.15,1.42,.075,bl); o.visible_shadow=False; spot(x-.4,y+.15,1.36,(x,y-.05,.8),95,(1,.72,.4),140,.06)
    area(0,10,9,(0,0,0),620,(.35,.52,1),6); cam(0,-10.4,8.8,(0,.9,.4),42,9)
def s13a(): grid(4)
def s13b(): grid(20)
def s14():
    reset(); table(); g=mat('coin',(.80,.52,.16),.24,1); s=mat('sil',(.62,.60,.58),.25,1); R=random.Random(4)
    for x,y,n,m in [(-1.7,.6,9,s),(-.6,1.0,16,g),(.55,1.0,24,g),(1.7,.7,34,g),(-.05,-.2,6,s),(1.05,-.15,12,g)]:
        for i in range(n): cyl(x+R.uniform(-.03,.03),y+R.uniform(-.03,.03),.05+i*.095,.5,.085,m,bv=.015)
    for i in range(9): cyl(R.uniform(-2.2,2),R.uniform(-1.9,-1),.05,.5,.085,R.choice([g,s]),bv=.015)
    lamp(-3.2,2.4,-.45,p=1600,h=4.4); area(4,-5,4,(0,0,1),320); cam(.3,-6.6,4.6,(.05,.35,1.05),46,4)
def block(x,y,z,c,m,gm,rz=0,s=1.0,rx=0): box(x,y,z+s/2,s,s,s,m,rz,.05*s); txt(c,x+math.sin(rz)*s*.505,y-math.cos(rz)*s*.505,z+s*.5,s*.62,gm,KN,.03,rx=pi/2,rz=rz)
def s16():
    reset(); table(); w=wood((.22,.10,.035),(.45,.24,.09),.35,1.6); g=mat('in',(.75,.05,.03),.35); L='ಅಆಇಈಕತನಮಯರಲಸ'; P=[(-1.35,.3,0,.12),(-.0,.2,0,-.06),(1.35,.35,0,.1),(-.72,.35,1.2,-.1),(.70,.3,1.2,.08),(0,.35,2.4,.03),(-2.2,2.4,0,.2),(2.3,2.5,0,-.2),(0.2,2.6,0,.1),(-1.8,-1.7,0,.5),(1.75,-1.6,0,-.45)]
    for c,(x,y,z,r) in zip(L,P): block(x,y,z,c,w,g,r,1.2)
    lamp(-3.4,.6,-.6,p=1500,h=4.8); area(4,-6,4,(0,0,1),420); cam(.3,-7.4,3.3,(0,.2,1.6),44,4)
def s17():
    reset(); table(); w=wood((.055,.02,.009),(.15,.06,.022),.42,1.3); br=mat('br',(.42,.26,.09),.35,1); box(0,0,.75,4.4,2.1,1.5,w,.12,.05); box(0,0,1.66,4.55,2.25,.34,w,.12,.08)
    for q in (-1.4,1.4): box(q*.99,q*.12,.95,.22,2.32,1.86,br,.12,.02)
    box(.13,-1.13,1.4,.62,.12,.75,br,.12,.03); cyl(.14,-1.22,1.12,.24,.16,br,rx=pi/2,rz=.12); spot(-3.5,-5,7,(0,0,.9),4200,size=36,soft=.2); area(5,4,4,(0,0,1),700); cam(.4,-7.6,4.3,(0,0,.95),44,4)
def fan(cold=0):
    reset(); table(wood((.035,.018,.010),(.11,.055,.026),.5)); m=mat('leaf',tex='leaf',rough=.55); e=mat('le',(.36,.19,.07),.7,bump=20)
    for i in range(9): y=2.5-i*.80; a=.10+.05*math.sin(i*2.1); x=.25*math.sin(i*1.7); box(x,y,.03+.012*i,7.9,1.22,.03,e,a,.006); sheet(x,y,.05+.012*i,7.9,1.21,m,a,.09,i)
    if cold: area(4,3,5,(0,0,0),190,(.4,.6,1),2); spot(-5,3,5,(-1,-1,0),240,(1,.7,.4),30,.3)
    else: spot(-4.5,3.4,5,(0,0,0),3000,(1,.72,.38),62,.25); area(5,-4,4,(0,0,0),160)
    cam(.4,-5.0,5.0,(.1,-.35,0),46,3.2)
def s18(): fan()
def s21(): fan(1)
def s19():
    reset(); table(wood((.035,.018,.010),(.11,.055,.026),.5)); m=mat('leaf',tex='leaf',rough=.55); e=mat('le',(.36,.19,.07),.7,bump=20); leafs(.4,-.2,0,8,.10,1.25,3); br=mat('br',(.60,.37,.12),.25,1); st=mat('ir',(.32,.31,.30),.3,1); a=.95; cyl(1.15,-.75,.95,.05,2.4,st,ry=.95,rz=-.7,r2=.05); cyl(.28,-.03,.555,.05,.0001,st) if 0 else None
    cyl(-1.5,2.0,.12,.75,.2,br,bv=.05); cyl(-1.5,2.0,.9,.09,1.5,br); cyl(-1.5,2.0,1.72,.28,.22,br,r2=.72,bv=.02); cyl(-1.5,2.0,1.81,.6,.02,mat('oil',(.35,.2,.03),.05)); sph(-1.2,1.55,2.13,.13,mat('fl',(1,.48,.10),em=7),(.8,.8,2.0)).visible_shadow=False; point(-1.2,1.5,2.25,430,(1,.60,.24),.1); area(5,-4,4,(0,0,0),130); cam(.3,-5.6,4.3,(.05,.35,.55),44,3.5)
def s20():
    reset(); table(mat('tr',(.05,.05,.055),.4,.6)); m=mat('ld',(.30,.30,.32),.32,1); k=mat('ink',(.62,.05,.03),.25); L='ಅಆಇಈಉಊಎಏಒಓಕಗಚಜಟಡತದನಪಬಮಯರಲವಶಸಹಳ'; i=0; g=random.Random(1)
    for r in range(8):
        for c in range(6): x,y=(c-2.5)*1.02,(3.4-r)*1.02; box(x,y,.5,.97,.97,1.0+g.uniform(-.03,.05),m,0,.03); txt(L[(i*7)%len(L)],x,y,1.04,.62,k,KN,.05); i+=1
    cyl(.4,1.7,1.75,.55,6.6,mat('rl',(.02,.016,.016),.12),ry=pi/2,bv=.04); spot(-5,1,8,(0,0,0),6500,(1,.75,.45),55,.5); area(5,-5,7,(0,0,0),1100,(.6,.75,1),5); cam(.4,-5.6,6.6,(.1,-.1,1),44,4)
def s22(): door(1); leafs(.75,.35,.02,7,.18,.42,3); cam(-.1,-7.6,2.7,(0,2.6,2.55),44,6,(0,3,2.4))
def s23(): door(1); leafs(.55,.10,.02,8,.20,.50,3); spot(-3,-5,5,(.5,.1,.1),420,(.45,.62,1),26,.4); cam(.75,-4.3,3.0,(.4,.9,.75),40,3.2,(.55,.0,.2))
def s24():
    reset(); table(); br=mat('br',(.62,.39,.13),.24,1); cyl(0,.4,.12,1.0,.24,br,bv=.05); cyl(0,.4,2.4,.10,4.6,br); sph(0,.4,4.75,.2,br); cyl(0,.4,4.35,.055,3.0,br,ry=pi/2)
    for q in (-1,1):
        x=q*1.45; 
        for a in range(3): t=a*2.094+.5; bx,by=x+.8*math.cos(t),.4+.8*math.sin(t); v=Vector((bx-q*1.45,by-.4,1.7-4.3)); o=cyl((bx+q*1.45)/2,(by+.4)/2,3.0,.014,v.length,br); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
        cyl(x,.4,1.62,.55,.12,br,r2=.92,bv=.02)
    block(-1.45,.4,1.68,'ಅ',wood((.22,.10,.035),(.45,.24,.09),.35,1.6),mat('in',(.75,.05,.03),.35),.1,.95); leafs(1.45,.4,1.70,9,.5,.25,2)
    spot(-4,-4,8,(0,.4,2.4),2600,size=44,soft=.3); area(5,4,5,(0,0,2),500); cam(.1,-10.4,3.7,(0,.4,2.7),46,5)
def s25(): reset(); table(); sheet(0,0,.01,2.85,4.03,paperm('blank'),.05,.10,4); pen(.55,.25,.10,2.4); lamp(-3.0,2.2,-.45,p=1500); cup(2.7,2.0); area(5,-5,5,(0,0,0),180); cam(.2,-5.2,5.6,(.05,.3,0),46,3.6)
def s26():
    reset(); table(); g=random.Random(8); M=[paperm(f'c{i}') for i in range(6)]
    for i in range(120): r=abs(g.gauss(0,2.2)); a=g.uniform(0,6.28); x,y=r*math.cos(a),r*math.sin(a)+.4; z=.03+max(0,2.3-r*.62)*g.uniform(.55,1)*(i/120)**.5; sheet(x,y,z,1.5,2.12,g.choice(M),g.uniform(-.9,.9),.35,i,g.uniform(-.22,.22),g.uniform(-.22,.22),12)
    for i in range(12): sheet(g.uniform(-2.6,2.6),g.uniform(0,3),g.uniform(3.0,6.0),1.3,1.84,g.choice(M),g.uniform(-1,1),.5,i+200,g.uniform(.3,1.1),g.uniform(-.5,.5),12)
    spot(-5,-3,9,(0,.4,1.4),4200,size=52,soft=.4); area(5,5,6,(0,0,1),700); cam(.2,-7.6,5.4,(0,.5,1.7),42,6)
R={n[1:]:f for n,f in list(globals().items()) if n[0]=='s' and n[1:3].isdigit()}
if __name__=='__main__':
    import time
    sc=int(sys.argv[1]); smp=int(sys.argv[2]); L=sys.argv[3:] or sorted(R)
    for n in L:
        t=time.time()
        try: R[n](); bpy.context.scene.render.threads=int(__import__('os').environ.get('TH','2')); render(n,scale=sc,samples=smp,depth=sc>40); print('DONE',n,round(time.time()-t),flush=True)
        except Exception as e: import traceback; print('ERR',n,traceback.format_exc()[-400:],flush=True)
