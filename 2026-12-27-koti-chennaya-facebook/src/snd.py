import numpy as np,json,wave,subprocess as sp
from scipy.signal import butter,sosfilt
J=json.load(open('tl.json'));SR=48000;E=J['end'];N=int(E*SR);r=np.random.RandomState(5);t=np.arange(N)/SR;db=lambda d:10**(d/20)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);nm=lambda x:x/np.sqrt((x**2).mean()+1e-12)
def env(ch,f=.5):
    e=np.zeros(N)
    for s in J['shots']:
        if ch in s[7]:e[int(s[1]*SR):int(s[2]*SR)]=1
    c=np.arange(0,N,480);w=int(f*100);h=np.hanning(2*w+1);q=np.convolve(np.pad(e[c],w,mode='edge'),h/h.sum(),'valid');return np.interp(np.arange(N),c,q)
o=nm(bp(r.randn(N),40,300))*db(-54)+nm(bp(r.randn(N),700,6500))*env('r')*db(-39)+nm(bp(r.randn(N),150,700))*np.maximum(env('m',1),env('w',1))*db(-42)
tt=np.arange(SR*8)/SR;note=lambda f:sum(np.sin(2*np.pi*f*h*(1+.0004*h)*tt)*np.exp(-tt*(.35+.16*h))/h**1.25 for h in range(1,9))*np.minimum(1,tt/.05)
M=np.zeros(N+SR*9);x=2.9;q=0;sq=(110,146.83,146.83,73.42);ml=(220,196,174.61,146.83,174.61,196)
while x<E-3:
    j=int(x*SR);f=sq[q%4];M[j:j+SR*8]+=note(f)*(1.3 if f<80 else 1)
    if q%8==5:j=int((x+.9)*SR);M[j:j+SR*8]+=.55*note(ml[(q//8)%6])
    x+=1.9 if q%4<3 else 2.6;q+=1
pad=np.sin(2*np.pi*73.42*t)+.6*np.sin(2*np.pi*110.1*t)+.3*np.sin(2*np.pi*146.6*t)
o+=nm(nm(sosfilt(butter(2,1800,'low',fs=SR,output='sos'),M[:N]))+.5*nm(pad))*np.clip((t-2.9)/2,0,1)*np.clip((E-t)/2,0,1)*db(-33)
A=next(s for s in J['shots'] if s[0]=='vS77');C=lambda k:next(s for s in J['shots'] if s[0]==k)
# quiet at the arrow, and through the king's collapse and the brothers' end
def duck(a,b,l,f=.5):
    global o;o*=1-(1-l)*np.clip(np.minimum((t-a+f)/f,(b+f-t)/f),0,1)
duck(A[1],A[2]+2.6,0,.25);duck(98,104.8,.12);duck(116,121.4,.12)
def add(x,s,g):
    j=int(x*SR);s=s[:N-j];o[j:j+len(s)]+=s*db(g)
k=np.arange(int(.9*SR))/SR;th=np.sin(2*np.pi*(48*k+14*(1-np.exp(-k*18))))*np.exp(-k*6);add(.02,th,-15)
w=np.arange(int(.38*SR))/SR;wh=bp(r.randn(len(w)),900,5000)*np.sin(np.pi*w/.38)**2;add(A[1]-.3,wh/abs(wh).max(),-17);add(A[1]+.06,th,-10)
s=wave.open('bed.wav','wb');s.setnchannels(1);s.setsampwidth(2);s.setframerate(SR);s.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes());s.close()
sp.run('ffmpeg -v error -y -i vo.wav -i bed.wav -filter_complex "[0]aresample=48000,loudnorm=I=-15:TP=-2:LRA=9,aresample=48000[v];[v][1]amix=2:duration=longest:normalize=0,alimiter=limit=0.89:level=0[o]" -map [o] -ar 48000 -ac 2 mix.wav',shell=True,check=True)
