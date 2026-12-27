import numpy as np,wave
from scipy.signal import butter,sosfilt
sr=44100;D=17.4;n=int(D*sr);t=np.arange(n)/sr;R=np.random.default_rng(8);bf=lambda x,k,b='low':sosfilt(butter(2,np.array(k)/(sr/2),b,output='sos'),x)
f=lambda m:440*2**((m-69)/12);L=np.zeros(n);Rr=np.zeros(n)
def pan(s,a,p=0):
    i=int(a*sr);e=min(n,i+len(s));L[i:e]+=s[:e-i]*np.sqrt(.5*(1-p));Rr[i:e]+=s[:e-i]*np.sqrt(.5*(1+p))
def pad(a,l,ch,g=.05):
    x=np.arange(int(l*sr))/sr;e=np.clip(x/.9,0,1)*np.clip((l-x)/.9,0,1)
    for q,m in enumerate(ch):
        for d,p in((-.35,-.7),(.3,.7)):pan(e*g*sum(np.sin(2*np.pi*(f(m)+d)*k*x+q)/k**1.5 for k in range(1,6)),a,p)
for a,l,c in((0,5,(33,45,52,57)),(4.5,4.4,(29,41,48,56)),(8.5,5.1,(33,45,51,60)),(13.2,4.2,(36,48,55,64))):pad(a,l,c)
def boom(a,h,g,d,p=0):x=np.arange(int(d*sr))/sr;pan(g*np.sin(2*np.pi*(h*x+20*(1-np.exp(-x*20))/20))*np.exp(-x*(4.5/d*1.2))+g*.25*bf(R.standard_normal(len(x)),180)*np.exp(-x*5)*4,a,p)
for a in np.arange(.1,8.4,.76):boom(a,43,.20,.35)
boom(.02,38,.9,1.6);boom(2.95,34,1.1,1.6);boom(5.65,36,1.0,1.5);boom(7.02,31,1.2,1.8);boom(8.62,30,1.2,2)
def wh(a,d,g,p=0,k=3500):m=int(d*sr);s=np.diff(bf(R.standard_normal(m+1),k));pan(s/abs(s).max()*np.hanning(m)*g,a,p)
for a,d,g in((2.35,.5,.25),(4.5,.6,.3),(6.85,.4,.25),(8.2,.7,.45),(10.2,2.2,.22),(13.2,.5,.25),(3.15,.45,.12),(13.95,.6,.12),(14.5,.4,.12)):wh(a,d,g)
# red wall hum
x=np.arange(int(4*sr))/sr;h=(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*110.6*x)+.3*np.sign(np.sin(2*np.pi*55*x)))*np.clip(x/.8,0,1)*np.clip((3.9-x)/.3,0,1);pan(bf(h,600)*.13,4.7)
# siren far away
x=np.arange(int(2.1*sr))/sr;fr=620+170*np.sign(np.sin(2*np.pi*1.25*x));s=bf(np.sin(2*np.pi*np.cumsum(fr)/sr),1500)*np.hanning(len(x))*.07;pan(s,2.5,.3)
# sea, wind, rain
st=np.interp(t,[0,8.45,8.8,11,12.6,13.3,17.4],[.13,.13,1,.85,.5,.24,.34])
for ch,sd in((L,1),(Rr,2)):
    r=np.random.default_rng(sd);w=bf(r.standard_normal(n),700);w/=abs(w).max();sp=bf(r.standard_normal(n),[900,6000],'band');sp/=abs(sp).max();ra=bf(r.standard_normal(n),3500,'high');ra/=abs(ra).max();sw=.5+.5*np.sin(2*np.pi*t/3.1+sd*.7)
    wi=bf(r.standard_normal(n),[250,700],'band');wi/=abs(wi).max();ch+=st*(w*.75*(.4+.6*sw)+sp*.34*sw**2+wi*.3*(.6+.4*np.sin(t*1.3)))+ra*.11*np.interp(t,[0,8.5,8.9,13,13.4,17.4],[0,0,1,1,.5,.5])
def crash(a,g,p):x=np.arange(int(1.6*sr))/sr;pan(g*bf(R.standard_normal(len(x)),2600)*np.clip(x/.12,0,1)*np.exp(-x*2.6),a,p)
for a,p in((8.9,-.4),(9.7,.3),(10.4,-.1)):crash(a,.5,p)
def thunder(a,g,p):
    x=np.arange(int(3*sr))/sr;c=bf(R.standard_normal(len(x)),3200)*np.exp(-x*14)*.8+bf(R.standard_normal(len(x)),130)*3.2*np.exp(-x*1.5)*(1+.5*np.sin(2*np.pi*5*x)*np.exp(-x));pan(g*c,a,p)
for a,g,p in((8.76,.55,.2),(10.3,.3,-.5),(11.6,.45,.4),(15.65,.35,-.3),(16.8,.2,.4)):thunder(a,g,p)
for a,p in((13.27,2300),(13.35,1500)):x=np.arange(int(.08*sr))/sr;pan(.3*np.sin(2*np.pi*p*x)*np.exp(-x*80),a)
def bell(a,m,g,p=0):x=np.arange(int(3.4*sr))/sr;pan(g*sum(np.sin(2*np.pi*f(m)*k*x)*np.exp(-x*(1.1+.8*k))/k**1.4 for k in range(1,6)),a,p)
for i,(a,m) in enumerate(((.7,69),(1.9,72),(4.8,68),(6.2,72),(13.5,64),(14.3,67),(15.2,72),(15.8,76),(16.3,79))):bell(a,m,.15,(-1)**i*.35)
o=np.c_[L,Rr];w=o.copy()
for d,g in((.11,.22),(.19,.2),(.31,.16),(.47,.12)):k=int(d*sr);w[k:]+=g*np.c_[bf(o[:-k,1],2600),bf(o[:-k,0],2600)]
o=np.tanh(w*.85);o*=(np.clip(t/.02,0,1)*np.clip((D-t)/.45,0,1))[:,None];o*=.92/abs(o).max();W=wave.open('mix.wav','wb');W.setnchannels(2);W.setsampwidth(2);W.setframerate(sr);W.writeframes((o*32767).astype(np.int16).tobytes());W.close();print('ok')
