# voice_clean.m4a + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a
import subprocess,sys,wave,numpy as np
SR=44100; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
v=load('../voice/voice_clean.m4a'); D=int(104.7*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
C=[('whoosh',.05,.8),('pop',1.05,1),('whoosh',2.4,.8),('pop',3.2,1),('whoosh',4.4,.8),('pop',5.2,1),('zoom_whoosh',7.4,1),('impact',8.0,.9),
('whoosh',9.15,.6),('pop',9.3,.7),('pop',9.58,.7),('pop',9.86,.7),('pop',10.14,.7),('reveal',11.8,.7),('zoom_whoosh',13.75,.9),('whoosh',16.0,.6),('whoosh',17.1,.6),('whoosh',18.2,.6),('reveal',21.35,.8),('pop',22.45,.7),
('reveal',25.7,.7),('pop',26.25,1),('pop',26.95,.7),('whoosh',28.3,.6),('pop',29.35,1),('whoosh',30.3,.5),('pop',32.2,.7),('whoosh',33.6,.7),('pop',35.15,1),('whoosh',36.75,.7),('pop',38.25,1),('whoosh',38.95,.7),('pop',40.35,1),
('whoosh',41.5,.6),('pop',41.75,.7),('zoom_whoosh',45.3,1),('impact',46.75,.9),('pop',47.5,.6),('pop',48.65,1),('whoosh',49.45,.6),('pop',51.05,.8),('pop',52.05,1),('impact',53.85,.7),('whoosh',54.4,.7),('pop',55.0,.8),('impact',57.35,.8),
('whoosh',58.0,.6),('zoom_whoosh',59.05,.9),('pop',60.0,1),('pop',61.75,.6),('whoosh',62.75,.6),('whoosh',63.8,.6),('pop',65.35,.7),('impact',67.8,.8),('reveal',68.65,.8),('metallic_riser',69.9,.5),('impact',71.15,.9),('pop',72.1,.8),('pop',73.45,.8),('pop',74.05,1),('pop',74.88,1),
('reveal',76.25,1),('pop',78.75,.4),('pop',79.75,.4),('pop',80.95,.4),('reveal',85.6,.6),('bass_impact',87.45,.8),('pop',89.0,.6),('whoosh',89.7,.5),('whoosh',89.95,.5),('pop',90.4,.5),('reveal',92.4,.6),('pop',94.1,.6),('impact',95.3,.6),('impact',96.45,.6),('pop',97.45,.7),('pop',97.59,.7),('pop',97.73,.7),('whoosh',100.6,.7),('pop',100.75,.7),('impact',102.35,.7),('pop',102.8,.9)]
bed=np.zeros(D)
for n,t,g in C:
    x=fx[n]; x=x/(np.abs(x).max()+1e-9)*.13*g; a=int(t*SR)
    if n in('metallic_riser',): x=x[-int(1.2*SR):]*np.linspace(0,1,min(len(x),int(1.2*SR)))
    x=x[:D-a]; bed[a:a+len(x)]+=x
def rms(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice dB',rms(out),'effects dB',rms(bed))
y=np.clip(out+bed,-.98,.98)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True)
