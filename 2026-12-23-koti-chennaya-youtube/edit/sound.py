# rain, night insects, fire, wind, room tone and a low drone, all generated here (nothing downloaded) -> WK/bed.wav
import numpy as np,os,film,wave
from scipy.signal import butter,sosfilt,lfilter
SR=48000; END=film.END; N=int(END*SR); r=np.random.RandomState(5); mv={k:m for k,m,_ in [(c[0],c[2],0) for c in film.C]}
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x).astype(np.float32); db=lambda d:10**(d/20)
def env(keys,f=1.0):
    e=np.zeros(N,np.float32)
    for k,a,_,b in film.T:
        if keys(k): e[int(a*SR):int(b*SR)]=1
    c=np.arange(0,N,480); q=e[c]; w=int(f*100); q=np.convolve(np.pad(q,w,mode='edge'),np.hanning(w*2+1)/np.hanning(w*2+1).sum(),'same')[w:-w]; return np.interp(np.arange(N),c,q).astype(np.float32)
fx=lambda ch:(lambda k:bool(mv[k]) and ch in mv[k][3]); norm=lambda x:x/np.sqrt((x**2).mean()+1e-12)
wh=lambda:r.randn(N).astype(np.float32); slow=lambda s,a,b:np.interp(np.arange(N),np.linspace(0,N,int(END/s)+2),r.uniform(a,b,int(END/s)+2)).astype(np.float32)
HOOK=(); out=norm(bp(wh(),40,300))*db(-56)                                            # room tone
out+=norm(bp(wh(),700,6500))*slow(2.5,.75,1.1)*env(lambda k:k in HOOK or fx('r')(k))*db(-41)             # rain
out+=norm(bp(wh(),150,700))*slow(3,.3,1.2)*env(lambda k:fx('w')(k) or fx('m')(k),1.4)*db(-45)            # wind
NIGHT=('S01','S09','S25','S36','S48','S54','S55','S71','S86'); t=np.arange(N)/SR              # insects
cr=sum(np.sin(2*np.pi*f*t+p)*np.clip(np.sin(2*np.pi*v*t+p),0,1)**2*np.clip(np.sin(2*np.pi*w*t+p*2)+.35,0,1) for f,v,w,p in((4150,31,.83,0),(4480,27,.61,2),(3820,35,.47,4))).astype(np.float32); out+=norm(cr)*env(lambda k:k in NIGHT)*db(-48)
c=np.zeros(N,np.float32); i=r.randint(0,N,int(END*9)); c[i]=r.exponential(1,len(i)); c=lfilter([1],[1,-.985],c*r.choice([-1,1],N)).astype(np.float32)   # fire
out+=(np.tanh(norm(bp(c,500,7000))*db(-46)/.035)*.035+norm(bp(wh(),60,350))*db(-50))*env(lambda k:fx('f')(k) or k=='S01',.6)
# music: a slow plucked drone in low D, starting only after the hook
M=np.zeros(N+SR*12,np.float32); s0=next(a for k,a,_,b in film.T if k=='S06')+.8; t0=s0; q=0; tt=np.arange(SR*10)/SR
note=lambda f:(sum(np.sin(2*np.pi*f*h*(1+.0004*h)*tt)*np.exp(-tt*(.32+.16*h))/h**1.25 for h in range(1,9))*np.minimum(1,tt/.05)).astype(np.float32)
B={f:note(f) for f in(73.42,110.0,146.83,174.61,196.0,220.0)}; seq=(110,146.83,146.83,73.42); mel=(220,196,174.61,146.83,174.61,196)
while t0<END-5:
    f=seq[q%4]; g=1 if f!=73.42 else 1.3; j=int(t0*SR); M[j:j+SR*10]+=B[min(B,key=lambda z:abs(z-f))]*g
    if q%8==5: z=B[min(B,key=lambda z:abs(z-mel[(q//8)%6]))]; j=int((t0+.9)*SR); M[j:j+SR*10]+=.55*z
    t0+=1.9 if q%4<3 else 2.6; q+=1
M=M[:N]; pad=(np.sin(2*np.pi*73.42*t)+.6*np.sin(2*np.pi*110.1*t)+.3*np.sin(2*np.pi*146.6*t)).astype(np.float32)*slow(9,.3,1)
m=norm(norm(sosfilt(butter(2,1800,'low',fs=SR,output='sos'),M))+.5*norm(pad)).astype(np.float32); f=np.clip((t-s0)/5,0,1)*np.clip((END-t)/4,0,1)*(1+.6*np.clip((t-film.T[-1][1]-1)/2,0,1)); out+=m*f.astype(np.float32)*db(-37)
q=next((a,b) for k,a,_,b in film.T if k=='S77'); out*=1-np.clip(np.minimum((t-q[0]+.2)/.25,(q[1]+.9-t)/.6),0,1).astype(np.float32) # silence at the arrow
w=wave.open(film.WK+'/bed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes()); w.close(); print('bed',END,'peak',abs(out).max())
