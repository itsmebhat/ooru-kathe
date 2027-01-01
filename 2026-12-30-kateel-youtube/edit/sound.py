# soft river, birds, lamp crackle, faint bee, room tone, low music after the hook. All made here, nothing downloaded -> $WK/bed.wav. Whole video
import numpy as np,os,wave
from scipy.signal import butter,sosfilt,lfilter
from film import SHOTS,END
SR=48000; N=int(END*SR); r=np.random.RandomState(5); t=np.arange(N)/SR; db=lambda d:10**(d/20); WK=os.environ.get('WK','/tmp/kf')
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x); norm=lambda x:x/np.sqrt((x**2).mean()+1e-12)
slow=lambda s,a,b:np.interp(t,np.arange(int(END/s)+3)*s,r.uniform(a,b,int(END/s)+3))
def env(ks,f=.7):
    e=np.zeros(N)
    for i,s in enumerate(SHOTS):
        if s[0] in ks: e[int(s[1]*SR):int((SHOTS[i+1][1] if i+1<len(SHOTS) else END)*SR)]=1
    q=e[::480]; w=int(f*100); h=np.hanning(2*w+1); q=np.convolve(np.pad(q,w,mode='edge'),h/h.sum(),'same')[w:-w]; return np.interp(t,np.arange(len(q))*.01,q)
def stereo(m): return np.stack([m(),m()],1)
out=stereo(lambda:norm(bp(r.randn(N),40,300))*db(-54))
river=stereo(lambda:norm(norm(bp(r.randn(N),180,900))*slow(.7,.6,1.2)+.45*norm(bp(r.randn(N),900,4200))*slow(.35,.4,1.3)))
out+=river*(db(-47)+(db(-35)-db(-47))*env(('05','18','19'),1.2)+(db(-41)-db(-47))*env(('37',)))[:,None]
# birds: short whistled calls, far away, left and right, out of the demon's hall
be=.25+.75*env(('31','01','05','04','06','13','14','17','40','23'),.8); be*=1-env(('25','26','29','30','09','20','39','18','36','07','08','21','03','34','35'),.5); b=np.zeros((N,2)); T=.9
while T<END-1.5:
    f0=r.choice([2300,2700,3200,3600]); pan=r.uniform(.15,.85); g=r.uniform(.4,1)
    for j in range(r.randint(2,5)):
        d=r.uniform(.07,.16); u=np.arange(int(d*SR))/SR; f=f0*(1+r.uniform(-.12,.18)*u/d+.03*np.sin(2*np.pi*28*u)); s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.hanning(len(u))*g*r.uniform(.6,1); i=int((T+j*r.uniform(.16,.24))*SR); b[i:i+len(s)]+=s[:N-i,None]*[1-pan,pan]
    T+=r.uniform(1.3,3)
wet=b.copy()
for d,g in((.09,.4),(.17,.28),(.29,.18),(.43,.1)): n=int(d*SR); wet[n:]+=b[:-n,::-1]*g     # outdoor echo
out+=wet*be[:,None]*db(-37)
c=np.zeros(N); i=r.randint(0,N,int(END*8)); c[i]=r.exponential(1,len(i)); c=np.tanh(norm(bp(lfilter([1],[1,-.985],c*r.choice([-1,1],N)),500,6000))*.6)*db(-43); out+=(c*env(('02','25','26','29','30','09','20'),.4))[:,None]
out+=(norm(bp(r.randn(N),60,300))*env(('25','26','29','30'),.4)*db(-46))[:,None]
f=165+6*slow(.4,-1,1); p=2*np.pi*np.cumsum(f)/SR; out+=(norm(sum(np.sin(p*h)/h for h in range(1,7)))*(.6+.4*np.sin(2*np.pi*1.3*t))*env(('01',),.5)*db(-46))[:,None]
T0=lambda a,b,f=.5: np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1)
sw=sum(norm(sum(np.sin(2*np.pi*np.cumsum(fr*(1+.02*slow(.3,-1,1)))/SR*h)/h for h in range(1,6)))*slow(.5,.3,1) for fr in (148,163,171,187,204)); sw=norm(sw)
out+=(sw*(T0(313.3,317.4,1.5)*db(-38)+T0(317.2,323.2,.8)*db(-31)+T0(337.2,340,.6)*db(-34)))[:,None]
# wind over the dry land and the battlefield; night insects for the moon and the Yakshagana; rain for the homa after Nandini comes
out+=(norm(bp(r.randn(N),150,700))*slow(3,.4,1.2)*env(('07','08','10','21','11','27','22','36'),1.2)*db(-41))[:,None]
cr=sum(np.sin(2*np.pi*f_*t+p_)*np.clip(np.sin(2*np.pi*v_*t+p_),0,1)**2*np.clip(np.sin(2*np.pi*w_*t+p_*2)+.35,0,1) for f_,v_,w_,p_ in ((4150,31,.83,0),(4480,27,.61,2),(3820,35,.47,4))); out+=(norm(cr)*env(('39','18','03','34'),.8)*db(-45))[:,None]
out+=(norm(bp(r.randn(N),700,6500))*slow(2.5,.75,1.1)*T0(155.6,158.2,.6)*db(-39))[:,None]
# music: slow low plucked D, only after "ಮಾರಾಯ್ರೆ?" (14.25)
M=np.zeros(N+SR*12); tt=np.arange(SR*10)/SR; note=lambda f:sum(np.sin(2*np.pi*f*h*(1+.0004*h)*tt)*np.exp(-tt*(.32+.16*h))/h**1.25 for h in range(1,9))*np.minimum(1,tt/.05); T=14.7; q=0
while T<END-1:
    f=(73.42,110,146.83,146.83)[q%4]; i=int(T*SR); M[i:i+SR*10]+=note(f)*(1.3 if q%4==0 else .9)
    if q%8==5: j=int((T+.9)*SR); M[j:j+SR*10]+=.5*note((220,196,174.61,146.83,174.61,196)[(q//8)%6])
    T+=2.6 if q%4==3 else 1.9; q+=1
pad=(np.sin(2*np.pi*73.42*t)+.6*np.sin(2*np.pi*110.1*t)+.3*np.sin(2*np.pi*146.6*t))*slow(5,.5,1)
out*=db(3)
m=sosfilt(butter(2,1800,'low',fs=SR,output='sos'),M)[:N]; k=slice(int(15*SR),N); m=m/np.sqrt((m[k]**2).mean())+.5*norm(pad); out+=(m*np.clip((t-14.6)/2,0,1)*(1-T0(311.3,324,1.2))*(1-T0(235.3,241,1)*.7)*db(-37))[:,None]
out*=(np.minimum(1,t/.3)*np.clip((END-t)/.6,0,1))[:,None]
w=wave.open(WK+'/bed.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes()); w.close()
