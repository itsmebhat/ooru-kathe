import numpy as np,cv2,sys
W,H=900,1150;N=480;h=np.memmap('h.raw',np.uint8,'r').reshape(-1,H,W);land=np.load('land2.npy');reg=cv2.imread('reg.png');OW,OH=1080,1920
rng=np.random.default_rng(3)
def tile(s,n=1024):
    a=rng.standard_normal((n,n)).astype(np.float32);k=np.fft.fft2(a);f=np.fft.fftfreq(n);r=np.hypot(f[:,None],f[None]);a=np.fft.ifft2(k*np.exp(-(r*s*4)**2)).real.astype(np.float32);return a/a.std()
n1,n2,n3=tile(2.2),tile(6),tile(1.1)
def samp(n,ox,oy,s,cx,cy,sc):
    # world-anchored noise: screen -> grid -> noise px
    M=np.float32([[s/sc,0,(cx-OW/2/sc)*s+ox],[0,s/sc,(cy-OH/2/sc)*s+oy]]);return cv2.warpAffine(n,M,(OW,OH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP)
d=cv2.distanceTransform(1-land,cv2.DIST_L2,5);shore=np.exp(-(np.maximum(d-1,0)/3.2)**2)*(land==0);lsoft=cv2.GaussianBlur(land.astype(np.float32),(0,0),1.1)
lum=cv2.cvtColor(reg,cv2.COLOR_BGR2GRAY)
def view(im,cx,cy,sc,k=1,fl=cv2.INTER_CUBIC):
    M=np.float32([[k/sc,0,(cx-OW/2/sc)*k],[0,k/sc,(cy-OH/2/sc)*k]]);return cv2.warpAffine(im,M,(OW,OH),flags=fl|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
foam=np.zeros((H,W),np.float32)
def frame(i,cx,cy,sc,night,amp=1):
    global foam
    x=(h[i%N].astype(np.float32)-128)/34*amp;xs=cv2.GaussianBlur(x,(0,0),1.0)
    cr=np.clip((xs-1.35)*1.6,0,1)*(land==0);e=np.maximum(cv2.blur(xs*xs,(25,25)),0);sh=shore*np.clip(np.sqrt(e)*1.5-.35,0,1.4)*(.75+.35*xs)
    foam=np.maximum(foam*.93,np.maximum(cr*.9,np.clip(sh,0,1)))
    X=view(xs,cx,cy,sc);F=view(foam,cx,cy,sc);E=np.sqrt(np.maximum(view(e,cx,cy,sc),0));Ls=np.clip(view(lsoft,cx,cy,sc),0,1)
    t=i/30;rip=samp(n1,t*40,t*9,5.2,cx,cy,sc)*.6+samp(n3,-t*22,t*30,5.2,cx,cy,sc)*.45
    X=X+rip*(.05+.075*np.clip(E,0,1.2));gx=cv2.Sobel(X,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(X,cv2.CV_32F,0,1,ksize=3);s=(-gx*.9-gy*.42)*sc*.16
    fn=samp(n1,t*14,t*4,4.2,cx,cy,sc)*.5+samp(n2,t*14,t*4,4.2,cx,cy,sc)*.5;Fm=np.clip((F-.42+fn*.34)*1.5,0,1)*np.clip(F*2.2,0,1);Fm=cv2.GaussianBlur(Fm,(0,0),1);Fm*=.8+.2*np.clip(rip,-1,1)
    col=np.float32([88,68,30])*(1 if not night else .55);sea=col[None,None]*(1+.34*np.clip(X,-1.4,1.9)[...,None])*(1+1.1*np.clip(s,-.5,1.6))[...,None]+np.float32([62,58,44])[None,None]*(np.clip(s-.28,0,2)**1.5)[...,None]*1.5
    sea+= (np.float32([238,240,236])*(1 if not night else .62)-sea)*(np.clip(Fm,0,1)*.8)[...,None]
    R=view(reg,cx,cy,sc,2).astype(np.float32);mu=cv2.GaussianBlur(R,(0,0),2.2);R=np.clip(R+(R-mu)*1.6,0,255);gr=samp(n1,0,0,6,cx,cy,sc)*9;R=(R*np.float32([.72,1.08,1.05])+gr[...,None])*(.92 if not night else .62)
    out=sea+(R-sea)*Ls[...,None];return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='t':
        for j in range(60): frame(j,330,560,1.86,0)
        a=frame(60,350,600,1.86,0)
        for j in range(61,90): frame(j,306,508,3.2,1)
        b=frame(90,320,520,3.2,1);cv2.imwrite('t.jpg',cv2.resize(np.hstack([a,b]),(1080,960)))

    else:
        import os;os.makedirs('bg',exist_ok=True);io=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
        if sys.argv[1]=='a':
            for i in range(-30,262):
                d=max(0,i)/262;im=frame(i+40,335-26*d,528-12*d,2.55+.75*d,1,.5)
                if i>=0: cv2.imwrite(f'bg/{i:04}.jpg',im,[1,93])
        else:
            for i in range(-40,204):
                d=max(0,i)/204;im=frame(i+260 if i+260<480 else 479,350,590-10*d,1.72+.16*d,0,1.12)
                if i>=0: cv2.imwrite(f'bg/{i+258:04}.jpg',im,[1,93])
