# Original dark cinematic ambient bed (drone + pulsing ostinato), copyright-free.
import numpy as np, soundfile as sf, sys
dur=float(sys.argv[1]); out=sys.argv[2]; seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
sr=44100; n=int(dur*sr); t=np.arange(n)/sr; rng=np.random.default_rng(seed)
def env_swell(p): return 0.6+0.4*np.sin(2*np.pi*t/p)
root=[73.42,65.41,82.41,69.30][seed%4]  # D2/C2/E2/C#2
drone=sum(np.sin(2*np.pi*root*m*t+rng.uniform(0,6))*a for m,a in [(1,.5),(1.5,.25),(2,.3),(3,.12),(4.01,.06)])*env_swell(19)
pad=sum(np.sin(2*np.pi*root*2*r*t+rng.uniform(0,6)*1.0+0.3*np.sin(2*np.pi*0.1*t))*0.12 for r in [1,1.189,1.498,1.782])*env_swell(13)
bpm=96; step=60/bpm/2; notes=[1,1,1.189,1,1.498,1,1.335,1.189]
ost=np.zeros(n)
for k in range(int(dur/step)):
    s=int(k*step*sr); L=int(step*sr*0.9)
    if s+L>n: break
    f=root*4*notes[k%len(notes)]; tt=np.arange(L)/sr
    tone=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt))*np.exp(-tt*7)
    ost[s:s+L]+=tone*0.22
ost*=np.clip((t-4)/8,0,1)  # ostinato enters after 4s, builds
pulse=np.sin(2*np.pi*root/2*t)*0.25*(0.5+0.5*np.sign(np.sin(2*np.pi*(bpm/60)*t)))*np.exp(-((t*bpm/60)%1)*4)
x=drone+pad+ost+pulse
x+=np.convolve(x,np.exp(-np.arange(int(0.25*sr))/(0.08*sr))*0.002,mode="same")
x/=np.max(np.abs(x))*1.1
fade=int(2*sr); x[:fade]*=np.linspace(0,1,fade); x[-fade:]*=np.linspace(1,0,fade)
sf.write(out,np.stack([x,np.roll(x,int(0.012*sr))],1),sr)
