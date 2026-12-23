# All scenes. Each returns (stage, light options). Start times follow the spoken words in words.json.
from props import *
END=98.9; TW=dict(col=None)
def wall(s,h=30,**k): s.rect(-300,-300,1680,2520,h,10,**k)
def stage(c=None,ro=1): s=Stage(base=c or (.86,.50,.215),SS=SSF[0]); s.ro=ro; s.cam=(1,0,0); return s
SSF=[1.5]
def cam(s,cx=540,cy=960,z=1,r=0): s.push(540,960,z,r); s.push(-cx,-cy); s.cam=(z,cx-540/z,cy-960/z)
def L_(t,a0=-.60,**k): return dict(light=(a0,-.62,.66),**k)
def out(s,**k):  # effects and lamps follow the camera too
    z,tx,ty=s.cam; k.setdefault('tex',s.cam); f=lambda x,y:((x-tx)*z,(y-ty)*z)
    s.post=[(p[0],*f(p[1],p[2]),*p[3:]) if p[0] in('chips','dust','flame','glow','glory','embers') else p for p in s.post]
    if 'pts' in k: k['pts']=[(*f(p[0],p[1]),*p[2:]) for p in k['pts']]
    return s,k
def hits_chips(s,x,y,t,hits,n=9,d=-1,c=None):
    for i,h in enumerate(hits):
        if 0<=t-h<.95: s.post.append(('chips',x,y,t-h,n,d,i+int(x),c)); s.post.append(('dust',x,y,t-h,1.1,i))
def jolt(t,hits,a=5): 
    u=since(t,hits); return (S(u*70)*a*math.exp(-u*11),S(u*83+1)*a*math.exp(-u*11)) if u<.6 else (0,0)
blink=lambda t,p=3.1,o=0:max(0,1-abs(((t+o)%p)-.1)/.09)
def B(o,t,**k): o=mix(o,t=t,**k); b=blink(t,3.1,o.get('bo',o.get('w',1)*7)); o['lid']=max(o.get('lid',.2),b*1.0); return o
def talk(t,W=None): return .25+.75*abs(S(t*9.5))*abs(S(t*4.1+1))
def frame(s,t=0,low=1620,top=0,el=False):
    band(s,low,40,z=34); petals(s,-40,1120,low+44,h=84,w=92,z=36); band(s,low+140,46,z=40); beadrow(s,low+164,13,z=66)
    if el:
        for i in range(5): elephant(s,-120+i*290+(t*26)%290,low+300,.62,w=t*3.4+i,z=30)
    else: petals(s,-40,1120,low+290,h=-86,w=108,z=40,sh=30)
    if top: band(s,top-60,40,z=34); petals(s,-40,1120,top-18,h=60,w=74,z=34); band(s,top-130,60,z=44)
# ---------------- 0 opener
H0=[.10,.62,1.42,2.15,2.92,3.6,4.4,5.02,5.6]
def patch(s,x0,y0,x1,y1,h=30):  # one big smooth block, so no joint runs through the letters
    s.rect(x0,y0,x1-x0,y1-y0,h,1,m='over'); s.line([(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],5,9,m='sub',p='smooth',c=DK,ca=.35)
def names(s,t,hot,x0=104,Y=(520,672,824),z=134,ks=(1,1,1)):
    for i,(n,y) in enumerate(zip(('ACHARYA','ACHARI','ACHAR'),Y)):
        w=[842,700,590][i]*z/134; h=hot[i]; s.gold(n,x0+w/2,y,z*1.0,k=ks[i],w=w,c=tuple(v*(1+.55*h) for v in GOLD),g=.55+h)
def opener(t,u):
    s=stage(); j=jolt(t,H0,5); z=1.0+.035*u/6; cam(s,540+j[0],960+j[1],z); wall(s); blocks(s,-100,30,1180,1700,bh=228,bw=560,seed=5); frame(s,t,low=1590)
    hot=[max(0,1-abs(t-a-.35)/.6) for a in(0.05,1.4,2.9)]; q=1+.03*S(u*9)*(sg(t,5.3,.1)-sg(t,5.9,.2)); patch(s,40,282,1040,905); s.gold('ONE NAME?',540,352,140*q,w=850*q,c=PALE,g=.1); names(s,t,hot)
    sw=swing(t,H0,-58); X,Y=850,1255
    def tool(s): chisel(s,-352,-372,51,z=120,l=205,sc=1.05); mallet(s,-92,-2,233+sw,z=120,l=205)
    lk=(-.9,-.5) if t<4.2 else (0,.05); body(s,X,Y,1.0,B(DUGGI,t,look=lk,mouth='flat' if t<4.3 else 'smirk',brow=.75 if t<4.3 else (.2,.7),by=0 if t<4.3 else (.9,0),L=(-262,-250,1,'grip',-60,1,96),R=(-92,-2,-1,'grip',-150,1,104),tool=tool,skirt=560),z=30)
    body(s,205,1345,.86,B(BALA,t,look=(.75,-.7) if t<3.9 else (.4,-.1),mouth='o' if since(t,H0)<.18 and t<4 else 'grin' if t>3.9 else 'smile',by=.7,brow=-.03,L=(-120,240,1),R=(120,250,-1),skirt=560,hd=(0,-4*S(t*6))),z=34)
    hits_chips(s,480,870,t,H0); s.post.append(('motes',t,.8)); return out(s)
# ---------------- 1 pull back to the temple wall
def pull(t,u):
    s=stage(); k=io(sg(t,6.2,3.0)); z=lp(1.72,1.0,k)*(1+.02*sg(t,9,4)); cam(s,lp(560,540,k),lp(860,960,k),z); wall(s); blocks(s,-100,-60,1180,1500,bh=126,bw=360,seed=9); frame(s,t,low=1490,top=520,el=True)
    for x in(74,1006): pilaster(s,x,545,1480,w=128)
    s.rect(196,560,688,470,30,16,z=20); s.rect(224,588,632,414,16,8,m='sub'); H=[7.9+i*.52 for i in range(10)]
    names(s,t,(0,0,0),x0=262,Y=(668,790,912),z=90)
    if t>10.45: kk=[bk(sg(t,10.5+i*.04,.25)) for i in range(11)]; s.gold('1,300 YEARS',540,352,124,k=kk,w=860)
    # the carver on a little stage
    s.rect(560,1180,300,34,40,10,z=60); [s.cap(x,1210,11,x,1490,11,1,z=50) for x in(590,830)]
    sw=swing(t,H,-55); 
    def tool(s): chisel(s,-300,-225,38,z=120,l=205); mallet(s,-60,60,232+sw,z=120)
    with s.at(740,1010,.52,0,1,60): 
        for q in(-1,1): s.cap(q*52,300,38,q*56,315,30,1,z=10); s.ell(q*62-8,322,46,20,40,z=26)
        body(s,0,0,1,B(DUGGI,t,look=(-.8,-.2) if t<11.5 else (0,.1),mouth='flat' if t<11.5 else 'smile',skirt=30,L=(-215,-120,1,'grip',-60,1,96),R=(-60,60,-1,'grip',-150,1,104),tool=tool))
    hits_chips(s,590,888,t,H,n=6); s.post.append(('beam',.55*k,t)); s.post.append(('motes',t,1)); a=lp(-.9,-.45,sg(t,6.2,6)); return out(s,light=(a,-.62,lp(.42,.72,sg(t,6.2,6))),key=(1.5,1.15,.80))
# ---------------- 2 the teacher
KID=dict(hair='crop',w=.86,ring=0,neck=0,cheek=14)
def teacher(t,u):
    s=stage(); cam(s,540,960,1+.03*sg(t,13.2,6.4)); wall(s); frame(s,t,low=1640)
    s.rect(60,440,960,720,20,14,m='sub'); [pilaster(s,x,440,1640,w=92,z=20) for x in(40,1040)]
    # a tree over the class
    for a,b in(((835,1180,34),(850,820,26)),((850,820,26),(800,640,18)),((850,820,24),(930,650,16))): s.cap(*a,*b,1,z=10)
    R=random.Random(4)
    for i in range(44): a=R.uniform(0,6.28);r=R.uniform(0,1)**.5; x,y=850+a*0+math.cos(a)*r*200,610+math.sin(a)*r*125; g=R.uniform(-60,60)+S(t*1.5+i)*5; s.ell(x,y,40,19,24,g,z=26+(i%5)*5,ro=.3)
    s.gold('ACHARYA',540,358,136,k=[bk(sg(t,14.7+i*.06,.25)) for i in range(7)],w=830)
    p=sg(t,17.9,.3)-sg(t,19.3,.3); say=t>14.7 and t<19.2
    if t<14.75: bk0=bk(sg(t,13.2,.01))
    body(s,370,880,.98,B(mix(DUGGI,hair='knot',hairc=(.95,.80,.58),must='',beard=74,brow=.05,knx=0),t,look=(.55,.45),mouth='talk' if say else 'smile',talk=talk(t),by=.5,L=(-120,235,1,'fist'),R=(lp(205,215,p),lp(20,-150,p)+S(t*5)*6,-1,'point',-70-10*p),skirt=560),z=26)
    if t>15.6: speech(s,735,975-10*S(u*2),320,140,'TEACHER' if t>16.6 else 'SANSKRIT',k=bk(sg(t,16.6 if t>16.6 else 15.65,.25)),tail=(-150,-60),size=52)
    nod=io(sg(t,15.2,1.6)); wake=sg(t,18.35,.12); sl=nod*(1-wake); dr=S(t*2.6)*4*sl
    P=[(160,1330,dict(look=(.3,-.9),mouth='smile',by=.4)),(455,1348,dict(look=(-.1,-.9),mouth='o' if t>17.9 else 'smile',by=.8)),(905,1338,dict(look=(-.8*(1-sl),-.8*(1-sl)),lid=lp(.25,1,sl),mouth='o' if sl>.6 and S(t*2.6)>0 else ('open' if wake and t<18.9 else 'smile'),talk=.8,by=1.2 if wake and t<19.0 else 0,tilt=lp(0,17,sl)+dr,hd=(24*sl,26*sl-14*wake*(1-sg(t,18.5,.3)))))]
    for i,(x,y,o) in enumerate(P): body(s,x,y,.80,B(mix(KID,hair=['crop','knot','crop'][i],bo=i),t,**o,L=(-90,240,1),R=(90,240,-1),skirt=400,),z=165)
    if sl>.5:
        for i in range(3): q=(t*.7+i/3)%1; s.gold('Z',985-20*S(q*6),1130-q*170,50+50*q,k=min(1,S(q*math.pi)*1.6),c=PALE,g=0)
    s.post.append(('beam',.5,t)); s.post.append(('motes',t,.8)); return out(s)
# ---------------- 3 the short forms: letters are knocked off
def short(t,u):
    s=stage((.74,.30,.15)); H=[20.75,22.5]; j=jolt(t,H,9); cam(s,540+j[0],960+j[1],1+.03*u/4.5); wall(s); blocks(s,-100,-20,1180,1600,bh=205,bw=480,seed=3,d=7); frame(s,t,low=1610)
    s.rect(60,400,960,330,44,18,z=24)
    X=[164,292,424,556,688,812,932]; ws='ACHARYA'
    for i,ch in enumerate(ws):
        a=20.75 if i>4 else 99; 
        if t<a: s.gold(ch,X[i],566,205)
        else:
            v=t-a-(i-5)*.05; v=max(v,0); y=566+(-260*v+1500*v*v); x=X[i]+(90*(i-4.6))*v
            if y<2100:
                with s.at(x,y,1,v*140*(1 if i%2 else -1),1,70): s.poly([(-62,-92),(50,-100),(66,86),(-48,98)],40,14); s.gold(ch,0,0,190)
    if t>21.0:
        k=bk(sg(t,21.0,.2)); v=max(t-22.5,0); y=566-260*v+1500*v*v
        if y<2100:
            with s.at(X[5]-24+90*v,y,1,v*170,1,70*(v>0)):
                if v>0: s.poly([(-46,-92),(40,-100),(46,86),(-40,98)],40,14)
                s.gold('I',0,0,205,k=k)
    if t<22.5: 
        if t>20.75: s.poly([(866,480),(1010,452),(1020,700),(900,690),(850,640)],14,16,m='sub')
    else: s.poly([(770,480),(1010,452),(1020,700),(800,690),(756,640)],16,16,m='sub')
    if 19.7<t: s.gold('SHORT' if t<22.4 else 'SHORTER!',540,332,104,z=22,c=PALE,g=.1)
    sw=swing(t,H,-34); lk=(.5,-.9) if t<23.1 else (0,0)
    body(s,500,1290,1.12,B(BALA,t,look=lk,mouth='grin' if since(t,H)<.9 or t>23 else 'smirk',by=.6,brow=-.03,L=(-150,235,1),R=(262,-120,-1,'grip',-30,1,96),tool=lambda s:mallet(s,262,-120,-92-sw,z=120,l=190),skirt=560,hd=(0,-10*(since(t,H)<.15))),z=36)
    hits_chips(s,860,640,t,H,n=22,d=0,c=(150,82,48)); s.post.append(('motes',t,.8)); return out(s)
# ---------------- 4 full colour joke: pickle
CM=dict(skin=rgb('#b87444'),hair=rgb('#1f1822'),lip=rgb('#a8503c'),iris=rgb('#3a1f12'),eye=(.95,.93,.88),gold=rgb('#e3a72f'))
def jar(s,x,y,sc=1,z=60):
    with s.at(x,y,sc,0,1,z):
        s.poly('M-150,0 C-190,-60 -190,-300 -150,-350 L-120,-385 H120 L150,-350 C190,-300 190,-60 150,0Z',90,90,c=rgb('#e8791c'),g=.9,ro=.05); R=random.Random(6)
        for i in range(60): px,py=R.uniform(-150,150),R.uniform(-335,-20); s.ell(px,py,R.uniform(16,30),R.uniform(10,17),20,R.uniform(0,180),m='add',c=rgb(R.choice(['#b7c23a','#d8421a','#f0a028','#8f1c10','#c9d25a'])),ca=.95,g=.8,ro=.05)
        s.poly([(-128,-440),(128,-440),(140,-378),(-140,-378)],96,26,z=10,c=rgb('#c22a20'),gr=(1,8,15,0,0,0,0),ro=.1,g=.4); s.ell(0,-442,128,26,80,z=20,c=rgb('#d83a2c'),ro=.1)
        s.rect(-132,-262,264,150,8,10,z=100,c=(.95,.86,.66),ro=.15); s.text('ACHAR',0,-187,100,h=6,b=8,m='sub',w=232,c=rgb('#8f1c10'),ro=.1)
def pickle(t,u):
    s=stage(rgb('#2f8f86'),.3); T=26.62; j=jolt(t,[T+.25],13); cam(s,540+j[0],960+j[1],1+.02*u); wall(s)
    for i in range(10): s.rect(-40+i*120,-40,58,1100,4,6,m='add',c=rgb('#3aa79c'),ca=.9)
    s.rect(-50,1030,1200,40,30,12,z=30,c=rgb('#f2d28a')); s.gold('DELHI',355,366,140,c=(1.3,1.1,.75),dark=rgb('#8f1c10'),g=.2,grow=20)
    s.rect(640,250,330,250,30,14,z=30,c=rgb('#7a3b1c')); s.rect(662,272,286,206,16,8,m='sub',c=rgb('#f6c95e')); 
    for q,x in((1,760),(.8,850)): s.ell(x,430,62*q,50*q,24,m='add',c=rgb('#f7efe0')); s.ell(x,384,26*q,34*q,24,m='add',c=rgb('#f7efe0')) # little dome picture
    s.rect(662,436,286,42,18,6,m='add',c=rgb('#5da24a'))
    k=eo(sg(t,T-.05,.3)); wx=lp(1240,850,eo(sg(t,24.9,.6))); jy=lp(1050,1208,k); jx=lp(wx-200,622,k)
    ck=dict(col=mix(CM,cloth=rgb('#34507e')),band=0,neck=0,ring=0)
    wa=dict(ck,hair='wrap',must='big',shirt=rgb('#f4efe2')); wa['col']=mix(CM,wrap=rgb('#d8421a'),skin=rgb('#a4623a'))
    body(s,wx,800,1.0,B(mix(wa,wrapc=None),t,look=(-.8,.35 if t<T else 0),mouth='smile' if t<T else 'grin',by=.6,brow=-.03,al=(165,165),L=(jx-wx+110,(jy-800)-60,1,'grip',170,1,60),R=((jx-wx)+172,(jy-800)-120,1,'grip',180,1,150),skirt=500),z=34)
    sc=t>T+.25; body(s,250,960,1.0,B(mix(ck,hair='modern',must='',shirt=rgb('#e3a72f')),t,look=(.9,-.25) if t<T else ((.95,.35) if t<27.45 else (0,.05)),lid=.02 if sc else .2,mouth='smile' if not sc else ('o' if t<27.5 else 'flat'),by=1.5 if sc else .3,brow=0 if not sc else -.8,L=(-60,300,1,'flat',10,1,150),R=(60,300,-1,'flat',170,-1,150),pr=.8 if sc else 1),z=34)
    s.poly([(-60,1195),(1140,1195),(1180,2020),(-100,2020)],60,26,z=110,c=rgb('#c22a20'),ro=.25); 
    for i in range(9): s.line([(60+i*120,1200),(20+i*130,1960)],13,4,m='add',c=rgb('#f4e6c4'),ca=.85)
    for y in(1330,1490,1660,1830): s.line([(-60,y),(1140,y)],13,4,m='add',c=rgb('#f4e6c4'),ca=.85)
    s.ell(250,1255,150,34,26,z=165,c=(1,.97,.9),ro=.05,g=.5); s.ell(250,1250,104,20,12,m='sub',c=(.8,.76,.7)); jar(s,jx,jy+8,.98,z=120)
    if t<T-.1 and t>25.0: speech(s,410,502,300,120,'ACHAR...',k=bk(sg(t,25.05,.2)),tail=(-70,90),size=52,z=150)
    if t>27.45: s.gold('PICKLE!',400,512,112,k=1,c=(1.3,1.1,.75),dark=rgb('#8f1c10'),r=-5,g=.3,w=560*bk(sg(t,27.4,.2)),grow=20)
    if sc and t<T+.8: s.post.append(('dust',620,1210,t-T-.25,1.6,3))
    return out(s,texamp=.8,alb=.25,key=(1.35,1.25,1.1),amb=(.42,.40,.42),vig=.4)
# ---------------- 5 a wall of faces
W1=dict(hair='bunlow',must='',w=.9)
FOLK=[mix(DUGGI,wrapc=(.62,.22,.12)),mix(W1,look=(0,0)),BALA,mix(DUGGI,hair='bald',beard=0,must='big',specs=1,hairc=(.95,.8,.6)),mix(W1,age=1,hairc=(.95,.82,.62),specs=1),dict(hair='crop',must='big'),mix(W1,hairc=(.2,.09,.04)),mix(KID,hair='crop'),dict(hair='modern',must='',beard=8,beardc=(.3,.15,.06),ring=0)]
def niche(s,x,y,w,h):
    s.poly(f'M{x-w/2},{y+h/2} V{y-h*.1} C{x-w/2},{y-h*.42} {x-w*.18},{y-h*.44} {x},{y-h*.56} C{x+w*.18},{y-h*.44} {x+w/2},{y-h*.42} {x+w/2},{y-h*.1} V{y+h/2}Z',34,26,z=22); s.poly(f'M{x-w*.42},{y+h*.46} V{y-h*.08} C{x-w*.42},{y-h*.34} {x-w*.16},{y-h*.36} {x},{y-h*.46} C{x+w*.16},{y-h*.36} {x+w*.42},{y-h*.34} {x+w*.42},{y-h*.08} V{y+h*.46}Z',44,12,m='sub',c=TR,ca=.3)
def crowd(t,u):
    s=stage(); cam(s,540,960,1.0+.05*u/1.7); wall(s); s.gold('WHO?',540,356,140,k=[bk(sg(t,28.2+i*.05,.2)) for i in range(4)],r=S(u*3)*1.2)
    for i,o in enumerate(FOLK+FOLK[:3]):
        x=200+(i%3)*340;y=(592,884,1176,1650)[i//3]; niche(s,x,y,300,286); lk=S(t*2.3+i*2.1); head(s,x,y+16,.76,B(mix(o,bo=i*.7),t,look=(round(lk*1.3)*.9 if t<29.2 else 0,.1),mouth=['flat','o','smile','flat'][i%4] if t<29.2 else 'o',by=(1.2,0) if (i+int(t*2))%2 else .5,brow=-.03,tilt=S(t*2+i)*5),z=10)
    s.post.append(('motes',t,.6)); return out(s)
# ---------------- 6 palm leaf book, teachers and scholars
def book(t,u):
    s=stage(); cam(s,540,960,1+.03*u/3.4); wall(s); frame(s,t,low=1640,top=0); [pilaster(s,x,430,1640,w=96,z=20) for x in(44,1036)]
    k=eo(sg(t,29.9,.9)); G=mix(FOLK[4],shirt=(.62,.22,.12),saree=(.95,.66,.36)); SC=mix(DUGGI,hair='bald',beard=22,hairc=(.95,.8,.6),shawl=(.95,.74,.48),wrapc=None)
    body(s,330,900,.88,B(SC,t,look=(.2,.9),mouth='talk',talk=talk(t),by=.4,brow=0,L=(-170,190,1,'grip',30,1,110),R=(120,215,-1,'open',50,1,110),skirt=500),z=26)
    body(s,740,945,.80,B(G,t,look=(-.2,.9) if t<31.7 else (0,.1),mouth='smile',by=.4,L=(-120,190,1,'open',60,1,110),R=(150,215,-1,'grip',150,-1,110),neck=0,skirt=500),z=30)
    # leaves
    n=6
    for i in range(n):
        q=eo(sg(t,29.95+i*.09,.5)); y=1262-i*lp(12,33,q); a=lp(0,(i-2.5)*2.3,q)+S(t*1.4+i)*.5
        with s.at(540,y,1,a,1,70+i*13):
            W=lp(300,425,k); s.poly([(-W,-25),(W,-25),(W+10,0),(W,25),(-W,25),(-W-10,0)],20,9,c=(.98,.72,.38),ca=.75,ro=.35)
            if i==n-1:
                for j in(-1,0,1): scribble(s,-W+36,j*14,W*2-70,1,15,seed=i*5+j+9,k=sg(t,30.6+.25*(j+1),.8))
            for q2 in(-.38,.38): s.ell(q2*W,0,8,8,14,m='sub',c=DK,ca=.8)
    s.rect(100,1262,880,40,34,10,z=100,c=(.42,.18,.07),ro=.4)
    if t<31.8: s.gold('PALM LEAF BOOK',540,370,100,k=[bk(sg(t,30.2+i*.03,.2)) for i in range(14)],w=860)
    else: s.gold('TEACHERS',540,345 if t>32.45 else 370,118,k=[bk(sg(t,31.8+i*.03,.2)) for i in range(8)],w=800)
    if t>32.45: s.gold('SCHOLARS',540,468,118,k=[bk(sg(t,32.5+i*.03,.2)) for i in range(8)],w=800)
    s.post.append(('motes',t,.8)); s.post.append(('beam',.4,t)); return out(s)
# ---------------- 7 five crafts
CR=[('WOOD',37.65),('IRON',38.35),('BRONZE',39.15),('GOLD',39.9),('STONE',40.65)]
def craft(s,i,t):  # drawn in a 440 x 300 panel, middle at 0,0
    w=t*7; K=dict(c=(.40,.17,.06),ro=.4)
    if i==0: s.rect(-200,40,400,46,34,10,z=10,gr=(1,5,11,0,0,88,0),**K); x=S(w)*60; s.rect(x-80,-6,170,50,46,14,z=34,**K); s.poly([(x+20,-6),(x+52,-6),(x+30,-54),(x+8,-50)],30,10,z=40,**K); arm(s,190,-112,x+44,-34,1,(120,120),'fist',130,z=50,sc=.8); arm(s,-190,-112,x-50,-20,-1,(120,120),'fist',60,z=50,sc=.8); [s.ell(-150+j*34+S(j*3)*10,18-12*(j%2),17,10,18,30*j,z=40,c=(.95,.68,.36)) for j in range(4)]
    if i==1: 
        h=abs(S(w*.6)); s.poly('M-110,20 H120 L160,34 L70,62 V104 H110 V126 H-90 V104 H-40 V62 Q-100,56 -110,20Z',50,16,z=10,c=GRAN,g=.3,ro=.25); s.rect(-70,2,150,22,26,8,z=40,c=(2.6,.55,.10),ro=.2); a=-30-58*h; hx,hy=128,-34; mallet_iron(s,hx,hy,180-a*-1 if 0 else 180+(h*62)+8,z=70); arm(s,190,-112,hx,hy,1,(110,110),'grip',200,z=60,sc=.8); arm(s,-190,-112,-86,8,1,(120,120),'grip',20,z=50,sc=.8)
    if i==2: s.poly('M-96,96 C-150,40 -130,-20 -70,-50 L-84,-86 H84 L70,-50 C130,-20 150,40 96,96Z',70,50,z=14,c=(.62,.30,.07),g=1,ro=.12); s.line('M-108,20 Q0,50 108,20',7,9,m='add',c=(.62,.30,.07),g=1); s.line('M-84,-84 Q0,-66 84,-84',8,10,m='add',c=(.62,.30,.07),g=1); arm(s,190,-112,lp(60,100,.5+.5*S(w)),-10+30*S(w*1.0),1,(120,120),'flat',190,z=80,sc=.8); arm(s,-190,-90,-120,30,1,(120,120),'open',10,z=60,sc=.8)
    if i==3:
        for q in range(15): a=math.pi*(.06+.88*q/14); s.ell(math.cos(a)*118,-60+S(a)*118,12,12,22,z=20,c=GOLD,g=1.2,ro=.1)
        s.ell(0,84,32,34,34,z=20,c=GOLD,g=1.3,ro=.1); s.ell(0,84,13,14,14,m='add',c=(.55,.04,.03),g=1); arm(s,190,-112,lp(52,60,S(w)),60,1,(125,125),'point',170,z=60,sc=.75); arm(s,-190,-112,-60,60,-1,(125,125),'point',10,-1,z=60,sc=.75)
    if i==4: s.poly([(-190,120),(-200,-10),(-150,-70),(-40,-84),(20,-30),(10,120)],64,26,z=6,ro=1.4); h=abs(S(w*.6)); s.ell(-110,20,44,44,14,m='add',gr=(2,9,12,-110,20,0,0)); chisel(s,-60,0,-28,z=74,l=150,sc=.8); arm(s,40,112,20,-34,-1,(130,130),'grip',-70,z=62,sc=.75); mallet(s,180,20,-168+h*48-14,z=84,sc=.62,l=140); arm(s,190,112,180,20,1,(110,110),'grip',-130,z=76,sc=.75)
def mallet_iron(s,x,y,a,z=60):
    with s.at(x,y,.8,a,1,z): s.cap(-40,0,12,170,0,12,1,c=(.33,.15,.06),ro=.3); s.rect(140,-56,56,112,52,12,z=6,c=GRAN,g=.5,ro=.2)
def five(t,u):
    s=stage((.80,.44,.19)); cam(s,540,960,1+.025*u/8); wall(s); frame(s,t,low=1600)
    if t<36.4: s.gold('VISHWAKARMA',540,350,116,k=[bk(sg(t,34.1+i*.04,.22)) for i in range(11)],w=880)
    else: s.gold('5 CRAFTS',540,350,122*bk(sg(t,36.45,.2)),w=800)
    ppl=[FOLK[5],mix(FOLK[1],hairc=(.2,.09,.04)),FOLK[0],FOLK[6],FOLK[2]]
    P=[(300,552),(780,552),(300,860),(780,860),(540,1168)]
    for i,((nm,a),(x,y)) in enumerate(zip(CR,P)):
        k=sg(t,a-.12,.34); c=abs(math.cos(k*math.pi)); tone=[None,GRAN,TR,None,TR][i]; inn=eo(sg(t,33.35+i*.12,.35)); 
        s.rect(x-228,y-152,456,304,26,10,m='sub',c=DK,ca=.55)
        if c<.03: continue
        X=(1-inn)*(-700 if x<540 else 700)
        with s.at(x+X,y,1):
            M=s.M[-1]; n0=len(s.P); p0=len(s.pts)
            s.rect(-222,-146,444,292,40,14,z=20,**(dict(c=tone,ca=.35) if tone else {}))
            if k<.5:
                s.ell(0,0,128,128,16,m='sub',p='smooth'); head(s,0,14,.92,B(mix(ppl[i],bo=i),t,look=(S(t*1.1+i)*.6,0) if t<36.4 else (0,0),mouth='smile',by=.3,brow=-.1),z=40)
            else:
                craft(s,i,t); [s.rect(*q_,30,12,z=112,**(dict(c=tone,ca=.35) if tone else {})) for q_ in((-226,-150,452,30),(-226,120,452,30),(-226,-150,30,300),(196,-150,30,300))]; hot=max(0,1-abs(t-a-.3)/.5); s.gold(nm,0,114,62,c=tuple(v*(1+.4*hot) for v in GOLD),z=0) if 0 else None
            squash(s,n0,p0,c)
        if k>=1: s.rect(x-140,y+92,280,66,20,10,z=150,c=(.09,.035,.015),ro=.3); s.text(nm,x,y+125,56,h=14,b=8,m='add',c=GOLD,g=.5,ro=.3)
        hits_chips(s,x,y+140,t,[a+.2],n=9,d=0)
    s.post.append(('motes',t,.6)); return out(s)
def squash(s,n0,p0,c):  # turn a panel: squeeze everything drawn since n0 around the current origin in x
    if c>.995: return
    X,_=s.xy(0,0)
    for i in range(p0,len(s.pts)): s.pts[i][:,0]=X+(s.pts[i][:,0]-X)*c
    for p in s.P[n0:]:
        t=int(p[0])
        if t==0: 
            p[9]=X+(p[9]-X)*c; a,b,co,si=p[11:15]; q=math.hypot(co*c,si) or 1; p[11]=max(a*math.hypot(co*c,si),1);p[12]=max(b*math.hypot(si*c,co),1)
        elif t==1: p[9]=X+(p[9]-X)*c;p[12]=X+(p[12]-X)*c;p[11]*=.4+.6*c;p[14]*=.4+.6*c
        elif t==4: p[9]=X+(p[9]-X)*c;p[11]*=c
# ---------------- 8 guiding a young hand
def guide(t,u):
    s=stage(); H=[42.45,43.05,43.75]; cam(s,540,960,1+.05*u/2.8); wall(s); blocks(s,-100,40,1180,1700,bh=210,bw=520,seed=8,d=7); frame(s,t,low=1620)
    patch(s,40,285,1040,545); s.gold('SCULPTOR',540,352,120,k=[bk(sg(t,42.3+i*.03,.2)) for i in range(8)],w=780); s.gold('= TEACHER?',540,478,112,k=[bk(sg(t,43.3+i*.03,.2)) for i in range(10)],w=820)
    s.poly([(20,1700),(10,1130),(70,1040),(330,1020),(400,1100),(410,1700)],80,40,z=30,ro=1.5); s.ell(215,1236,92,92,18,m='add',z=0,gr=(2,12,16,215,1236,0,0)); s.ell(215,1236,30,30,18,m='add')
    sw=swing(t,H,-45); body(s,775,965,1.0,B(DUGGI,t,look=(-.7,.75),mouth='smile' if t>43.2 else 'talk',talk=talk(t),brow=.1,by=.5,al=(185,185),L=(-330,262,1,'flat',140,1,190),R=(150,250,-1,'fist'),skirt=600),z=30)
    kid=mix(KID,hair='crop',hs=1.3); body(s,560,1230,.80,B(kid,t,look=(-.75,.1) if t<43.4 else (.3,-.8),mouth='o' if since(t,H)<.2 else 'smile',by=.8,L=(-175,18,1,'grip',170,1,130),R=(48,176,1,'grip',200,1,140),tool=lambda s:(chisel(s,-330,8,3,z=130,l=205),mallet(s,48,176,223+sw,z=150,sc=.8,l=285)),skirt=500),z=70)
    hits_chips(s,300,1238,t,H,n=8,d=1); s.post.append(('motes',t,.8)); s.post.append(('beam',.5,t)); return out(s)
# ---------------- 9 the title under his feet
def title9(t,u):
    s=stage((.80,.42,.18)); H=[49.55+i*.13 for i in range(6)]; j=jolt(t,[49.55,50.2],7); k=io(sg(t,46.6,.9)); cam(s,540+j[0],lp(900,960,k)+j[1],lp(1.06,1.0,k)*(1+.02*sg(t,47,4))); wall(s)
    r=io(sg(t,44.2,.8)); frame(s,t,low=1600,top=0)
    s.rect(110,410,860,740,18,14,m='sub'); q=1-io(sg(t,46.5,.6))
    if q>0.02:
        scribble(s,190,490,740,8,58,seed=4,k=1,ca=.75*q); s.gold('OLD INSCRIPTIONS',540,345,80,w=860,z=20,c=PALE,g=.1); f=sg(t,44.4,2.1)*3; r_=int(min(f,2.99)); X_=lp(210,860,f-r_); Y_=520+r_*168; w_=eo(sg(t,44.3,.3))*q
        oldhand(s,lp(1250,X_+95,w_),Y_+100,1.5,-138,'point',z=150,L=900,age=0)
    if t>46.5:
        [pilaster(s,x,410,1140,w=100,z=22) for x in(110,970)]; rise=eo(sg(t,46.6,.8))
        with s.at(540,765,.82,0,1,lp(-120,26,rise)):
            for a in(-1,1): s.cap(a*62,440,42,a*70,480,34,1,z=30); s.ell(a*84,492,62,26,56,z=40); [s.ell(a*(100+i*13),500-i*2,10,10,20,z=66) for i in range(4)]
            def tool(s): mallet(s,205,-60,-78,z=130); chisel(s,-240,250,-70,z=130,l=180) if 0 else chisel(s,-228,352,-86,z=130,l=205)
            body(s,0,0,1,B(DUGGI,t,look=(0,0) if t<49.5 else (0,.6),mouth='flat' if t<49.8 else 'smirk',brow=.6,L=(-222,205,1,'grip',95,1,104),R=(205,-60,-1,'grip',-60,1,104),tool=tool,skirt=165))
    s.rect(70,1170,940,120,50,16,z=40) if t>46.3 else None
    if t>46.3: s.gold('ACHARI',540,1230,118,k=[bk(sg(t,h,.16)) for h in H],w=760)
    if t>47.0: s.gold('MASTER CRAFTSMAN',540,345,78,w=860,z=20,c=PALE,g=.1)
    for i,h in enumerate(H): hits_chips(s,300+i*96,1240,t,[h],n=6)
    s.post.append(('beam',.6,t)); a=lp(-1.0,-.45,sg(t,44.2,2.4)); return out(s,light=(a,-.55,.55),key=(1.5,1.15,.8),amb=(.24,.20,.23))
# ---------------- 10 the rough stone, light, garland, lamps
def stonegod(t,u):
    s=stage((.42,.23,.13)); g=io(sg(t,52.45,.95)); cam(s,540,900,1+.06*sg(t,50.4,4)); wall(s); [pilaster(s,x,300,1560,w=130,z=24) for x in(90,990)]; s.poly('M210,1420 V720 C210,520 380,490 540,410 C700,490 870,520 870,720 V1420Z',36,30,m='sub',c=(.08,.04,.03),ca=.6)
    band(s,1420,70,z=60); petals(s,-40,1120,1494,h=100,w=108,z=50); band(s,1610,60,z=50); petals(s,-40,1120,1790,h=-90,w=108,z=40); 
    P=[(330,1420),(300,1200),(330,960),(400,760),(500,640),(610,650),(700,790),(760,980),(780,1220),(748,1420)]; s.poly(P,130,120,z=6,ro=2.2)
    for d in('M400,860 L520,980 L470,1120','M640,760 L600,900 L700,1040','M380,1240 L520,1200 L640,1300'): s.line(d,16,18,m='sub',p='smooth')
    if g>0:
        n=25
        for i in range(n):
            a=i/(n-1); x=lp(385,695,a); y=850+S(a*math.pi)*250; q=eo(sg(t,52.75+a*.35,.25)); 
            if q>0: s.ell(x,y-(1-q)*160,25*q,25*q,30,z=128,c=[(1.2,.42,.04),(1.3,.75,.10)][i%2],gr=(2,6,8,x,y-(1-q)*160,0,0),ro=.2)
        s.ell(540,1112,38,42,40,z=128,c=(1.3,.75,.10),gr=(2,7,12,540,1112,0,0),ro=.2)
    for i,x in enumerate((180,900)): lampstand(s,x,1424,1.12,z=70); q=bk(sg(t,52.3+i*.12,.25)); [flame(s.post,x+dx,1424-258*1.12,t,q*sc,i*3+dx) for dx,sc in((-48,.8),(0,1.05),(48,.8))] if q>0 else None
    for i in range(7): x=240+i*100; s.ell(x,1430,34,15,34,z=120,c=TR,ca=.6); q=bk(sg(t,52.5+i*.06,.2)); flame(s.post,x,1418,t,.55*q,i) if q>0 else None
    if 50.4<t<52.4: s.gold('WHO TAUGHT IT?',540,345,96,k=[bk(sg(t,51.35+i*.03,.2)) for i in range(14)],w=760,c=(3.2,1.9,.4))
    fl=1+.06*S(t*13)+.04*S(t*23)
    s.post.append(('glory',540,860,g*fl,t)); s.post.append(('motes',t,1.2)); 
    return out(s,light=(-.6,-.6,.6),key=tuple(lp(a,b,g) for a,b in((.62,.75),(.62,.52),(.75,.30))),amb=tuple(lp(a,b,g) for a,b in((.14,.22),(.15,.13),(.21,.10))),pts=[(180,1120,190,(2.2*g*fl,1.15*g*fl,.35*g*fl),330),(900,1120,190,(2.2*g*fl,1.15*g*fl,.35*g*fl),330),(540,760,330,(2.6*g*fl,1.7*g*fl,.7*g*fl),420)],vig=.75)
# ---------------- 11 twist question, then Pattadakal
def ask(t,u):
    s=stage((.62,.24,.13)); cam(s,540,960,1+.06*u); wall(s); frame(s,t,low=1600,top=0); k=[bk(sg(t,54.2+i*.05,.2)) for i in range(3)]
    s.gold('WHO',540,400,185,k=k[0]); s.gold('DROPPED',540,575,185,k=k[1],w=860); s.gold('ACHARI?',540,755,185,k=k[2],w=820)
    for x,o,lk in((275,DUGGI,.8),(805,BALA,-.7)): body(s,x,1290,.98,B(o,t,look=(lk,-.5),mouth='flat' if o is DUGGI else 'smirk',by=.5,L=(-130,200,1),R=(130,200,-1),skirt=560),z=40)
    s.post.append(('motes',t,.6)); return out(s,light=(-.8,-.5,.5))
def patta(t,u):
    s=stage((.78,.27,.13)); k=eo(sg(t,55.2,2.6)); cam(s,540,lp(1000,960,k),lp(1.18,1.0,k)); wall(s,20,ro=.5)
    s.ell(790,690,135,135,36,z=14,c=(1.5,.62,.16),ca=.9,ro=.3); 
    for i in range(18): a=i/18*6.283+t*.05; s.cap(790+math.cos(a)*160,690+S(a)*160,9,790+math.cos(a)*(200+20*(i%2)),690+S(a)*(200+20*(i%2)),3,1,z=18,c=(1.5,.62,.16),ca=.7)
    for x,y,w in((150,560,1),(960,860,.8),(420,470,.7)):
        x+=u*8*w
        for dx,r in((-70,34),(-20,48),(40,40),(90,28)): s.ell(x+dx*w,y,r*w*1.3,r*w*.8,26,z=12,gr=(3,6,13,x+dx*w,y,0,0),ro=.3)
    s.poly('M-60,1500 V1330 C120,1290 260,1320 420,1300 C640,1290 800,1330 1140,1290 V1500Z',20,20,z=20)
    q=lambda a:lp(140,0,eo(sg(t,a,.6)))
    vimana(s,170,1440+q(55.3),250,430,z=26,style='n'); vimana(s,900,1450+q(55.45),300,520,z=30,n=4); vimana(s,520,1470+q(55.2),440,800,z=56,n=5); vimana(s,735,1480+q(55.6),170,290,z=74,style='n')
    s.poly('M-60,2000 V1462 C200,1440 500,1480 700,1466 S 1000,1440 1140,1462 V2000Z'.replace('S 1000,1440 1140,1462','C860,1452 1000,1440 1140,1462'),40,24,z=70,ro=1.4)
    palm(s,90,1640,190,20,t,z=104,sc=.55); palm(s,1000,1620,190,-24,t,z=104,sc=.55)
    for i in range(3): elephant(s,(120+i*380+u*30),1840,.62,w=t*3.4+i*2,z=100)
    s.gold('PATTADAKAL',540,352,150,k=[bk(sg(t,55.7+i*.04,.22)) for i in range(10)],w=880)
    if t>56.4: s.gold('NORTH KARNATAKA',540,476,62,w=600*bk(sg(t,56.5,.2)),z=20,c=PALE,g=.1)
    s.post.append(('birds',t,u)); return out(s,light=(.75,-.40,.42),key=(1.75,1.0,.55),amb=(.27,.17,.24),vig=.6)
# ---------------- 12 the signature by torchlight
def sig(t,u):
    s=stage((.50,.20,.12)); cam(s,540,960,1+.05*sg(t,57.8,7)); wall(s); blocks(s,-100,-40,1180,740,bh=190,bw=480,seed=12); 
    elephant(s,470,690,1.5,w=0,z=36,up=1); s.rect(60,700,960,560,60,18,z=30,ro=.8); s.rect(92,732,896,496,10,8,m='sub'); band(s,1290,46,z=44); petals(s,-40,1120,1336,h=80,w=92,z=44); band(s,1430,50,z=50); petals(s,-40,1120,1600,h=-100,w=108,z=40); band(s,1610,60,z=50); petals(s,-40,1120,1680,h=100,w=108,z=40); 
    d=dict(dark=(.05,.018,.01)); a=[max(.32,sg(t,x,.4)) for x in(61.85,62.75,63.45)]; c=lambda q:tuple(v*lp(.30,1,q) for v in GOLD)
    s.gold('BALADEVA,',540,840,140,w=800,c=c(a[0]),g=a[0]*.6,**d); s.gold('SON OF',540,980,90,w=420,c=c(a[1]),g=a[1]*.6,**d); s.gold('DUGGI ACHARI',540,1120,132,w=840,c=c(a[2]),g=a[2]*.6,**d)
    K=[(57.8,980,470),(59.0,560,430),(59.9,200,760),(61.0,170,900),(62.6,900,900),(63.2,640,1010),(63.5,200,1180),(64.9,900,1190)]
    x,y=K[-1][1:]
    for (t0,x0,y0),(t1,x1,y1) in zip(K,K[1:]):
        if t0<=t<t1: q=io((t-t0)/(t1-t0)); x,y=lp(x0,x1,q),lp(y0,y1,q); break
    x+=S(t*3)*8; tx,ty=x+20,y+120
    s.cap(tx,ty,24,tx+60,ty+330,17,1,z=230,c=(.30,.13,.05),ro=.6); s.ell(tx,ty,34,28,40,z=236,c=(.16,.07,.03)); s.line([(tx-24,ty+26),(tx+34,ty+20)],8,14,m='add'); 
    s.cap(tx+230,ty+1400,84,tx+62,ty+330,38,1,z=236,c=(.62,.33,.17),ca=.6,ro=.3); hand(s,tx+60,ty+300,1.7,-80,'grip',z=236)
    f=1+.08*S(t*17)+.05*S(t*29); flame(s.post,tx,ty-14,t,2.0,1); s.post.append(('glow',tx,ty-70,300,.34*f)); s.post.append(('motes',t,.9)); s.post.append(('embers',tx,ty-60,t))
    return out(s,light=(-.5,-.6,.6),key=(.34,.33,.46),amb=(.105,.095,.14),pts=[(tx*1.0,ty-60,250,(4.3*f,2.35*f,.85*f),400)],vig=.6)
# ---------------- 13 the son leaves the last word out
def drop(t,u):
    s=stage(); H=[67.75+i*.13 for i in range(8)]; cam(s,540,960,1+.03*u/5.5); wall(s); blocks(s,-100,-20,1180,1700,bh=236,bw=620,seed=21,d=7); frame(s,t,low=1610)
    s.rect(70,290,940,170,26,14,z=18); s.rect(70,484,940,170,26,14,z=18); hot=max(0,1-abs(t-66.8)/.5); 
    s.gold('DUGGI',310,375,116,w=400); s.gold('ACHARI',750,375,116,w=440,c=tuple(v*(1+.6*hot) for v in GOLD),g=.55+hot)
    s.gold('BALADEVA',360,569,102,k=[bk(sg(t,h,.14)) for h in H],w=500)
    if t>68.9: q=bk(sg(t,69.0,.2)); s.rect(660,506,320,126,10,8,m='sub',c=DK,ca=.35*min(q,1)); s.gold('?' if t<69.75 else 'NO!',820,569,112*q,c=PALE,g=0)
    i=int(cl((t-67.75)/.13,0,7)); n=t>=67.5; k=io(sg(t,67.3,.35)); dn=io(sg(t,69.35,.4)); sw=swing(t,[h for h in H]+[99],-42) if n and t<68.9 else -42
    tipx=lp(130+i*62,600,io(sg(t,68.75,.3)));tipy=636; bx,by=640,1190; sc=1.0; lx,ly=(tipx-bx),(tipy-by)
    lx,ly=lp(-190,lx+70,k),lp(120,ly+130,k); lx=lp(lx,-170,dn);ly=lp(ly,170,dn); lx=max(lx,-300)
    dad=dict(look=(.9,.05) if t>66.0 else (0,0),mouth='flat' if t<69.4 else 'sad',brow=.8 if t>68.4 else .3,by=(0,0))
    if 65.6<t<67.4: dad=dict(look=(.1,-.9),mouth='smile',brow=.1,by=.4)
    son=dict(look=(-.6,-.9),mouth='smile') if t<68.8 else dict(look=(-1,.1),mouth='o',by=1.1) if t<69.45 else dict(look=(0,.05),mouth='grin',by=.7,lid=.2)
    if t>69.95 and t<70.25: son['lid']=.2
    body(s,250,1060,.92,B(DUGGI,t,**dad,L=(-120,250,1),R=(110,245,-1),skirt=640,hd=(0,0)),z=30)
    body(s,755,1130,1.0,B(BALA,t,**son,al=(190,190),L=((lp(-190,(tipx+60-755),k)*(1-dn)-150*dn),lp(120,(tipy+110-1130),k)*(1-dn)+190*dn,1,'grip',-60,1,96),R=(148,205,-1,'grip',30,1,96),tool=lambda s:(chisel(s,lp(-250,tipx-755,k)*(1-dn)-190*dn,lp(60,tipy-1130,k)*(1-dn)+90*dn,58,z=120,l=205),mallet(s,148,205,108,z=120,l=170)),skirt=560,tilt=-5*sg(t,69.45,.2)),z=44)
    if t<68.9: hits_chips(s,tipx,tipy,t,H,n=5)
    s.post.append(('motes',t,.7)); return out(s)
# ---------------- 14 full colour joke: the phone
def insta(t,u):
    s=stage(rgb('#d9782f'),.3); cam(s,540,960,1+.03*u/5); wall(s)
    for i in range(14): a=i/14*6.283+t*.06; s.poly([(540,800),(540+math.cos(a)*1500,800+S(a)*1500),(540+math.cos(a+.22)*1500,800+S(a+.22)*1500)],3,20,m='add',c=rgb('#f0a63a'),ca=.8)
    CD=dict(col=mix(CM,skin=rgb('#a4623a'),hair=(.80,.78,.76),wrap=rgb('#f4efe2'),cloth=rgb('#f4efe2')),wrapc=None); up=lp(260,0,eo(sg(t,72.6,.5))); fr=t>73.0
    body(s,800,770+up,1.05,B(mix(DUGGI,**CD),t,look=(-.75,.55) if t<74.6 else (0,.1),mouth='flat' if t<74.2 else 'sad',brow=1 if fr else .3,by=-.2 if fr else .4,L=(-120,280,1),R=(150,120,-1,'fist',-150,1,60),skirt=1000,frown=fr),z=30)
    r=lp(-14,-4,bk(sg(t,70.55,.4)))+S(t*1.4)*.8; X,Y=400,lp(1500,800,eo(sg(t,70.45,.4))); phone(s,X,Y,600,1010,r,z=110)
    with s.at(X,Y,1,r,1,160):
        s.rect(-270,-480,540,92,8,8,c=(.93,.90,.86),ro=.05); s.text('@baladeva',0,-434,64,h=5,b=6,m='sub',font='baloo',c=(.03,.03,.05),w=440)
        s.rect(-262,-380,524,560,8,8,c=rgb('#3aa79c'),ro=.05); s.poly('M-262,180 V60 Q-100,0 60,40 Q180,70 262,20 V180Z',10,10,z=4,c=rgb('#a6452e'),ro=.1)
        BC=dict(col=mix(CM,cloth=rgb('#2f5d3a'),skin=rgb('#b87444'))); body(s,0,150,.98,B(mix(BALA,**BC),t,look=(0,0) if t<73.4 else (.8,-.4),mouth='grin' if t<74.0 else 'o',by=.7 if t<74 else 1.3,brow=-.03,legs=0,tb=215,L=None,R=None,tilt=6*S(t*2)),z=10)
        s.rect(-270,182,540,250,60,6,z=150,c=(.93,.90,.86),ro=.05); like=bk(sg(t,72.0,.25)); 
        s.poly('M0,34 C-60,-8 -40,-46 -14,-42 Q-2,-40 0,-24 Q2,-40 14,-42 C40,-46 60,-8 0,34Z',20,12,z=1,c=rgb('#d8213a')) if 0 else None
        with s.at(-214,238,1.0+.35*like*(1-sg(t,72.2,.3)),0,1,206): s.poly('M0,36 C-66,-8 -44,-50 -16,-44 Q-3,-42 0,-26 Q3,-42 16,-44 C44,-50 66,-8 0,36Z',20,12,c=rgb('#d8213a') if t>72 else (.5,.48,.46),ro=.05)
        s.text('1,300 likes',20,240,56,h=4,b=6,m='sub',font='baloo',c=(.03,.03,.05),w=350); s.text('new name, who dis?',0,320,56,h=4,b=6,m='sub',font='baloo',c=(.03,.03,.05),w=490) if t>73.0 else None
    s.cap(120,2050,120,150,1500,80,1,z=190,c=CM['skin'],ro=.2); 
    for i in range(4): s.cap(690-i*4,1010+i*78+ (Y-800),34,600,1000+i*80+(Y-800),30,1,z=196,c=CM['skin'],ro=.2)
    s.cap(120,1420+(Y-800),62,150,1270+(Y-800),44,1,z=196,k=10,c=CM['skin'],ro=.2)
    if t>72.85: s.gold('ACHARI??',760,300,100,w=440*bk(sg(t,72.9,.2)),r=5,c=(1.3,1.1,.75),dark=rgb('#8f1c10'),g=.2,grow=20)
    return out(s,texamp=.8,alb=.25,key=(1.35,1.25,1.1),amb=(.42,.40,.42),vig=.35)
# ---------------- 15 Karkala workshop, hands only
def oldhand(s,x,y,sc,a,kind,z,flip=1,L=420,age=1,ro=.4):
    q=math.radians(a); r0=s.ro; s.ro=ro; bx,by=x-math.cos(q)*L,y-math.sin(q)*L; s.cap(bx,by,62*sc/1.6,x,y,34*sc/1.6,1,z=z,z2=z+16,k=10)
    if age:
        px,py=-math.sin(q),math.cos(q)
        for o,b in((-10,8),(12,-10)): 
            p=[(x-math.cos(q)*L*f+px*(o+b*S(f*9)),y-math.sin(q)*L*f+py*(o+b*S(f*9))) for f in(.05,.15,.25,.35,.45,.55,.65)]; s.line(p,6,6,m='add',p='smooth')
    hand(s,x,y,sc,a,kind,z=z+16,flip=flip)
    if age:
        with s.at(x,y,sc,a,1,0): [s.line(f'M{16+i*7},{-14+i} Q{20+i*7},0 {15+i*7},{14-i}',1.6,3,m='sub',c=DK,ca=.35) for i in range(-1,3)] if kind!='grip' else None
    s.ro=r0
def karkala(t,u):
    s=stage((.80,.47,.21)); hi=t>77.65; k=io(sg(t,77.5,.7)); H=[76.2+i*.74 for i in range(12) if 76.2+i*.74<84.8]; j=jolt(t,H,3); cam(s,540+j[0],lp(980,960,k)+j[1],lp(1.0,1.04,k)+.03*sg(t,78,7)); s.rect(-300,-300,1680,2520,10,10,c=(.36,.42,.46),ca=.75,ro=.5)
    # outside: rain, palms, hills
    s.poly('M-60,1000 V760 Q160,650 380,740 Q640,640 860,740 Q1000,690 1140,740 V1000Z',18,20,z=14,c=(.25,.36,.26),ca=.6)
    for x,h,l in((170,520,40),(420,430,-50),(660,560,60),(900,460,-30)): palm(s,x,1010,h*.8,l,t*1.6,z=26,sc=.8)
    s.rect(-60,960,1200,80,24,12,z=30,c=(.45,.16,.08),ca=.7)
    # tiled roof and posts
    for r in range(-5,4):
        y=300+r*62
        for i in range(-1,15): s.cap(i*80+(40 if r%2 else 0),y-52,34,i*80+(40 if r%2 else 0),y+16,31,.8,z=66+r*7,c=(.70,.22,.10),ca=.75,ro=.5)
    s.rect(-60,556,1200,44,40,12,z=110,c=(.36,.16,.07),ca=.8,ro=.6)
    for x in(70,1010): s.rect(x-38,560,76,900,54,16,z=90,c=(.36,.16,.07),ca=.7,gr=(1,5,16,x,0,3,0),ro=.6)
    # bench and stone
    s.rect(-60,1290,1200,120,60,20,z=100,c=(.36,.16,.07),ca=.7,gr=(1,6,26,0,0,88,0)); s.rect(-60,1410,1200,560,40,20,z=70,c=(.62,.24,.13),ca=.7,ro=1.3); 
    P=[(250,1300),(244,900),(300,850),(640,836),(716,900),(724,1300)]; s.poly(P,70,30,z=110,ro=1.2); g=sg(t,76.2,7.6); s.poly([(284,1276),(280,910),(684,900),(692,1276)],16,10,m='sub')
    n0=len(s.P); elephant(s,455,1262,.96,w=0,z=110+lp(-120,34,io(g)),up=1)
    for i in range(6): s.ell(230+i*113+S(i*5)*30,1300-6*(i%2),26,16,26,i*40,z=160,ro=1.2)
    sw=swing(t,H,-46); cx,cy=[(600,1010),(560,1090),(640,1150),(540,960)][int(sg(t,76,9)*3.99)]
    if 79.8<t<81.5: q=bk(sg(t,79.9,.35)); 
    else: q=0
    chisel(s,cx,cy,-40,z=250,l=230,sc=1.35); hx,hy=cx+math.cos(math.radians(-40))*150,cy+math.sin(math.radians(-40))*150; oldhand(s,hx+52,hy+58,1.65,-128,'grip',z=236,L=600,flip=-1)
    mx,my=960,880; ex,ey=cx+math.cos(math.radians(-40))*310,cy+math.sin(math.radians(-40))*310; ang=math.degrees(math.atan2(ey-my,ex-mx)); mallet(s,mx,my,ang-sw,z=290,sc=1.15,l=math.hypot(ex-mx,ey-my)/1.15+10); oldhand(s,mx+20,my+46,1.6,-110,'grip',z=280,L=640)
    qq=eo(sg(t,79.85,.4)); 
    if qq>0: oldhand(s,lp(-160,330,qq),lp(1330,1196,qq)+4*S(t*4),1.15,-24,'open',z=230,L=560,age=0,flip=1)
    bq=eo(sg(t,77.6,.3)); s.rect(84,306-420*(1-bq),912,234,24,14,z=128,c=(.20,.08,.035),ca=.9,gr=(1,4,40,0,0,88,0),ro=.5) if bq>0 else None
    if t>77.75: s.gold('SHYAMARAYA',540,372,98,k=[bk(sg(t,77.8+i*.03,.2)) for i in range(10)],w=860); s.gold('ACHARYA',540,482,98,k=[bk(sg(t,78.4+i*.03,.2)) for i in range(7)],w=640)
    if t>79.25: s.rect(290,552,500,84,20,10,z=134,c=(.20,.08,.035),ca=.9,ro=.5)
    if t>79.25: s.gold('KARKALA',540,594,74,z=150,w=440*bk(sg(t,79.3,.2)),c=PALE,g=.1)
    elephant(s,250,1790,.78,z=110,up=1); lampstand(s,560,1800,.95,z=110); s.poly('M700,1800 C640,1740 660,1650 720,1630 L708,1596 H892 L880,1630 C940,1650 960,1740 900,1800Z',80,60,z=110,gr=(1,8,40,800,0,0,0)); s.ell(800,1594,92,20,26,z=150); s.ell(800,1592,66,12,20,m='sub',c=DK,ca=.6)
    for i in range(9): s.ell(60+i*121+S(i*7)*30,1850+S(i*3)*24,24+i%3*8,15,24,i*37,z=80,ro=1.3)
    hits_chips(s,cx,cy,t,H,n=7); s.post.insert(0,('rain',t,600,1290)); return out(s,light=(-.62,-.6,.62),key=(1.15,1.06,.95),amb=(.33,.34,.38),vig=.5)
# ---------------- 16 doors, one root
def door(s,x,y,w,h,o,face,t,i):
    s.rect(x-w/2-34,y-h-40,w+68,h+40,40,16,z=26); s.rect(x-w/2-54,y-h-74,w+108,44,52,14,z=36); petals(s,x-w/2-10,x+w/2-40,y-h-28,h=26,w=40,z=62) if 0 else beadrow(s,y-h-16,9,z=62,x0=x-w/2-20,x1=x+w/2+24)
    s.poly([(x-w/2,y),(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y)],0,6,m='over',z=6,c=(.05,.022,.012))
    if o>.25: body(s,x,y-h*.36,w/330*.92,B(face,t,look=(S(t*1.6+i)*.5,0),mouth='grin' if i%2 else 'smile',by=.5,brow=-.1,L=(-110,235,1),R=(lp(120,200,sg(t,86.6+i*.1,.3)),lp(235,-90,sg(t,86.6+i*.1,.3))+S(t*12+i)*10,-1,'open'),skirt=-45,z=0),z=8)
    for q in(-1,1):
        ww=w/2*lp(1,.22,o); x0=x+q*w/2; a,b=(x0,x0-q*ww); s.poly([(a,y),(a,y-h),(b,y-h+14*o),(b,y-6*o)],34,10,z=26,c=[(.42,.18,.07),(.50,.16,.08),(.30,.20,.10)][i%3],ca=.7,ro=.4)
        for f in(.27,.72): 
            m=(a+b)/2; s.poly([(m-ww*.32,y-h*f+h*.17),(m-ww*.32,y-h*f-h*.17),(m+ww*.32,y-h*f-h*.17),(m+ww*.32,y-h*f+h*.17)],12,9,m='add'); s.ell(m,y-h*f,ww*.16,ww*.16,14,m='add',gr=(2,6,8,m,y-h*f,0,0))
        s.ell(b+q*ww*.14,y-h*.5,9,9,26,z=56,c=GOLD,g=.8)
def doors(t,u):
    s=stage(); px=lp(0,260,io(sg(t,85.0,3.4))); cam(s,540+px*1.0,960,1.0); s.rect(-300,-300,2400,2520,30,10); 
    for yy in range(5): 
        s.line([(-100,60+yy*180),(1600,60+yy*180)],5,8,m='sub',p='smooth',c=DK,ca=.35)
        for xx in range(6): s.line([(xx*300+(150 if yy%2 else 0),60+yy*180),(xx*300+(150 if yy%2 else 0),240+yy*180)],5,8,m='sub',p='smooth',c=DK,ca=.35)
    F=[mix(FOLK[0],shawl=(.95,.74,.48),hair='bald',hairc=(.95,.8,.6)),mix(FOLK[1],shirt=(.62,.22,.12),saree=(.95,.66,.36),neck=0),mix(DUGGI,wrapc=(.62,.22,.12)),mix(FOLK[8],shirt=(.55,.40,.28)),]
    for i in range(4): door(s,210+i*330,1200,250,560,io(sg(t,86.0+i*.13,.45)),F[i],t,i)
    s.rect(-100,1200,1700,46,56,14,z=40); s.rect(-100,1246,1700,900,14,10,z=26,c=(.40,.17,.08),ca=.8,ro=1.8)
    g=eo(sg(t,84.95,1.0)); X0=705
    for i in range(4):
        x=210+i*330; P=flat(f'M{x},1250 C{x},1420 {lp(x,X0,.5)},1500 {X0},1760',10); n=len(P); m=int(g*(n-1))+1
        for a,(p,q) in enumerate(zip(P[::-1],P[::-1][1:])):
            if a<m: r=lp(54,20,a/n); s.cap(*p,r,*q,r-2,1,z=30,k=4,ro=.7,gr=(1,5,13,0,0,60,.001),c=(.62,.34,.15),ca=.8)
        if g>.5:
            for q in(-1,1): s.cap(lp(x,X0,.3),1420,16,lp(x,X0,.3)+q*90,1500+20*q,5,1,z=30,k=4,ro=.7,c=(.62,.34,.15),ca=.8)
    s.cap(X0,1740,70,X0,2000,90,1,z=34,k=8,ro=.8,c=(.62,.34,.15),ca=.8)
    s.pop();s.pop(); patch(s,-20,285,1100,545)
    if t<87.0:
        s.gold('SAME ROOT',540,350,126,k=[bk(sg(t,85.05+i*.03,.2)) for i in range(9)],w=830); 
        if t>85.9: s.gold('MANY FAMILIES',540,480,110,k=[bk(sg(t,86.0+i*.03,.2)) for i in range(13)],w=860)
    else: s.gold('NO RANKING',540,360,140,k=[bk(sg(t,87.15+i*.03,.2)) for i in range(10)],w=860)
    s.post.append(('beam',.4,t)); s.post.append(('motes',t,.6)); return out(s)
# ---------------- 17 the three names again
def again(t,u):
    s=stage(); cam(s,540,960,1+.03*u/5.4); wall(s); blocks(s,-100,30,1180,1700,bh=228,bw=560,seed=5); frame(s,t,low=1590)
    hot=[max(0,1-abs(t-a-.35)/.55) for a in(88.7,89.5,90.4)]; X=[520,520,520]
    for i,(n,a) in enumerate(zip(('ACHARYA','ACHARI','ACHAR'),(88.6,89.4,90.35))):
        k=1; y=350+i*150; s.rect(150,y-68,780,134,24,14,z=18,**(dict(c=(1.0,.62,.30)) if hot[i]>.3 else {})); s.gold(n,540,y,112,w=[660,570,480][i],c=tuple(v*(1+.55*hot[i]) for v in GOLD),g=.55+hot[i])
    y=800; q=bk(sg(t,91.15,.25)); 
    if t>91.1: s.rect(150,y-68,780,134,24*q,14,z=18,c=(.42,.18,.08)); s.gold('YOURS?',540,y,112,k=q,c=PALE,g=.1)
    lk=(0,0) if t>91 else (-.5,-.8)
    o=dict(R=(150,235,-1,'fist'))
    p=io(sg(t,91.2,.3)); body(s,800,1310,.95,B(BALA,t,look=lk if t<91 else (0,.05),mouth='smile' if t<91 else ('talk' if t<92.7 else 'grin'),talk=talk(t),by=.6,brow=-.03,L=(-110,230,1),R=(lp(140,235,p),lp(230,40,p),-1,'fist' if p<.3 else 'open',lp(100,-75,p),-1,96),skirt=560),z=36)
    body(s,280,1330,.93,B(DUGGI,t,look=(.5,-.8) if t<91 else (0,.05),mouth='flat' if t<92.8 else 'smile',brow=.4 if t<92 else 0,by=.3,tool=lambda s:chisel(s,205,-215,95,z=120,l=200),L=(-120,240,1),R=(195,-90,-1,'grip',-80,1,104),skirt=560),z=32)
    for a,x,y,w_ in((92.95,235,1640,'ACHAR!'),(93.15,560,1720,'ACHARYA!'),(93.35,850,1630,'ACHARI!')):
        if t>a: speech(s,x,y-6*S(t*5+x),340,150,w_,k=bk(sg(t,a,.22)),tail=(0,-120) if 0 else (30,100),size=54,z=230)
    s.post.append(('motes',t,.7)); return out(s)
# ---------------- 18 share, 19 follow
def share(t,u):
    s=stage((.80,.36,.17)); cam(s,540,960,1+.04*u/2); wall(s); frame(s,t,low=1600); s.gold('SHARE IT!',540,340,150,k=[bk(sg(t,94.1+i*.03,.2)) for i in range(9)],w=860)
    p=io(sg(t,94.45,.7)); A=mix(FOLK[8],shirt=(.55,.40,.28)); G=mix(FOLK[1],shirt=(.62,.22,.12),saree=(.95,.66,.36),neck=0); x=lp(430,640,p); y=1080-60*S(p*math.pi)
    body(s,270,860,1.0,B(A,t,look=(.8,.4) if p<1 else (.8,0),mouth='grin',by=.5,L=(-120,240,1),R=(lp(150,240,p),lp(230,200,p),-1,'grip',-10,1,120),skirt=900),z=30)
    body(s,815,880,.95,B(G,t,look=(-.7,.6),mouth='smile' if p<.8 else 'laugh',by=.5+p,talk=.6,L=(lp(-130,-160,p),220,1,'grip',190,-1,130),R=(120,240,-1),skirt=900),z=30)
    phone(s,x,y,150,250,lp(-10,8,p),z=170); 
    with s.at(x,y,1,lp(-10,8,p),1,212): s.rect(-58,-104,116,208,6,6,c=(1.1,.75,.36)); head(s,0,14,.36,B(DUGGI,t,mouth='smile',brow=.3),z=0)
    if p>=1: 
        for i in range(5): q=sg(t,95.1+i*.07,.8); (lambda a:s.poly([(640+a[0]+dx*1.0,980+a[1]+dy) for dx,dy in flat('M0,30 C-54,-6 -36,-42 -14,-38 Q-3,-36 0,-22 Q3,-36 14,-38 C36,-42 54,-6 0,30Z')],24,10,z=190,c=(.75,.08,.05),ro=.2))((S(i*2.4)*150*q,-260*q)) if 0<q<1 else None
    s.post.append(('motes',t,.7)); return out(s)
def follow(t,u):
    s=stage(); cam(s,540,960,1+.03*u/3); wall(s); blocks(s,-100,30,1180,1700,bh=228,bw=560,seed=5); frame(s,t,low=1590,top=0); q=bk(sg(t,96.0,.3))
    s.rect(80,330,920,430,40,20,z=20); s.gold('FOLLOW',540,440,150,w=640*max(q,.7)); s.gold('@oorukathe',540,625,150,k=[bk(sg(t,96.3+i*.03,.2)) for i in range(10)],w=840,font='baloo',grow=15)
    body(s,280,1270,1.0,B(DUGGI,t,look=(0,0),mouth='smile',brow=0,by=.5,R=(110,240,-1),L=(-110,240,1),skirt=560),z=32)
    w=S(t*9)*16; body(s,715,1290,.98,B(BALA,t,look=(0,0),mouth='grin',by=.7,brow=-.03,L=(-110,240,1),R=(238+w*.6,-70,-1,'open',-82+w,-1,96),skirt=560),z=36)
    H=[96.35,96.65]; hits_chips(s,540,720,t,H,n=12,d=0); s.post.append(('motes',t,.8)); s.post.append(('beam',.5,t)); return out(s)
# start, how it arrives, scene
SC=[(0,'cut',opener),(6.18,'cut',pull),(13.12,'turn',teacher),(19.62,'crack',short),(24.38,'slab',pickle),(28.15,'crack',crowd),(29.85,'cutaway',book),(33.28,'turn',five),(41.45,'cutaway',guide),(44.2,'slab',title9),(50.35,'cutaway',stonegod),(54.12,'crack',ask),(55.22,'cutaway',patta),(57.75,'slab',sig),(64.85,'cutaway',drop),(70.5,'crack',insta),(75.45,'slab',karkala),(84.95,'cutaway',doors),(88.6,'turn',again),(94.05,'slab',share),(96.05,'crack',follow)]
def cover():
    t=69.8; s=stage(); cam(s,540,960,1); wall(s); blocks(s,-100,30,1180,1700,bh=228,bw=560,seed=5); frame(s,t,low=1590)
    patch(s,30,285,1050,830); s.gold('HE DROPPED',540,380,150,w=880); s.gold('HIS SURNAME',540,540,150,w=880)
    s.rect(90,665,900,130,24,14,z=18); s.gold('BALADEVA',335,730,92,w=430); s.rect(585,682,384,96,12,8,m='sub',c=DK,ca=.5); s.gold('ACHARI',777,730,80,w=330,c=(.30,.17,.08),g=0); s.line([(600,770),(950,690)],10,26,m='sub',c=(.02,.01,.01),ca=1)
    body(s,295,1240,1.12,mix(DUGGI,look=(.95,0),mouth='sad',brow=1,frown=1,L=(-110,240,1),R=(110,240,-1),skirt=560),z=32)
    body(s,775,1275,1.12,mix(BALA,look=(0,0),mouth='grin',by=.8,brow=(-.2,-.5),lid=.15,L=(-150,215,1,'grip',-60,1,96),R=(190,-10,-1,'grip',-80,1,96),tool=lambda s:(chisel(s,-215,100,56,z=120),mallet(s,190,-10,-78,z=120)),skirt=560,tilt=5),z=40)
    hits_chips(s,640,800,.22,[0],n=14,d=0); s.post.append(('motes',t,.8)); s.post.append(('beam',.5,t)); return out(s)
