# voice_raw.mp3 (timing untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (clang, thud, creak, splash, thunder, coin, ding, click, step are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=82.2; SFX='../../video-tools/reel-pipeline/sfx/'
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
t=T(1.6); fx['clang']=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in ((410,1,3),(1130,.8,3.6),(1910,.6,5),(2870,.4,7),(4300,.25,11)))+rn.normal(size=len(t))*np.exp(-t*70)
t=T(.8); fx['thud']=tone(95*np.exp(-t*3)+38,t)*np.exp(-t*6)+.3*low(rn.normal(size=len(t)),30)*np.exp(-t*9)
t=T(1.0); f=150+90*np.sin(2*np.pi*.9*t)+25*np.sin(2*np.pi*7*t); fx['creak']=np.sign(tone(f,t))*(.5+.5*np.sin(2*np.pi*23*t))*np.sin(np.pi*t); fx['creak']=low(fx['creak'],9)
t=T(1.8); fx['thunder']=low(rn.normal(size=len(t)),60)*np.minimum(t*30,1)*np.exp(-t*2.2)*(1+.5*np.sin(2*np.pi*5*t))
t=T(.35); fx['coin']=(np.sin(2*np.pi*2100*t)+.7*np.sin(2*np.pi*3350*t))*np.exp(-t*13)
t=T(3.9); fx['rain']=np.diff(rn.normal(size=len(t)+1))*np.minimum(t*2,1)*np.minimum((3.9-t)*2,1)
C=[('clang',.24,1.6),('bass_impact',.24,.8),('whoosh',1.05,.5),('pop',3.7,.5),('pop',3.95,.5),('pop',4.2,.5),('impact',5.85,.5),('pop',6.1,.5),('pop',6.95,.8),('zoom_whoosh',7.9,.7),('impact',8.85,.9)]
C+=[('whoosh',9.62,.6),('whoosh',10.05,.4),('impact',12.0,.7),('pop',13.12,.6),('coin',13.2,.5),('pop',14.02,.6),('whoosh',14.92,.6),('pop',15.65,.6),('whoosh',16.35,.5),('ding',16.62,.6),('impact',16.64,.6)]+[('whoosh',a,.5) for a in (17.54,17.8,18.15)]+[('step',18.9+i*.33,.25) for i in range(8)]+[('impact',19.4,.8)]
C+=[('creak',21.85,.45),('reveal',22.0,.6),('coin',22.05,.6),('coin',22.25,.4)]+[('step',22.9+i*.1,.6) for i in range(6)]+[('creak',23.8,.4),('pop',24.3,.5),('thud',25.76,1.8),('zoom_whoosh',26.72,.6),('coin',27.0,.6),('coin',27.4,.4),('impact',28.0,.6)]
C+=[('impact',28.8,.6),('whoosh',29.6,.5),('pop',30.1,.6),('impact',30.6,.8),('whoosh',31.32,.5),('coin',32.8,.8),('impact',32.82,.6),('whoosh',33.68,.4)]+[('step',34.2+i*.52,.45) for i in range(6)]+[('pop',35.8,.4),('click',39.0,1.5),('pop',39.2,.7),('impact',39.85,.8)]
C+=[('impact',40.36,.6),('pop',40.9,.5),('bass_impact',41.82,.8),('ding',41.85,.4),('creak',43.0,.5),('splash',43.75,1.7),('impact',43.9,.7),('splash',45.08,.6),('pop',45.25,.5),('whoosh',46.42,.5),('pop',46.55,.5),('pop',47.55,.7)]
C+=[('creak',48.7,.8),('creak',49.4,.6),('pop',49.9,.6),('metallic_riser',50.65,.6),('pop',50.8,.4),('bass_impact',51.8,1),('clang',51.82,.55),('zoom_whoosh',53.48,.6),('rain',53.55,.35),('thunder',55.1,1.5),('impact',56.0,.7),('impact',56.9,.7)]
C+=[('whoosh',57.46,.6),('pop',58.1,.6),('pop',58.7,.7),('whoosh',59.92,.5),('pop',60.15,.6),('impact',60.55,.6)]+[('pop',a,.8) for a in (62.5,63.45,64.15,65.15,66.25)]+[('whoosh',a,.35) for a in (61.9,64.9,66.65)]+[('whoosh',67.06,.6),('pop',67.45,.6),('impact',69.55,.6),('impact',70.35,.7)]
C+=[('impact',71.08,.5),('coin',71.4,.4),('ding',72.15,.6),('coin',72.95,.4),('ding',73.25,.6),('pop',74.15,.7),('whoosh',75.26,.5)]+[('pop',75.4+i*.2,.55) for i in range(5)]+[('zoom_whoosh',76.7,.5),('coin',77.0,.5),('coin',77.7,.6),('coin',78.4,.6),('impact',78.9,.6),('pop',79.25,.8)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
