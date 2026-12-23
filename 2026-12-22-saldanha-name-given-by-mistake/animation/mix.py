# voice_raw.mp3 + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (hammer, sea, buzzer, splash, ding are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=92.47; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
v=load('../voice/voice_raw.mp3'); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
t=T(.45); fx['drum']=np.sin(2*np.pi*(78*t+26*(1-np.exp(-t*30))/30*4))*np.exp(-t*11)+.25*rn.normal(size=len(t))*np.exp(-t*70)
t=T(.5); fx['ding']=(np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*2640*t)+.3*np.sin(2*np.pi*3710*t))*np.exp(-t*11)
def lowpass(x,k): return np.convolve(x,np.ones(k)/k,'same')
t=T(1.0); fx['splash']=lowpass(rn.normal(size=len(t)),7)*np.minimum(t*18,1)*np.exp(-t*4.2)
t=T(.16); fx['clink']=(np.sin(2*np.pi*2900*t)+.7*np.sin(2*np.pi*4130*t))*np.exp(-t*32)
t=T(.22); fx['knock']=(np.sin(2*np.pi*(190*t+22*(1-np.exp(-t*60))/60*8))+.5*np.sin(2*np.pi*610*t)*np.exp(-t*50))*np.exp(-t*24)+.25*lowpass(rn.normal(size=len(t)),3)*np.exp(-t*90)
t=T(.62); fx['buzz']=np.tanh(3*np.sin(2*np.pi*118*t)+1.5*np.sin(2*np.pi*121*t))*((t<.24)|(t>.32))*np.minimum(1,(.62-t)*30)
C=[('knock',a,1.1) for a in (.42,1.02,1.62,2.22,2.82)]+[('knock',3.55,1.4),('pop',2.55,.6),('pop',4.0,.6),('zoom_whoosh',5.7,.8)]+[('whoosh',6.5,.5),('pop',7.1,.8),('pop',8.2,.7),('zoom_whoosh',9.7,.8),('impact',11.1,.8)]
C+=[('splash',10.4,.35),('splash',12.5,.35),('splash',14.6,.35),('impact',15.8,.7),('pop',16.1,.6),('whoosh',17.0,.5),('pop',17.8,.8),('whoosh',18.6,.35),('whoosh',19.4,.35),('whoosh',20.1,.6),('ding',20.5,.4),('buzz',22.45,.35),('zoom_whoosh',23.1,.8)]
C+=[('pop',23.4+i*.147,.55) for i in range(14)]+[('reveal',25.7,.8),('pop',26.55,.7),('impact',26.95,.6),('ding',28.2,.5),('pop',28.45,.7),('zoom_whoosh',29.2,.8),('impact',30.95,.9),('splash',32.9,.4),('zoom_whoosh',33.95,.8),('impact',35.2,.8),('splash',36.4,.35)]+[('pop',37.75+i*.12,.35) for i in range(14)]+[('pop',38.55,.8)]
C+=[('zoom_whoosh',40.05,.8),('whoosh',41.05,.5),('knock',41.42,.8),('knock',41.75,1.2),('knock',42.35,1.2),('knock',42.95,1.4),('buzz',43.4,.75),('whoosh',44.3,.5),('pop',45.25,.7),('impact',45.5,.6),('impact',46.15,.8),('zoom_whoosh',46.3,.8),('impact',48.62,.9),('whoosh',49.6,.5),('whoosh',50.55,.6),('impact',51.12,.9)]
C+=[('zoom_whoosh',51.95,.8),('pop',53.05,.8),('whoosh',54.0,.5),('reveal',54.4,.7),('pop',54.5,.7),('pop',56.1,.7),('zoom_whoosh',57.8,.8),('ding',58.58,.6),('pop',59.0,.8),('whoosh',60.05,.8),('reveal',61.0,.8),('pop',61.15,.7)]
C+=[('zoom_whoosh',62.1,.8),('pop',62.9,.7),('zoom_whoosh',63.7,.7),('splash',64.6,.3),('pop',65.05,.7),('splash',66.3,.3),('zoom_whoosh',67.1,.7),('pop',68.3,.7),('impact',69.62,.9),('whoosh',71.25,.5),('impact',71.77,.9),('zoom_whoosh',72.9,.8),('impact',73.85,.6),('whoosh',74.5,1),('whoosh',75.6,.5),('pop',77.7,.9)]
C+=[('zoom_whoosh',78.7,.8),('splash',80.0,.3),('pop',79.95,.7)]+[('pop',82.1+i*.24,.8) for i in range(4)]+[('ding',83.3,.5),('zoom_whoosh',83.95,.8),('pop',85.0,.8),('pop',85.7,.8),('pop',86.45,.7),('pop',86.81,.7),('pop',87.17,.7)]+[('pop',88.2+i*.4,.7) for i in range(4)]+[('ding',89.85,.5),('knock',90.75,1.3),('reveal',90.8,.7)]
bed=np.zeros(D)
# soft sea wash under the sea scenes
q=np.arange(D)/SR; wash=lowpass(rn.normal(size=D),25)*(.55+.45*np.sin(q*1.5)); env=np.zeros(D)
for a,b in ((0,5.9),(9.8,23.3),(29.5,52),(62.2,67.2),(78.8,92.47)): env=np.maximum(env,np.clip(np.minimum(q-a+(.4 if a==0 else 0),b-q)/.4,0,1))
bed+=wash/np.abs(wash).max()*env*.03
for n,a0,g in C:
    x=fx[n]; x=x/(np.abs(x).max()+1e-9)*.13*g*({'ding':.5,'clink':.45,'buzz':.6}.get(n,1)); a=int(a0*SR)
    if n=='metallic_riser': x=x[-int(1.2*SR):]*np.linspace(0,1,min(len(x),int(1.2*SR)))
    x=x[:D-a]; bed[a:a+len(x)]+=x
def rms(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice dB',rms(out),'effects dB',rms(bed))
y=np.clip(out+bed,-.98,.98)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True)
