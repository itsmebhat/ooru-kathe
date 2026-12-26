import numpy as np,wave
from scipy.signal import butter,sosfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
sr=44100;w=wave.open('v44.wav');v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
C0,C1,PAD=28.65,30.32,.2;SH=C1-C0-PAD;i,j=int(C0*sr),int(C1*sr);f=int(.012*sr)
a=v[:i].copy();a[-f:]*=np.linspace(1,0,f);b=v[j:].copy();b[:f]*=np.linspace(0,1,f);v=np.concatenate([a,np.zeros(int(PAD*sr)),b])
D=89.1-SH;n=int(D*sr);v=np.pad(v,(0,max(0,n-len(v))))[:n]
N=lambda t:t if t<C0 else t-SH
t=np.arange(n)/sr;r=np.random.default_rng(3);lp=lambda x,k:sosfilt(butter(2,k/(sr/2),output='sos'),x)
sea=lp(r.standard_normal(n),520);sea/=abs(sea).max();sea*=.34*(.55+.45*np.sin(2*np.pi*t/5.6))
dr=sum(q*np.sin(2*np.pi*h*t) for h,q in((55,.5),(82.4,.28),(110.3,.14)))
kx=[0,2,14,19,38,42,53,59.7,60.8,67.3,72.7,75.2,80,88,89.1];ky=[0,.17,.2,.14,.15,.24,.2,.3,.14,.18,.32,.2,.16,.14,0]
dr*=np.interp(t,[N(x) for x in kx],ky)
bed=sea+dr
bed*=np.interp(t,[0,.6]+[N(x) for x in(38.6,39,42,42.4,59.7,59.88,60.65,61.4,87.6,89)],[0,1,1,1.5,1.5,.8,1,0,0,.9,.9,0])
env=uniform_filter1d(maximum_filter1d(abs(v),int(.15*sr)),int(.2*sr));bed*=1-.38*np.clip(env/.25,0,1)
fx=np.zeros(n)
def hit(a,h=62,g=.5,d=.5):
    i=int(N(a)*sr);m=int(d*sr);x=np.arange(m)/sr;s=g*np.sin(2*np.pi*(h*x+18*(1-np.exp(-x*22))/22))*np.exp(-x*8);e=min(n,i+m);fx[i:e]+=s[:e-i]
def sw(a,d=.5,g=.11):
    i=int(N(a)*sr);m=int(d*sr);s=np.diff(lp(r.standard_normal(m+1),3800));s=s/abs(s).max()*np.hanning(m)*g;fx[i:i+m]+=s
hit(.12,50,.45)
for a in(14.4,25.1,27.75,30.35,32.5,38.75,45.2,49.4,60.62,63.1,67.5,83.3): hit(a,48,.33)
for a in(19.7,19.95,20.2): hit(a,90,.2,.3)
hit(13.0,42,.6,1);hit(53.5,42,.6,1);hit(59.9,38,.85,1.2);hit(72.75,40,.75,1.2);hit(80.6,44,.5,.9);hit(31.35,48,.4)
for a in(15.2,26,28.3,30.7,33.7,39.4,40.3,47.9,49.9,50.8,55.9,61.8,66,66.3,69.2,84,84.3): sw(a)
for a in(68.3,68.46,68.62): sw(a,.4,.16)
v*=.8/abs(v).max();o=v+bed*.8+fx*.75;o=np.tanh(o*1.05);o*=.94/abs(o).max()
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype(np.int16).tobytes());w.close();print(D)
