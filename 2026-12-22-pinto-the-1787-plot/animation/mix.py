# voice_raw.mp3 (only the CUTS are taken out) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (paper, marker, thump, step, chew, crickets are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=75.48; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
CUTS=[]
v=load('../voice/voice_raw.mp3')
for a,d in sorted(CUTS,reverse=True): v=np.concatenate([v[:int(a*SR)],v[int((a+d)*SR):]])
D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.42); n=rn.normal(size=len(t)); fx['page']=(n-low(n,9))*np.sin(np.pi*np.minimum(t/.42,1))**1.5*(.6+.4*np.sin(2*np.pi*31*t))
t=T(.5); n=rn.normal(size=len(t)); fx['scrib']=(n-low(n,4))*np.abs(np.sin(2*np.pi*7*t))*np.exp(-t*1.5)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(.05); fx['click']=rn.normal(size=len(t))*np.exp(-t*160)
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(.14); fx['pin']=(np.sin(2*np.pi*190*t)+.5*rn.normal(size=len(t)))*np.exp(-t*50)
t=T(.35); fx['stamp']=(np.sin(2*np.pi*(80+70*np.exp(-t*40))*t)+.5*rn.normal(size=len(t))*np.exp(-t*60))*np.exp(-t*16)
t=T(.12); n=rn.normal(size=len(t)); fx['chew']=(n-low(n,5))*np.sin(np.pi*t/.12)
t=T(3.0); fx['cricket']=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*22*t)>.2)*(np.sin(2*np.pi*1.4*t)>0)*np.sin(np.pi*t/3)
t=T(.6); fx['squeak']=tone(330+90*np.sin(2*np.pi*6*t),t)*np.sin(np.pi*t/.6)*.6
import re
C=[]
for a,k in re.findall(r"^ \[([\d.]+),'(\w+)'",open('scenes.js').read(),re.M)[1:]:
    a=float(a); C.append({'open':('zoom_whoosh',a,.6),'slam':('impact',a,.7),'fall':('page',a,1.1)}.get(k,('whoosh',a,.55)))
C+=[('click',.05,1.2),('impact',.06,.6),('scrib',2.45,.7),('pop',5.05,.6),('click',7.78,1.3),('impact',7.8,.5),('ding',9.45,.35)]
C+=[('cricket',10.4,.22),('cricket',12.6,.2),('pop',11.5,.5),('click',13.5,1.2),('pop',14.0,.5),('impact',15.62,.8),('pop',17.42,.6)]
C+=[('page',18.8,.9)]+[('page',20.3+i*.35,.7) for i in range(6)]+[('stamp',20.9,1.0),('stamp',21.75,1.1),('squeak',22.1,.28)]
C+=[('scrib',24.1+i*.45,.8) for i in range(4)]+[('impact',25.62,.7),('impact',26.3,.6)]
C+=[('whoosh',27.4,.6),('pin',28.72,1.1),('pop',28.06,.6)]+[('step',30.0+i*.42,.7) for i in range(4)]+[('pop',32.0,.5),('pin',32.65,.8),('metallic_riser',32.1,.45),('bass_impact',33.45,.8)]
C+=[('impact',35.2,.7),('squeak',35.45,.35),('pop',35.4,.6)]+[('step',37.2+i*.185,1.0) for i in range(13)]+[('impact',38.25,.7)]
C+=[('chew',40.0+i*.21,.55) for i in range(8)]+[('impact',41.7,.6),('bass_impact',42.12,.7)]
C+=[('pin',43.2+i*.026,.55) for i in range(47)]+[('impact',44.45,.7)]+[('pop',45.2+i*.05,.35) for i in range(17)]+[('ding',46.2,.5)]
C+=[('whoosh',48.3,.6),('stamp',48.72,1.5),('bass_impact',48.72,.8),('pop',50.2,.4)]+[('page',51.75+i*.36,.6) for i in range(9)]+[('impact',53.92,.5)]
C+=[('metallic_riser',55.72,.55),('bass_impact',56.84,.9),('pop',56.96,.6),('pop',57.08,.6),('pop',57.9,.6)]+[('step',58.05+i*.15,.6) for i in range(6)]+[('ding',58.35,.4)]
C+=[('impact',59.1,.4),('impact',61.95,.8),('squeak',61.0,.3)]+[('pin',63.2+i*.24,.8) for i in range(3,9)]+[('pin',68.2,1.0),('pin',69.18,1.0),('pin',69.72,1.0),('impact',70.55,.4),('stamp',71.9,.8),('pop',73.65,.6),('ding',74.0,.35)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
