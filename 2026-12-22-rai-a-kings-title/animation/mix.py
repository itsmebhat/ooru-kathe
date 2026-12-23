# voice_raw.mp3 (one pause shortened by 0.1 s, speed untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (snap, splash, glup, ding, click, step are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=86.0; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=load('../voice/voice_raw.mp3'); a,b,f=int(5.60*SR),int(5.70*SR),int(.01*SR); v=np.concatenate([v[:a]*np.r_[np.ones(a-f),np.linspace(1,0,f)],v[b:]*np.r_[np.linspace(0,1,f),np.ones(len(v)-b-f)]]);  # the 0.69 s pause becomes 0.59 s
D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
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
t=T(.09); chirp1=np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.09); fx['chirp']=np.concatenate([np.r_[chirp1,np.zeros(int(.045*SR))] for _ in range(3)])   # cricket
t=T(.5); fx['crack']=fx['snap'][:len(t)]*.7+np.sin(2*np.pi*3100*t)*np.exp(-t*20)+.6*np.sin(2*np.pi*4700*t)*np.exp(-t*26)
t=T(.9); fx['train']=low(rn.normal(size=len(t)),5)*(.5+.5*np.sign(np.sin(2*np.pi*7*t)))*np.sin(np.pi*t/.9)
C=[('pop',.72,.7),('pop',2.12,.7),('glup',3.0,.6),('glup',3.35,.4),('impact',3.9,.5),('pop',4.45,.9),('pop',4.62,.5),('bass_impact',6.0,1),('ding',6.12,.5),('whoosh',6.88,.6),('pop',7.35,.7),('pop',8.68,.9),('whoosh',9.92,.5),('pop',10.98,.7),('metallic_riser',11.12,.5),('crack',12.22,1.8),('bass_impact',12.24,.8),('impact',12.85,.8)]
C+=[('zoom_whoosh',13.86,.8),('train',14.2,.8),('impact',14.6,.7),('whoosh',15.42,.6),('pop',15.6,.6),('pop',16.4,.5),('impact',17.42,.7),('pop',17.98,.9),('ding',18.2,.7),('bass_impact',18.22,.7),('impact',19.05,.6),('whoosh',20.03,.6),('impact',20.2,.6),('whoosh',21.48,.6),('impact',21.65,.6),('pop',22.36,.6),('pop',23.0,.6)]
C+=[('whoosh',24.4,.6),('whoosh',25.3,.5),('impact',25.8,.7),('ding',25.85,.4),('whoosh',26.46,.6),('pop',27.95,.7),('bass_impact',28.74,1),('impact',29.82,.9),('ding',29.85,.5),('whoosh',31.18,.6),('click',31.85,1)]+[('click',32.0+i*.09,.45) for i in range(14)]+[('ding',a,.6) for a in (33.3,33.98,34.68)]+[('impact',a,.6) for a in (33.3,33.98,34.68)]+[('ding',34.9+i*.09,.25) for i in range(5)]
C+=[('whoosh',35.36,.5),('impact',35.5,.6),('whoosh',36.42,.5),('pop',36.5,.8),('pop',37.1,.8),('pop',37.75,.6),('whoosh',38.4,.6),('pop',38.6,.7),('impact',39.48,.8),('whoosh',40.45,.5),('bass_impact',40.78,1.2),('impact',40.95,.7),('zoom_whoosh',41.55,.8),('snap',41.8,.9),('impact',41.86,1),('zoom_whoosh',42.96,.8),('train',43.15,.7),('impact',44.3,.8)]
C+=[('whoosh',45.08,.5),('pop',45.35,.6),('reveal',45.75,.6),('whoosh',46.78,.6),('pop',47.1,.8),('impact',48.25,.9),('ding',48.3,.5),('whoosh',48.95,.6),('pop',49.4,.7),('whoosh',52.38,.4),('pop',52.5,.7),('impact',53.95,.6),('click',54.75,.8),('click',54.95,.8),('click',55.15,.8),('impact',55.52,.8)]+[('chirp',a,.8) for a in (55.95,56.3,56.72,57.6)]
C+=[('pop',57.25,.7),('whistle',58.2,.5),('whistle',58.7,.4),('whoosh',58.9,.4),('impact',59.15,.7),('whoosh',60.4,.6),('pop',60.75,.6),('ding',61.8,.8),('impact',61.88,.6)]+[('impact',a,.55) for a in (63.14,64.44,65.2,65.84)]+[('pop',a,.6) for a in (63.14,64.44,65.2,65.84)]+[('pop',67.6,.6)]+[('ding',68.35+i*.09,.3) for i in range(4)]
C+=[('whoosh',69.25,.6),('reveal',70.4,.6),('impact',70.48,.6),('whoosh',71.65,.4),('reveal',72.45,.5),('impact',72.62,.6),('whoosh',74.55,.6),('pop',74.75,.7),('pop',75.5,.6),('whoosh',76.42,.6),('pop',77.2,.6),('pop',77.92,.8),('snap',78.1,1.6),('bass_impact',78.12,.9),('pop',78.7,.6)]+[('pop',a,.6) for a in (79.75,80.1,80.4,80.65)]+[('whoosh',81.25,.6),('impact',81.4,.6)]+[('pop',81.95+i*.14,.6) for i in range(3)]+[('impact',83.12,.8),('pop',83.4,.8),('ding',83.45,.4)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
