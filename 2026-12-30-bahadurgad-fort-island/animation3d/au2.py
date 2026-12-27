import numpy as np,wave,subprocess
from scipy.signal import butter,sosfilt
import re
src=open('au.py').read();D0=src
sr=44100;D=103.6;n=int(D*sr);t=np.arange(n)/sr;R=np.random.default_rng(8);bf=lambda x,k,b='low':sosfilt(butter(2,np.array(k)/(sr/2),b,output='sos'),x)
f=lambda m:440*2**((m-69)/12);L=np.zeros(n);Rr=np.zeros(n)
def pan(s,a,p=0):
    i=int(a*sr);e=min(n,i+len(s));L[i:e]+=s[:e-i]*np.sqrt(.5*(1-p));Rr[i:e]+=s[:e-i]*np.sqrt(.5*(1+p))
def pad(a,l,ch,g=.05):
    x=np.arange(int(l*sr))/sr;e=np.clip(x/.9,0,1)*np.clip((l-x)/.9,0,1)
    for q,m in enumerate(ch):
        for d,p in((-.35,-.7),(.3,.7)):pan(e*g*sum(np.sin(2*np.pi*(f(m)+d)*k*x+q)/k**1.5 for k in range(1,6)),a,p)
PR=[(0,(33,45,52,57)),(4.3,(29,41,48,56)),(8.0,(33,45,51,60)),(10.7,(31,43,50,58)),(15.3,(33,45,52,57)),(18.8,(36,48,55,64)),(22,(38,45,53,62)),(24.6,(33,45,51,60)),(26.9,(29,41,48,57)),(32.2,(33,45,52,60)),(38.2,(31,43,50,59)),(41.8,(29,41,48,57)),(46.5,(33,45,52,57)),(49,(36,48,55,64)),(53.6,(38,45,53,62)),(59.2,(33,45,51,57)),(63.7,(31,43,50,58)),(66.9,(33,45,51,60)),(71.6,(29,41,48,56)),(76.6,(33,45,51,60)),(81.3,(36,48,55,64)),(88,(41,48,57,65)),(93,(43,50,59,67)),(95.7,(41,48,57,65)),(99.8,(36,48,55,67)),(D,())]
for (a,c),(b,_) in zip(PR,PR[1:]):pad(a,b-a+.9,c)
def boom(a,h,g,d,p=0):x=np.arange(int(d*sr))/sr;pan(g*np.sin(2*np.pi*(h*x+20*(1-np.exp(-x*20))/20))*np.exp(-x*(4.5/d*1.2))+g*.25*bf(R.standard_normal(len(x)),180)*np.exp(-x*5)*4,a,p)
for a,b in((.1,10.5),(26.9,34),(46.6,59),(66.9,81)):
    for q in np.arange(a,b,.76):boom(q,43,.17,.35)
for a,g in((.02,.8),(2.75,1),(6.6,1),(8.55,.7),(9.75,1),(11.05,.6),(13.5,1),(14.85,.6),(19.55,.7),(22.05,.7),(24.7,.9),(27,1),(30.45,.6),(33,.8),(38.6,1),(46.9,.8),(52.35,.8),(54.5,.6),(57.95,1),(60.6,.9),(62.4,.8),(64.1,.8),(65.6,.8),(67.35,.7),(67.75,1.1),(70.55,1.2),(82.75,.9),(98.45,.6),(100.9,.7)):boom(a,34,g,1.5)
def wh(a,d,g,p=0,k=3500):m=int(d*sr);s=np.diff(bf(R.standard_normal(m+1),k));pan(s/abs(s).max()*np.hanning(m)*g,a,p)
for i,c in enumerate((2.3,4.38,8.1,10.75,15.45,18.85,21.95,24.6,26.9,28.8,32.25,34.15,38.25,41.85,46.55,49.0,51.15,53.6,55.4,59.25,61.6,63.7,66.95,68.5,71.7,73.5,76.6,81.3,83.7,88.0,92.95,95.7,99.8)):wh(c-.25,.5,.2,(-1)**i*.4)
for a in(3.2,16,16.3,43.1,45,56.1,58.2,60.6,62.5,72.55,72.9,74.5,75.5,75.95,77.5,79.6,84.8,86.3):wh(a,.42,.10,0,5000)   # marker
for a in(15.5,16.9,41.9,71.7,73.55):wh(a,.3,.26,0,7000)      # page turn
# lock
for a,p in((13.42,2300),(13.55,1900),(13.7,2300),(70.55,2300),(70.64,1500)):x=np.arange(int(.08*sr))/sr;pan(.24*np.sin(2*np.pi*p*x)*np.exp(-x*80),a)
# red wall hum
x=np.arange(int(5.8*sr))/sr;h=(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*110.6*x)+.3*np.sign(np.sin(2*np.pi*55*x)))*np.clip(x/.8,0,1)*np.clip((5.7-x)/.3,0,1);pan(bf(h,600)*.10,4.8)
x=np.arange(int(2.1*sr))/sr;fr=620+170*np.sign(np.sin(2*np.pi*1.25*x));pan(bf(np.sin(2*np.pi*np.cumsum(fr)/sr),1500)*np.hanning(len(x))*.06,2.3,.3)
# stone rumble: rise and fall
for a,d,g in((27,1.7,.8),(36.6,1.2,.7),(46.95,1.5,.8),(64.7,1.0,.7),(66.1,.8,.35),(53.8,1.4,.2)):
    x=np.arange(int(d*sr))/sr;s=bf(R.standard_normal(len(x)),220)*5*np.sin(np.pi*np.clip(x/d,0,1))**.7*(.6+.4*np.sign(np.sin(2*np.pi*11*x)));pan(g*.3*s,a)
    for q in np.arange(a,a+d,.09):wh(q,.06,.07*g,R.uniform(-.6,.6),2200)
# drone
x=np.arange(int(4.7*sr))/sr;w=2*np.pi*np.cumsum(185+9*np.sin(2*np.pi*.8*x)+4*np.sin(2*np.pi*5*x))/sr;b=bf(np.sign(np.sin(w))+.7*np.sign(np.sin(w*1.013))+.5*np.sign(np.sin(w*2.02)),[150,1800],'band')*np.interp(x,[0,.4,2,4.4,4.7],[0,1,.8,.6,0]);pan(b*.05,48.9,-.15)
# keyboard ticks for the comment box
for q in np.arange(90.7,91.7,.085):wh(q,.03,.12,0,8000)
KT=[0,8,8.3,10.6,21.9,22.2,24.5,24.8,26.8,27.2,46,49,53,66.9,67.1,68.5,76.5,76.8,79,81,81.5,83.7,88.2,D];KV=[.13,.13,.35,.13,.13,.42,.42,.95,.7,.16,.14,.1,.14,.16,.5,.3,.3,1,.8,.5,.28,.26,.17,.17]
RT=[0,24.4,24.7,26.8,27.1,66.8,67,68.5,76.5,76.8,81.2,81.4,88,88.3,D];RV=[0,0,.9,.9,0,0,.6,.35,.35,1,.9,.45,.45,0,0]
st=np.interp(t,KT,KV);rn=np.interp(t,RT,RV)
for ch,sd in((L,1),(Rr,2)):
    r=np.random.default_rng(sd);w=bf(r.standard_normal(n),700);w/=abs(w).max();sp=bf(r.standard_normal(n),[900,6000],'band');sp/=abs(sp).max();ra=bf(r.standard_normal(n),3500,'high');ra/=abs(ra).max();sw=.5+.5*np.sin(2*np.pi*t/3.1+sd*.7);wi=bf(r.standard_normal(n),[250,700],'band');wi/=abs(wi).max()
    ch+=st*(w*.75*(.4+.6*sw)+sp*.34*sw**2+wi*.3*(.6+.4*np.sin(t*1.3)))+ra*.10*rn
def crash(a,g,p):x=np.arange(int(1.6*sr))/sr;pan(g*bf(R.standard_normal(len(x)),2600)*np.clip(x/.12,0,1)*np.exp(-x*2.6),a,p)
for a,p in((25,-.4),(25.9,.3),(76.8,-.4),(77.6,.3),(78.5,-.1)):crash(a,.5,p)
def thunder(a,g,p):
    x=np.arange(int(3*sr))/sr;c=bf(R.standard_normal(len(x)),3200)*np.exp(-x*14)*.8+bf(R.standard_normal(len(x)),130)*3.2*np.exp(-x*1.5)*(1+.5*np.sin(2*np.pi*5*x)*np.exp(-x));pan(g*c,a,p)
for a,g,p in((8.2,.45,.2),(25.1,.6,-.3),(67.05,.6,.3),(69.7,.3,-.4),(76.8,.6,.2),(78.3,.35,-.5),(80.8,.45,.4),(82.7,.25,-.3),(85.8,.2,.4)):thunder(a,g,p)
def bell(a,m,g,p=0):x=np.arange(int(3.4*sr))/sr;pan(g*sum(np.sin(2*np.pi*f(m)*k*x)*np.exp(-x*(1.1+.8*k))/k**1.4 for k in range(1,6)),a,p)
B=[]
for i,(a,c) in enumerate(PR[:-1]):
    b=PR[i+1][0];q=a+.4;j=0
    while q<b-.4:B.append((q,c[(1,3,2,3)[j%4]]+12));q+=1.25 if a<76 else .95;j+=1
B+=[(81.5,64),(81.9,67),(82.3,72),(82.75,76),(93.4,71),(93.9,74),(94.4,79),(94.9,83),(100.9,72),(101.2,76),(101.5,79),(101.9,84)]
for i,(a,m) in enumerate(B):bell(a,m,.10,(-1)**i*.35)
o=np.c_[L,Rr];w=o.copy()
for d,g in((.11,.22),(.19,.2),(.31,.16),(.47,.12)):k=int(d*sr);w[k:]+=g*np.c_[bf(o[:-k,1],2600),bf(o[:-k,0],2600)]
w/=1.0
v=np.frombuffer(subprocess.run('ffmpeg -v error -i ../fort/vo.mp3 -af "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=90:makeup=2" -ac 1 -ar 44100 -f f32le -',shell=True,capture_output=True).stdout,np.float32).astype(float);v=np.r_[v,np.zeros(max(0,n-len(v)))][:n]
env=np.sqrt(bf(v**2,4).clip(0));act=np.clip(env/(np.percentile(env,80)*.5),0,1);act=bf(act,3).clip(0,1)
rv=np.sqrt((v[env>np.percentile(env,60)]**2).mean());rm=np.sqrt((w**2).mean());v*=.19/rv;w=np.tanh(w*.085/rm*1.0)
o=w*(1-.58*act)[:,None]*.95+v[:,None];o*=(np.clip(t/.01,0,1)*np.clip((D-t)/.4,0,1))[:,None];o=np.tanh(o*1.15);o*=.93/abs(o).max();W=wave.open('mix2.wav','wb');W.setnchannels(2);W.setsampwidth(2);W.setframerate(sr);W.writeframes((o*32767).astype(np.int16).tobytes());W.close();print('ok')
