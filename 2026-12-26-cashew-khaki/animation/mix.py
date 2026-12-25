# voice_raw.mp3 (timing untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (snap, splash, glup, ding, click, step are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=108.2; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=load('../voice/voice_raw.mp3'); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.5); fx['snap']=rn.normal(size=len(t))*np.exp(-t*45)+.8*np.sin(2*np.pi*180*t)*np.exp(-t*16)+.5*np.sin(2*np.pi*2300*t)*np.exp(-t*14)
t=T(1.0); fx['splash']=low(rn.normal(size=len(t)),7)*np.minimum(t*18,1)*np.exp(-t*4.2)
t=T(.2); fx['glup']=tone(230+520*(t/.2)**2,t)*np.sin(np.pi*t/.2)
t=T(.4); fx['burp']=tone(np.full(len(t),105.)-40*t,t)*(.6+.4*np.sign(np.sin(2*np.pi*31*t)))*np.sin(np.pi*t/.4)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(.05); fx['click']=rn.normal(size=len(t))*np.exp(-t*160)
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(.3); fx['whistle']=tone(1500+260*np.sin(2*np.pi*3.3*t),t)*np.sin(np.pi*t/.3)
t=T(1.0); fx['plate']=(np.sin(2*np.pi*1750*t)+.6*np.sin(2*np.pi*2890*t))*np.exp(-t*3)*(.5+.5*np.sin(2*np.pi*(9+8*t)*t))
C=[('impact',.05,.8),('bass_impact',2.05,.9),('zoom_whoosh',2.95,.7),('whoosh',5.0,.6),('pop',5.4,.8),('ding',5.9,.5),('whoosh',6.3,.6),('whistle',7.6,.7),('whistle',7.85,.7),('pop',8.3,.7),('impact',10.4,.7),('pop',12.0,.7),('ding',12.7,.4),('zoom_whoosh',13.1,.7),('impact',13.25,.9),('pop',14.0,.7),('whoosh',15.45,.6),('pop',15.7,.7),('impact',16.0,.7),('splash',17.3,.35),('pop',19.1,.6),('pop',19.5,.8),('whoosh',20.2,.5),('pop',21.7,.6),('reveal',22.65,.4),('impact',25.4,.9),('step',26.5,1),('step',26.7,1),('step',26.9,1),('step',27.1,1),('ding',27.45,.8),('ding',27.7,.6),('pop',28.7,.9),('whoosh',30.4,.6),('pop',31.2,.8),('ding',32.6,.6),('bass_impact',35.0,.9),('pop',36.5,.7),('whoosh',37.25,.6),('impact',38.2,.7),('pop',38.95,.6),('whoosh',40.0,.5),('glup',41.33,.9),('impact',41.35,.8),('splash',42.3,.6),('pop',42.4,.6),('splash',43.5,.7),('impact',44.85,.8),('whoosh',45.8,.6),('ding',47.0,.8),('pop',47.05,.7),('impact',48.4,.8),('splash',48.95,.35),('pop',50.4,.8),('pop',50.75,.8),('glup',51.8,.9),('glup',52.15,.8),('splash',52.72,.7)]
C+=[('click',53.6+i*.2,1.3) for i in range(4)]+[('metallic_riser',53.5,.4),('bass_impact',54.6,1),('reveal',54.62,.6),('whoosh',55.62,.5),('pop',57.2,.4),('step',58.0,1.2),('step',58.1,1.2),('step',58.4,1.2),('impact',58.3,.8),('pop',59.7,.6),('pop',60.9,.8),('whoosh',61.9,.6),('impact',62.7,.9),('whistle',62.95,.5),('pop',63.95,.8),('ding',65.0,.7),('ding',65.25,.7),('bass_impact',65.8,.9),('impact',66.9,.8),('pop',68.5,.8),('pop',69.6,.6)]+[('pop',72.5+i*.16,.6) for i in range(4)]+[('impact',74.05,.9),('ding',74.2,.5),('whoosh',76.55,.6),('reveal',76.8,.5),('pop',77.9,.6),('whoosh',79.9,.6),('impact',81.2,.6),('pop',83.5,.7)]+[('pop',x,.9) for x in (84.4,85.15,86.05,86.95,87.85)]+[('ding',88.8,.5),('pop',91.15,.8),('bass_impact',92.0,.9),('ding',92.1,.6),('pop',92.9,.7),('impact',93.88,.8),('zoom_whoosh',95.2,.6),('whistle',95.75,.8),('impact',96.0,.9),('whoosh',97.0,.6),('pop',97.4,.8),('impact',98.3,.8),('whoosh',99.35,.5),('pop',99.7,.7),('pop',101.3,.9),('pop',101.8,.9),('pop',102.9,.6),('whoosh',103.75,.6),('pop',104.7,.7),('pop',105.7,.7),('impact',106.85,.7),('pop',107.1,.7)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
