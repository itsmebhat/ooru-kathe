# python3 film.py  -> $WK/pic.mp4 (1920x804), the whole video. python3 film.py stills -> one frame per shot. Still pictures with depth movement. Depth: Depth-Anything-V2-Small ONNX (Apache-2.0) at $DA
import os,sys,subprocess as sp,numpy as np,cv2
from fullplan import full,END as VEND
from crops import shots
SHOTS=shots(full(),VEND,3); END=VEND+12.0   # last 12 s: the end card, room for a YouTube end screen
H=os.path.dirname(os.path.abspath(__file__)); WK=os.environ.get('WK','/tmp/kf'); W,Hh,FPS=1920,804,24; DA=os.environ.get('DA','/tmp/k/da.onnx'); cv2.setNumThreads(1)
fr=lambda t:round(t*FPS); YY,XX=np.mgrid[0:Hh,0:W].astype(np.float32)
def crop(a,c):
    h,w=a.shape[:2]; cw=w/c[2]; ch=cw*Hh/W; x=min(max(c[0]*w-cw/2,0),w-cw); y=min(max(c[1]*h-ch/2,0),h-ch); return a[int(y):int(y+ch),int(x):int(x+cw)]
def depth(k,im):
    f=f'{WK}/d{k}.npy'
    if not os.path.exists(f):
        import onnxruntime as o; s=o.InferenceSession(DA); x=(cv2.resize(im,(924,518),interpolation=cv2.INTER_CUBIC)[...,::-1]/255.-[.485,.456,.406])/[.229,.224,.225]
        d=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze(); np.save(f,(d-d.min())/(d.max()-d.min()))
    return cv2.resize(np.load(f).astype(np.float32),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
def fbm(s):
    r=np.random.RandomState(s); o=np.zeros((Hh,W),np.float32); a=1
    for q in (3,6,12,24): g=r.rand(q,q*2).astype(np.float32); g=np.hstack([g,g[:,:1]]); o+=a*cv2.resize(g,(W,Hh),interpolation=cv2.INTER_CUBIC); a*=.5
    o-=o.min(); return o/o.max()
MIST=np.hstack([fbm(3)]*2); bl=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def shot(i):
    k,a,c,(dx,dy,z),fx=SHOTS[i]; b=SHOTS[i+1][1] if i+1<len(SHOTS) else END; n=fr(b)-fr(a); full=cv2.imread(f'{H}/../pictures/{k}.jpg')
    D=cv2.resize(crop(depth(k,full),c),(W,Hh),interpolation=cv2.INTER_CUBIC); D=bl(cv2.dilate(D,np.ones((9,9),np.uint8)),7); D=(D-D.min())/(D.max()-D.min()+1e-6)
    im=cv2.resize(crop(full,c),(W,Hh),interpolation=cv2.INTER_LANCZOS4); im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),1.8),-.35,0)
    cz=c[2]; hh=W and (full.shape[1]/cz*Hh/W)/full.shape[0]; ix=min(max(c[0]-.5/cz,0),1-1/cz); iy=min(max(c[1]-hh/2,0),1-hh); IX=ix+XX/W/cz; IY=iy+YY/Hh*hh
    B,G,R=[im[...,j].astype(np.float32) for j in range(3)]; r=np.random.RandomState(i+7); ph=r.rand(9)*7; du=r.rand(60,5); near=D-.45
    hot=bl(np.clip((R-225)/25,0,1)*np.clip((G-150)/60,0,1)*np.clip((R-B-30)/60,0,1),3); glow=bl(np.clip((R-B-40)/80,0,1)*np.clip((R-120)/90,0,1),40)
    if k in('02','37','11','24'): big=bl(hot,45); hot=hot*np.clip(1-big*2.2,0,1)     # big light (door, orb) stays still, only small flames move
    leaf=bl(np.clip((G-np.maximum(R,B)-2)/14,0,1),4)*(.35+.65*D); flow=None
    if 'r' in fx: # river: teal pixels only, never the trees or the rock
        m=np.clip((B-R+4)/16,0,1)*np.clip((G-45)/30,0,1); foam=bl(m,14); m=cv2.erode(np.clip(bl(m,5)*1.6-.3,0,1),np.ones((5,5),np.uint8))
        m=m*(IY>.33); m=bl(m,6); x0=(.5-ix)*cz*W; flow=(m,(XX-x0)/W*46*c[2]**.5,26*c[2]**.5*(.35+YY/Hh),.8)
    if 'p' in fx: # poured water: bright, colourless, inside the band where it falls
        m=np.clip((np.minimum(np.minimum(R,G),B)-95)/60,0,1)*(IY>.385)*(IY<.563)*(abs(IX-.5)<.13); m=np.clip(bl(cv2.dilate(m.astype(np.float32),np.ones((5,5),np.uint8)),3),0,1); flow=(m,0*XX,0*XX+150*c[2]**.5,.35)
    if 'v' in fx: # moonlit waterfall: white water slides down and to the right, moon and clouds are outside the area
        m=np.clip((np.minimum(np.minimum(R,G),B)-70)/60,0,1)*(IY>.24)*(IY<.9)*(IX>.17)*(IX<.70)*(IY>.24+.9*(IX-.33)); m=np.clip(bl(m,4)*1.3,0,1); flow=(m,0*XX+55*cz**.5,0*XX+105*cz**.5,.4)
    f=f'{WK}/s{i:03}.mp4'; key=repr((SHOTS[i],n,os.path.getmtime(f'{H}/../pictures/{k}.jpg')))
    if os.path.exists(f) and os.path.exists(f+'.key') and open(f+'.key').read()==key: return f
    leaves=r.rand(26,6); P=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{Hh}','-r','24','-i','-','-vf','eq=contrast=0.97:saturation=0.9,colorbalance=rs=0.015:gs=-0.02:rm=0.02:gm=-0.015,vignette=PI/7,noise=alls=4:allf=t','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',f],stdin=sp.PIPE)
    rn=r.rand(260,6)
    for j in range(n):
        q=j/max(1,n-1); t=j/FPS; e=q-.5; s=1/(1.035+(z*q if z>0 else -z*(1-q))); X=(XX-W/2)*s+W/2; Y=(YY-Hh/2)*s+Hh/2; hx=.8*np.sin(t*.9+ph[0]); hy=.5*np.sin(t*1.1+ph[2])
        X=X+(dx*e*1.6+hx)*near+dx*e*.5+hx*.5; Y=Y+(dy*e*1.6+hy)*near+hy*.5
        if 'w' in fx: X=X+leaf*(1.8*np.sin(t*1.5+XX*.006+YY*.011+ph[3])+.9*np.sin(t*2.7+XX*.017+ph[4])); Y=Y+leaf*.8*np.sin(t*1.9+XX*.01+ph[5])
        if 'f' in fx: X=X+hot*(3*np.sin(t*9+YY*.09)+2*np.sin(t*14+YY*.05+1)); Y=Y+hot*2.5*np.sin(t*7+XX*.05+YY*.03)
        rm=lambda x,y:cv2.remap(im,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)
        o=rm(X,Y)
        if flow is not None: # two overlapping copies slide with the current and fade into each other, so the loop is not seen
            m,vx,vy,per=flow; mm=cv2.remap(m,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR); w=0
            for h in (0,.5): p=(t/per/2+h)%1; g=1-abs(2*p-1); d=(p-.5)*per*2; w=w+g*rm(X-vx*d*mm,Y-vy*d*mm)
            o=o*(1-mm[...,None])+w*mm[...,None]
        if 'f' in fx: fl=.06*np.sin(t*8.1+ph[6])+.04*np.sin(t*13.7+ph[7])+.03*np.sin(t*21+ph[8]); o*=(1+fl*(.35*glow+.1))[...,None]
        if 'm' in fx: u=int(t*16+i*97)%W; u2=int(t*27+i*41)%W; A=np.clip(.6*MIST[:,u:u+W]+.4*MIST[::-1,u2:u2+W]-.42,0,1)*(1-D)*.6; o=o*(1-A[...,None])+A[...,None]*np.array([190,200,205],np.float32)*min(1,.35+im.mean()/160)
        if 'n' in fx and k=='20': # thin rain
            l=np.zeros((Hh,W),np.float32)
            for x,y,v,sz,u,_ in rn: yy=int((y*Hh*1.2+t*(1100+500*v))%(Hh*1.2)); xx=int(x*W-yy*.06); cv2.line(l,(xx,yy),(xx-2,yy+int(24+26*sz)),.3+.5*u,1,cv2.LINE_AA)
            o+=bl(l,.8)[...,None]*48
        if 'l' in fx: # dry leaves falling
            for x,y,v,sz,u,w_ in leaves:
                px=(x*W*1.2+t*(30+50*v)+40*np.sin(t*1.6+v*9))%(W*1.2); py=(y*Hh*1.2+t*(50+70*u))%(Hh*1.2); cv2.ellipse(o,(int(px),int(py)),(int(5+8*sz),int((2+4*sz)*(.35+.65*abs(np.sin(t*2.2+w_*7))))),float(360*w_+t*80),0,360,(28,58,110),-1,cv2.LINE_AA)
        if 'h' in fx: # light dust haze drifting
            u=int(t*38+i*71)%W; A=np.clip(MIST[:,u:u+W]-.45,0,1)*(.3+.7*YY/Hh)*.35; o=o*(1-A[...,None])+A[...,None]*np.array([125,160,190],np.float32)
        if 'k' in fx: o*=.42
        if 'd' in fx:
            l=np.zeros((Hh,W),np.float32)
            for x,y,v,sz,u in du: cv2.circle(l,(int((x*W+t*(12+20*v)+14*np.sin(t+v*9))%W),int((y*Hh-t*(6+18*u))%Hh)),1+int(sz*2.2),float(.25+.75*abs(np.sin(t*.7+v*8))),-1,cv2.LINE_AA)
            o+=bl(l,1.5)[...,None]*np.array([90,130,160],np.float32)*.4
        P.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
    P.stdin.close(); assert P.wait()==0; open(f+'.key','w').write(key); return f
def still(i):
    k,a,c=SHOTS[i][:3]; im=cv2.resize(crop(cv2.imread(f'{H}/../pictures/{k}.jpg'),c),(384,161),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{i} p{k} {int(a//60)}:{a%60:04.1f}',(5,14),0,.45,(0,0,0),3,cv2.LINE_AA); cv2.putText(im,f'{i} p{k} {int(a//60)}:{a%60:04.1f}',(5,14),0,.45,(255,255,255),1,cv2.LINE_AA); return im
if __name__=='__main__':
    os.makedirs(WK,exist_ok=True); T=[s[1] for s in SHOTS]+[END]; d=[b-a for a,b in zip(T,T[1:])]; print(len(SHOTS),'shots, longest',round(max(d),2),'end',END); assert max(d)<3.03
    assert not [i for i in range(1,len(SHOTS)) if SHOTS[i][0]==SHOTS[i-1][0] and SHOTS[i][2]==SHOTS[i-1][2]]
    if 'stills' in sys.argv:
        g=[still(i) for i in range(len(SHOTS))]
        for p in range(0,len(g),75): q=g[p:p+75]; q+=[g[0]*0]*(-len(q)%5); cv2.imwrite(f'{WK}/stills{p//75}.jpg',np.vstack([np.hstack(q[j:j+5]) for j in range(0,len(q),5)]))
        sys.exit()
    from multiprocessing import Pool
    for k in sorted({s[0] for s in SHOTS}): depth(k,cv2.imread(f'{H}/../pictures/{k}.jpg'))
    ids=list(map(int,sys.argv[1:])) or range(len(SHOTS))
    for x,f in enumerate(Pool(2).imap_unordered(shot,ids)): print(x+1,f,flush=True)
    if len(ids)==len(SHOTS) or os.path.exists(f'{WK}/s{len(SHOTS)-1:03}.mp4'):
        open(WK+'/l.txt','w').write(''.join(f"file '{WK}/s{i:03}.mp4'\n" for i in range(len(SHOTS)))); sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',WK+'/l.txt','-c','copy',WK+'/pic.mp4'],check=True); print('joined')
