# voice_raw.mp3 (timing untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (ding, scribble, chisel, step, stamp, skid, wave, roll, blip, shimmer are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=95.6; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=load('../voice/voice_raw.mp3'); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(.16); fx['scribble']=(lambda q:q-low(q,9))(rn.normal(size=len(t)))*np.sin(np.pi*t/.16)*(.6+.4*np.sin(2*np.pi*38*t))
t=T(.12); fx['chisel']=np.sin(2*np.pi*2100*t)*np.exp(-t*60)+.8*np.sin(2*np.pi*3350*t)*np.exp(-t*75)+.5*rn.normal(size=len(t))*np.exp(-t*140)
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(.32); fx['stamp']=np.sin(2*np.pi*88*t)*np.exp(-t*17)+.5*rn.normal(size=len(t))*np.exp(-t*70)
t=T(.7); fx['skid']=low(rn.normal(size=len(t)),3)*np.exp(-t*4)*np.minimum(t*30,1)
t=T(1.6); fx['wave']=low(rn.normal(size=len(t)),14)*np.sin(np.pi*t/1.6)**2
t=T(1.3); fx['roll']=low(rn.normal(size=len(t)),5)*np.sin(np.pi*t/1.3)*(.65+.35*np.sin(2*np.pi*17*t))
t=T(.24); fx['blip']=tone(300+260*np.sin(np.pi*t/.24),t)*np.sin(np.pi*t/.24)
t=T(2.2); fx['shimmer']=sum(np.sin(2*np.pi*f*t+f) for f in (1046,1318,1568,2093))*np.sin(np.pi*t/2.2)**2*.4
C=[('wave',.1,.5),('whoosh',.3,.5),('ding',2.5,.35),('wave',3.4,.45),('reveal',5.05,.6),('zoom_whoosh',6.4,.6),('impact',6.72,.6),('pop',7.25,.7),('pop',9.68,.6),('zoom_whoosh',10.5,.7),('impact',11.55,.5),('whoosh',11.9,.4),('whoosh',12.7,.4)]
C+=[('scribble',12.6+i*.2,.8) for i in range(12)]+[('pop',a,.4) for a in (12.75,12.98,13.22,13.5,13.85)]+[('pop',15.7,.7),('whoosh',16.4,.5)]+[('scribble',16.8+i*.3,.35) for i in range(5)]+[('scribble',18.68+i*.17,1) for i in range(5)]
C+=[('zoom_whoosh',19.8,.7),('blip',21.4,.6),('blip',21.68,.6),('blip',22.27,.6),('blip',22.48,.6),('whoosh',23.35,.5)]+[('step',23.7+i*.185,.7) for i in range(13)]+[('skid',26.05,.8),('impact',27.0,.8)]+[('pop',27.95+i*.115,.55) for i in range(9)]+[('reveal',29.35,.5),('pop',30.2,.5),('pop',30.42,.5)]
C+=[('zoom_whoosh',31.0,.7),('impact',31.55,.5)]+[('pop',a,.4) for a in (31.7,31.95,32.2,32.5,32.8)]+[('impact',33.9,.6),('ding',34.75,.5),('bass_impact',34.75,.5),('wave',35.4,.5),('whoosh',36.7,.4),('whoosh',37.6,.4),('zoom_whoosh',38.55,.6)]+[('step',39.35+i*.09,.8) for i in range(5)]
for a in (41.88,42.74,43.58,44.45,45.25): C+=[('chisel',a,.9),('chisel',a+.13,.8),('chisel',a+.26,.8)]
C+=[('impact',46.08,.6),('zoom_whoosh',47.3,.6),('pop',48.45,.6),('stamp',49.13,2.0),('pop',49.88,.5),('pop',50.45,.6),('pop',51.62,.6),('ding',51.7,.4),('zoom_whoosh',52.4,.5),('pop',53.0,.6),('impact',54.9,.5),('whoosh',55.45,.5),('ding',55.8,.7),('impact',55.8,.5),('pop',56.48,.5),('whoosh',57.5,.5),('pop',57.8,.5),('pop',59.5,.5),('shimmer',60.9,.55),('wave',61.6,.5)]
C+=[('zoom_whoosh',62.5,.7),('roll',63.35,1.0),('bass_impact',65.44,.8),('impact',65.46,.6),('zoom_whoosh',66.05,.6)]+[('pop',67.35+i*.15,.4) for i in range(5)]+[('pop',69.12,.6),('zoom_whoosh',69.9,.8),('impact',71.32,.6),('pop',72.32,.5),('zoom_whoosh',73.0,.6),('pop',73.85,.6),('roll',75.2,.4),('roll',76.3,.4),('blip',77.56,.7),('pop',77.6,.6)]
C+=[('whoosh',78.8,.6),('impact',79.22,.6),('impact',80.12,.6),('wave',81.4,.8),('pop',81.6,.5),('zoom_whoosh',82.7,.5),('pop',83.7,.5),('ding',84.45,.4),('whoosh',84.6,.4),('ding',85.55,.5),('zoom_whoosh',86.0,.6),('impact',87.58,.6),('pop',88.35,.6),('pop',88.62,.6),('pop',88.9,.6),('whoosh',89.4,.5),('whoosh',89.9,.4),('whoosh',90.3,.35)]+[('step',91.45+i*.12,.6) for i in range(8)]+[('pop',92.4,.5),('zoom_whoosh',92.85,.5),('impact',93.15,.6),('ding',93.5,.4)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
