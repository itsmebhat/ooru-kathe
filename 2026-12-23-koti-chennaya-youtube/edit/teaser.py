# python3 teaser.py out.mp4 : vertical teaser from the film's own lines and pictures, a new picture every 1-3 s
import cv2,numpy as np,json,os,sys,subprocess as sp
H=os.path.dirname(os.path.abspath(__file__)); UP='/home/claude/work/kc/up/'; WK='/home/claude/work/tz/'; BED='/home/claude/work/kcfilm/bed.wav'; W,Hh,F=1080,1920,30; SR=48000
# film start, film end, subtitle, [(picture, x, y, zoom from, zoom to)]
L=[(0,2.86,'ಒಬ್ಬ ತಾಯಿ ಒಬ್ಬ ರಾಜನ<br>ಜೀವ ಉಳಿಸಿದ್ಲು.',[('vS01',.5,.45,1.0,1.12)]),
(3.13,5.35,'ಆ ರಾಜ ಅವಳಿಗೆ<br>ಒಂದು ಮಾತು ಕೊಟ್ಟ.',[('vS16',.5,.5,1.12,1.0)]),
(5.65,7.64,'ಮತ್ತೆ ಅದನ್ನ ಮುರಿದ.',[('vS02',.5,.35,1.05,1.3)]),
(8.08,10.97,'ಆ ಒಂದು ಮಾತಿನ ಬೆಲೆ<br>ಎಷ್ಟು ಗೊತ್ತಂಟಾ?',[('S03',.74,.8,1.1,1.0)]),
(11.38,13.67,'ಮೂರು ರಾಜ್ಯ, ಒಂದು ಯುದ್ಧ,',[('S74',.55,.5,1.12,1.0)]),
(13.79,15.82,'ಮತ್ತೆ ಅವಳ ಇಬ್ಬರು ಮಕ್ಕಳು.',[('vS04',.5,.4,1.0,1.1)]),
(16.14,16.74,'ಕೋಟಿ.',[('S27',.535,.32,1.45,1.5)]),
(17.31,18.02,'ಚೆನ್ನಯ.',[('S28',.545,.32,1.45,1.5)]),
(222.75,225.17,'ನಮ್ಮ ತಾಯಿಗೆ ನೀವು<br>ಕೊಟ್ಟ ಮಾತು ಎಲ್ಲಿ?',[('S43',.41,.4,1.1,1.3)]),
(357.97,361.0,'ಚೆನ್ನಯ ಹೇಳಿದ, ಅಣ್ಣಾ,<br>ಇವತ್ತು ನೀನು ಬೇಡ.',[('S72',.7,.4,1.05,1.25)]),
(361.08,362.34,'ಮುಂದೆ ನಾನು ಹೋಗ್ತೇನೆ.',[('S72',.33,.4,1.15,1.25)]),
(362.53,363.63,'ಕೋಟಿ ಕೇಳಲಿಲ್ಲ.',[('S73',.505,.5,1.0,1.06)]),
(377.13,379.47,'ಆಗ ಹಿಂದಿನಿಂದ<br>ಒಂದು ಬಾಣ ಬಂತು.',[('vS77',.5,.5,1.0,1.12)]),
(379.57,380.93,'ಕೋಟಿ ತಿರುಗಿ ನೋಡಿದ.',[('vS78',.5,.3,1.05,1.3)]),
(20.46,23.92,'ಆದ್ರೆ ಕೋಟಿಗೆ ಬಾಣ ಬಿಟ್ಟದ್ದು<br>ಯಾರು ಅಂತ ಗೊತ್ತಂಟಾ?',[('vS05',.5,.45,1.0,1.1),('S05',.33,.38,1.2,1.4)])]
PRE,POST=.06,.26; END=3.4
def pcm(f,af='anull'): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
p1=pcm(H+'/../voice/part1_full.mp3'); V=np.concatenate([p1,np.zeros(SR//2,np.float32),pcm(H+'/../voice/part2_full.mp3')]); B=pcm(BED)
T=0;shots=[];subs=[];vo=[];mark={}
for n,(a,b,s,P) in enumerate(L):
    nx=L[n+1][0] if n+1<len(L) else 1e9; post=POST if not(0<nx-b<POST) else nx-b-.01
    pre=PRE if a>PRE else 0
    if n and 0<=a-L[n-1][1]<PRE+.02: pre=.0
    if n in(12,): post=.12
    if n==14: post=.5
    x=V[int((a-pre)*SR):int((b+post)*SR)].copy(); k=int(.02*SR); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); d=len(x)/SR
    mark[n]=T; subs.append((T+pre,T+d-.05,s)); vo.append(x)
    for j,p in enumerate(P): shots.append((T+d*j/len(P),T+d*(j+1)/len(P),p))
    T+=d
shots.append((T,T+END,('end',)));ST=T;T+=END;N=round(T*F); print('length',round(T,2),'shots',len(shots),'longest',round(max(b-a for a,b,_ in shots[:-1]),2))
vo=np.concatenate(vo+[np.zeros(int(END*SR)+SR,np.float32)])[:int(T*SR)]; m=B[int(30*SR):int(30*SR)+len(vo)].copy()
i0=int(mark[12]*SR);sl=B[int(377.07*SR):int(381*SR)];k=min(len(sl),len(m)-i0);w=np.ones(k);w[:2400]=np.linspace(0,1,2400);w[-9600:]=np.linspace(1,0,9600);m[i0:i0+k]=m[i0:i0+k]*(1-w)+sl[:k]*w*1.3
m[-SR:]*=np.linspace(1,0,SR); (vo+m*1.25).astype(np.float32).tofile(WK+'a.f32')
f8=__import__('base64').b64encode(open(H+'/fonts/noto-sans-kannada-kannada-800-normal.woff2','rb').read()).decode()
css="<style>@font-face{font-family:K;src:url(data:font/woff2;base64,"+f8+")}body{margin:0;width:1080px;height:1920px;position:relative;font-family:K,'Noto Sans','DejaVu Sans',sans-serif;font-weight:800;color:#fff;text-align:center;text-shadow:0 4px 14px rgba(0,0,0,.9),0 0 5px rgba(0,0,0,.9)}div{position:absolute;left:50px;width:980px}</style>"
pg={f's{i}':f"<div style='top:1210px;font-size:66px;line-height:1.35'>{s}</div>" for i,(_,_,s) in enumerate(subs)}
pg['end']="<div style='top:640px;font-size:112px;line-height:1.25'>ಪೂರ್ತಿ ಕಥೆ<br><span style='color:#f4b63f'>YouTube ನಲ್ಲಿ</span></div><div style='top:1010px;font-size:58px'>▶ Ooru Kathe</div><div style='top:1240px;font-size:44px;line-height:1.4'>ಉತ್ತರ ಗೊತ್ತಂಟಾ? Comment ಮಾಡಿ</div><div style='top:1420px;font-size:28px'>Story scenes made with AI. Voice: AI audio.</div>"
pg['cover']="<div style='top:1040px;font-size:128px;line-height:1.2'>ಕೋಟಿಗೆ ಬಾಣ<br><span style='color:#f4b63f'>ಬಿಟ್ಟದ್ದು ಯಾರು?</span></div>"
json.dump({k:css+v for k,v in pg.items()},open(WK+'p.json','w'))
open(WK+'t.js','w').write("const {chromium}=require('playwright'),fs=require('fs');(async()=>{const P=JSON.parse(fs.readFileSync(process.argv[2])),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});for(const[k,h]of Object.entries(P)){await p.setContent(h);await p.evaluate(()=>document.fonts.load('800 60px K','ಕ'));await p.screenshot({path:process.argv[3]+k+'.png',omitBackground:true})}await b.close()})()")
sp.run(['node',WK+'t.js',WK+'p.json',WK],check=True,env={**os.environ,'NODE_PATH':sp.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip()})
TX={k:cv2.imread(WK+k+'.png',-1) for k in pg}
def put(f,k,o=1):
    a=TX[k]; ys=np.where(a[...,3].any(1))[0]; y0,y1=ys[0],ys[-1]+1; q=a[y0:y1,:,3:]/255.*o; f[y0:y1]=(f[y0:y1]*(1-q)+a[y0:y1,:,:3]*q).astype(np.uint8)
IM={}
def img(k):
    if k not in IM: IM.clear(); IM[k]=cv2.imread(UP+k+'.jpg')
    return IM[k]
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32); vg=np.clip(1.05-.38*(((xx-W/2)/W*1.3)**2+((yy-Hh/2)/Hh*1.1)**2)*2,0,1)*np.interp(yy,[0,1080,1300,1920],[1,1,.72,.55]); VG=cv2.merge([vg.astype(np.float32)]*3)
rg=np.random.RandomState(2); GR=[cv2.merge([rg.normal(0,3,(Hh,W)).astype(np.float32)]*3) for _ in range(4)]
def pic(p,q):
    k,x,y,z0,z1=p; im=img(k); h,w=im.shape[:2]; z=z0+(z1-z0)*q; ch=h/z; cw=ch*W/Hh
    if cw>w: cw=w; ch=cw*Hh/W
    cx=min(max(x*w,cw/2),w-cw/2); cy=min(max(y*h,ch/2),h-ch/2); s=W/cw
    return cv2.warpAffine(im,np.float32([[s,0,W/2-cx*s],[0,s,Hh/2-cy*s]]),(W,Hh),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def frame(n):
    t=n/F; a,b,p=next(s for s in reversed(shots) if t>=s[0]-1e-4)
    if p[0]=='end':
        f=cv2.convertScaleAbs(cv2.GaussianBlur(pic(('vS04',.5,.4,1.05,1.15),(t-a)/(b-a)),(0,0),16),alpha=.38); put(f,'end',min(1,(t-a)/.35)); return cv2.convertScaleAbs(f,alpha=min(1,max(0,(b-t)/.4)))
    f=np.clip(pic(p,(t-a)/(b-a))*VG*1.08+GR[n%4],0,255).astype(np.uint8)
    if p[0]=='vS77' and t-a<.1: f=cv2.addWeighted(f,.6,np.full_like(f,255),.4,0)
    for i,(x,y,_) in enumerate(subs):
        if x<=t<y: put(f,f's{i}',min(1,(t-x)/.12)); break
    return f
if __name__=='__main__':
    c=pic(('vS04',.5,.35,1.0,1.0),0); c=np.clip(c*VG*np.interp(yy,[0,850,1150,1920],[1,1,.55,.35])[...,None],0,255).astype(np.uint8); put(c,'cover'); cv2.imwrite(sys.argv[1].replace('.mp4','_cover.jpg'),c,[1,93])
    S=[cv2.resize(frame(round((a+b)/2*F)),(216,384),interpolation=cv2.INTER_AREA) for a,b,_ in shots]+[cv2.resize(c,(216,384))]
    while len(S)%9: S.append(S[0]*0)
    cv2.imwrite(WK+'sheet.jpg',np.vstack([np.hstack(S[i:i+9]) for i in range(0,len(S),9)]))
    if len(sys.argv)<3:
        P=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{Hh}','-r',str(F),'-i','-','-f','f32le','-ar',str(SR),'-ac','1','-i',WK+'a.f32','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','-ac','2','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=sp.PIPE)
        for n in range(N): P.stdin.write(frame(n).tobytes())
        P.stdin.close(); P.wait()
