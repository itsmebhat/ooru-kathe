# voice_raw.mp3 (only the CUTS are taken out) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (stamp, paper, waves, rain, wood, bell are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=102.95; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
CUTS=[(57.92,.05),(84.15,.3)]
v=load('../voice/voice_raw.mp3')
for a,d in sorted(CUTS,reverse=True): v=np.concatenate([v[:int(a*SR)],v[int((a+d)*SR):]])
D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.42); n=rn.normal(size=len(t)); fx['page']=(n-low(n,9))*np.sin(np.pi*np.minimum(t/.42,1))**1.5*(.6+.4*np.sin(2*np.pi*31*t))
t=T(.3); fx['stamp']=(np.sin(2*np.pi*(90+60*np.exp(-t*40))*t)+.45*rn.normal(size=len(t))*np.exp(-t*60))*np.exp(-t*20)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(.2); fx['wood']=(np.sin(2*np.pi*230*t)+.6*np.sin(2*np.pi*510*t)+.3*rn.normal(size=len(t)))*np.exp(-t*30)
t=T(.05); fx['click']=rn.normal(size=len(t))*np.exp(-t*160)
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(.6); fx['scrib']=(lambda n:(n-low(n,4)))(rn.normal(size=len(t)))*np.abs(np.sin(2*np.pi*6*t))*np.exp(-t*1.2)
t=T(3.2); n=low(rn.normal(size=len(t)),14); fx['wave']=n*np.sin(np.pi*t/3.2)**2*(.7+.3*np.sin(2*np.pi*.6*t))
t=T(3.0); n=rn.normal(size=len(t)); fx['rain']=(n-low(n,3))*np.minimum(t*3,1)*np.minimum((3.0-t)*3,1)
t=T(1.4); fx['chime']=sum(np.where(t>k*.09,np.sin(2*np.pi*f*t)*np.exp(-np.maximum(t-k*.09,0)*4),0) for k,f in enumerate([784,988,1175,1568]))
import re
SC=re.findall(r"^SC\(([\d.]+),'(\w+)'",open('scenes.js').read(),re.M); C=[]
for a,k in SC[1:]:
    a=float(a)
    if k=='fly': C.append(('zoom_whoosh',a,.75))
    elif k=='flip': C.append(('page',a+.05,1.0))
    elif k=='slide': C.append(('whoosh',a,.6))
# every stamp title thumps, every tag pops
for a in re.findall(r"stampT\([^;]*?,t,([\d.]+)",open('scenes.js').read()):
    if float(a)>0: C.append(('stamp',float(a),.9))
for a in re.findall(r"ltag\('[^;]*?,t,([\d.]+)",open('scenes.js').read()): C.append(('pop',float(a),.6))
W=[('wave',a,.55) for a in (0,2.9,5.8,11.8,14.6,17.4,31.8,34.6,39.2,81.0,96.0,98.6,100.7)]
C+=W+[('stamp',.02,1.0),('step',6.75,.9),('step',7.6,.9),('pop',2.2,.4),('wood',7.98,1.2),('whoosh',8.25,.5),('page',10.5,1.1),('pop',11.9,.7),('pop',12.9,.7),('pop',13.86,.7),('impact',19.9,1.2),('stamp',20.5,1.0),('pop',21.8,.5)]
C+=[('stamp',27.7,1.2),('scrib',30.0,.8),('scrib',30.6,.7),('wood',36.12,1.2),('ding',38.07,.6),('chime',43.5,.5),('whoosh',44.5,.7),('pop',45.0,.7),('wood',50.17,1.1),('whoosh',53.1,.6),('pop',53.8,.5),('whoosh',54.75,.7),('wood',56.15,.9)]
C+=[('rain',59.8,.4),('rain',61.0,.3),('wood',64.97,1.0),('wood',65.64,1.0),('ding',68.9,.4),('ding',70.15,.5),('pop',74.8,.5)]+[('step',71.4+i*.75,.7) for i in range(5)]
C+=[('wood',76.78,1.2)]+[('wood',77.65+i*.17,.5) for i in range(10)]+[('impact',78.82,.7),('whoosh',81.0,.5),('whoosh',83.05,.5),('whoosh',84.8,.5),('impact',85.7,.7),('pop',87.4,.5),('pop',87.6,.5)]
C+=[('page',92.35+i*.24,.45) for i in range(8)]+[('pop',98.95,.8),('ding',99.3,.4),('stamp',101.35,1.0)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
