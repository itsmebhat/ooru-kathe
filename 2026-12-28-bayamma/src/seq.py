import cv2,numpy as np,torch,subprocess,math
from PIL import Image,ImageDraw,ImageFont
from transformers import AutoImageProcessor,AutoModelForDepthEstimation
W,H,F=1080,1920,30
I='depth-anything/Depth-Anything-V2-Small-hf';p=AutoImageProcessor.from_pretrained(I);m=AutoModelForDepthEstimation.from_pretrained(I);torch.set_num_threads(2)
K='/root/.fonts/NotoSansKannada-Black.ttf'; A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
Y=(255,208,64);C=(255,250,235);R=(255,110,80)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vig=np.clip(1.12-.55*(((xx-540)/900)**2+((yy-900)/1300)**2),.45,1)[...,None]
rng=np.random.default_rng(3); P=rng.random((60,5))
def ease(x): x=min(max(x,0),1); return 1-(1-x)**4
def back(x): x=min(max(x,0),1)-1; return 1+2.7*x**3+1.7*x**2
def text(txt,f,size,cx,cy,col):
    ft=ImageFont.truetype(f,size); im=Image.new('L',(W,H),0); ImageDraw.Draw(im).text((cx,cy),txt,font=ft,fill=255,anchor='mm'); a=np.array(im).astype(np.float32)/255
    s=cv2.GaussianBlur(np.roll(a,10,0),(0,0),16); return a,s,np.array(col[::-1],np.float32),(cx,cy)
def shot(img,box,dur,cam,texts,occ=None):
    im=cv2.imread(img); x,y,w=box; h=int(w*H/W); im=cv2.resize(im[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_LANCZOS4)
    with torch.inference_mode(): d=m(**p(images=Image.fromarray(im[...,::-1]),return_tensors='pt')).predicted_depth[0].numpy()
    d=cv2.resize(((d-d.min())/(d.max()-d.min())).astype(np.float32),(W,H)); ds=cv2.GaussianBlur(cv2.dilate(d,np.ones((61,61))),(0,0),48)
    mk=None
    if occ: a,b=[float(np.median(d[q[1]:q[3],q[0]:q[2]])) for q in occ]; mk=cv2.GaussianBlur(np.clip((d-(b+(a-b)*.4))/((a-b)*.25),0,1),(0,0),1.5); print(img,'fg',a,'bg',b)
    cx,cy,z0,z1,sw=cam; T=[(text(*q[:6]),)+tuple(q[6:]) for q in texts]; N=int(dur*F)
    for i in range(N):
        t=i/(N-1); z=(z0+(z1-z0)*t)*(1+.09*(ds-ds.mean())*t); sx=(ds-.4)*sw*math.sin(t*3.2-.6)
        X=((xx-cx)/z+cx+sx).astype(np.float32); Yy=((yy-cy)/z+cy).astype(np.float32)
        fr=cv2.remap(im,X,Yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32); oc=cv2.remap(mk,X,Yy,cv2.INTER_LINEAR) if mk is not None else None
        fr=fr*vig
        for (a,s,col,c),st,mode in T:
            k=(i/F-st)
            if k<0: continue
            sc={'pop':.6+.4*back(k/.3),'still':1.,'rise':.93+.07*ease(k/.4)}[mode]+.02*t; al=min(k/.12+.15,1) if mode!='still' else 1; M=cv2.getRotationMatrix2D(c,(1.6*math.sin(k*42)*math.exp(-k*5) if mode=='pop' else 0),sc)
            aa=cv2.warpAffine(a,M,(W,H))*al; ss=cv2.warpAffine(s,M,(W,H))*al*.8
            if oc is not None and mode!='rise': aa=aa*(1-oc); ss=ss*(1-oc)
            fr=fr*(1-ss[...,None]); fr=fr*(1-aa[...,None])+col*aa[...,None]
        du=np.zeros((H,W),np.float32)
        for a,b,c,e,s in P: cv2.circle(du,(int((a*W+30*math.sin(t*3+e*6))%W),int((b*H-t*90*(.4+c))%H)),int(1+c*3),.2+.4*e,-1,cv2.LINE_AA)
        yield (fr+cv2.GaussianBlur(du,(0,0),1.6)[...,None]*np.array([120,190,240],np.float32))
S=[shot('A_fixed.png',(0,0,1152),3.2,(560,740,1.0,1.10,24),[('ಬಾಯಮ್ಮ',K,212,540,468,Y,0,'still'),('= MOUTH AMMA?!',A,138,540,1330,C,1.2,'rise')],((540,600,640,720),(300,250,700,400))),
 shot('shop.png',(60,0,665),3.0,(330,1120,1.0,1.16,26),[('ಪರ್ಬುಲೆ!',K,235,540,560,Y,.25,'pop'),('TEN RUPEES BALANCE!',A,122,540,1700,C,1.1,'rise')]),
 shot('throne.png',(45,5,665),3.2,(520,980,1.14,1.0,26),[('LORD',A,470,540,430,Y,.35,'pop'),('ಪ್ರಭು',K,170,540,1690,C,1.3,'rise')],((480,900,600,1200),(80,560,200,800))),
 shot('A_fixed.png',(300,450,660),2.4,(540,560,1.0,1.12,10),[('SO WHO IS SHE?',A,150,540,1560,C,.3,'rise')]),
 shot('young_smile.png',(0,0,940),4.0,(560,300,1.05,1.0,14),[('ELDER SISTER',A,190,540,1540,Y,.7,'rise'),('ಅಕ್ಕ',K,190,540,1755,C,1.7,'rise')])]
ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 18 -pix_fmt yuv420p seq.mp4'.split(),stdin=subprocess.PIPE)
prev=None; n=0
for j,s in enumerate(S):
    L=14 if j==4 else 5; hold=prev
    for i,fr in enumerate(s):
        if hold is not None and i<L:
            u=(i+1)/(L+1); fr=hold*(1-u)+fr*u
            if j==4: fr=fr+70*math.sin(u*math.pi)
        ff.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes()); last=fr; n+=1
    prev=last; print(j,n,flush=True)
ff.stdin.close(); ff.wait()
