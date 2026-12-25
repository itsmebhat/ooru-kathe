# voice_raw.mp3 (timing untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (snap, splash, glup, ding, click, step are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=98.05; SFX='../../video-tools/reel-pipeline/sfx/'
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
C=[('impact',.05,.8),('impact',1.6,.8),('whoosh',2.9,.6),('pop',3.4,.6),('pop',5.0,.6),('whoosh',6.9,.6),('pop',7.6,.8),('reveal',9.0,.3),('impact',11.0,.6),('pop',11.9,.6),('pop',13.7,.7),('whoosh',15.2,.6),('impact',16.4,.6),('whoosh',17.9,.4),('impact',19.5,.5),('whistle',20.4,.4),('pop',20.3,.5),('pop',21.7,.7),('pop',23.2,.7),('glup',23.9,.8),('burp',24.5,.5),('whoosh',25.05,.4),('zoom_whoosh',27.85,.7),('bass_impact',29.4,.9),('pop',30.4,.7),('whoosh',31.55,.6),('ding',32.6,.8),('ding',32.9,.8),('impact',34.3,.6),('whoosh',35.65,.5),('pop',35.7,.7),('pop',36.9,.7),('bass_impact',39.3,.8),('impact',39.8,.9),('pop',40.2,.5),('pop',41.3,.8),('impact',41.9,.7),('impact',44.5,.8),('zoom_whoosh',45.75,.8),('bass_impact',46.3,1)]
C+=[('pop',47.9+i*.22,.6) for i in range(7)]+[('impact',49.1,.7),('whoosh',50.1,.6)]+[('click',51.0+i*.285,1.2) for i in range(5)]+[('impact',53.3,1),('ding',53.6,.3),('whoosh',54.45,.6),('pop',55.3,.7),('pop',56.7,.6),('ding',58.2,.6),('reveal',59.4,.5),('whoosh',61.8,.6),('impact',63.4,.7),('whoosh',64.15,.6),('pop',64.2,.7),('pop',65.7,.7),('whoosh',67.1,.6),('pop',67.9,.7),('pop',69.3,.7),('impact',70.6,.6),('ding',71.3,.4),('zoom_whoosh',72.0,.9),('bass_impact',72.7,1),('impact',74.2,.8),('glup',75.6,.6),('pop',77.0,.7),('metallic_riser',79.2,.6),('reveal',80.3,.7),('snap',81.5,1.6),('bass_impact',81.52,1),('zoom_whoosh',81.7,.8),('impact',82.5,.7),('whoosh',83.45,.4),('reveal',88.6,.5),('whoosh',90.65,.5),('pop',90.7,.6),('pop',92.6,.7),('whoosh',93.45,.6),('pop',94.0,.6),('pop',96.0,.8),('impact',96.85,.7),('pop',97.15,.7)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
