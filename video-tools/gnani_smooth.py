import pyworld as pw,numpy as np,soundfile as sf,sys
def sm(x,w):
    k=np.hanning(w+2)[1:-1]; k/=k.sum(); return np.convolve(np.pad(x,w//2,'edge'),k,'valid')
def run(i,o,w=31,amp=True):
    y,sr=sf.read(i); y=y.astype(np.float64); f,t=pw.harvest(y,sr,f0_floor=75,f0_ceil=380); f=pw.stonemask(y,f,t,sr); sp=pw.cheaptrick(y,f,t,sr); ap=pw.d4c(y,f,t,sr); g=f.copy(); v=f>0
    e=np.flatnonzero(np.diff(np.r_[0,v.astype(int),0])).reshape(-1,2)
    for a,b in e:
        if b-a<9: continue
        l=np.log(f[a:b]); med=np.array([np.median(l[max(0,k-4):k+5]) for k in range(len(l))]); W=min(w,(b-a)//2*2-1); g[a:b]=np.exp(sm(med,W))
    if amp:
        for a,b in e:
            if b-a<21: continue
            E=np.log(sp[a:b].sum(1)+1e-12); d=np.clip(sm(E,13)-E,-.7,.7); sp[a:b]*=np.exp(d)[:,None]
    z=pw.synthesize(g,sp,ap,sr); z*=min(1,.95/abs(z).max()); sf.write(o,z,sr)
for n in ('Bhat','Belthangady','Barkur'): run(f'w_{n}.wav',f's_{n}.wav')
