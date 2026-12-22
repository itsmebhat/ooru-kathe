# voice_clean.m4a + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (drum, splash, ding are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=97.9; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
v=load('../voice/voice_clean.m4a'); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
t=T(.45); fx['drum']=np.sin(2*np.pi*(78*t+26*(1-np.exp(-t*30))/30*4))*np.exp(-t*11)+.25*rn.normal(size=len(t))*np.exp(-t*70)
t=T(.5); fx['ding']=(np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*2640*t)+.3*np.sin(2*np.pi*3710*t))*np.exp(-t*11)
def lowpass(x,k): return np.convolve(x,np.ones(k)/k,'same')
t=T(1.0); fx['splash']=lowpass(rn.normal(size=len(t)),7)*np.minimum(t*18,1)*np.exp(-t*4.2)
t=T(.16); fx['clink']=(np.sin(2*np.pi*2900*t)+.7*np.sin(2*np.pi*4130*t))*np.exp(-t*32)
C=[('whoosh',.02,.7),('impact',1.95,.7),('pop',2.75,1),('pop',3.25,1),('pop',3.72,1),('ding',4.35,.6),('impact',4.38,.6),('whoosh',5.45,.5),('pop',6.95,.9),('pop',7.75,.8),
('zoom_whoosh',8.7,.9),('pop',9.25,.6),('pop',11.25,.8),('pop',12.2,.8)]+[('impact',13.4+i*.24,.45) for i in range(4)]+[('pop',14.4+i*.17,.7) for i in range(4)]+[('zoom_whoosh',15.95,.9),('impact',16.85,.9)]
C+=[('drum',16.2+i*.507,.75 if i%2 else 1) for i in range(12)]+[('whoosh',18.0,.5),('pop',19.0,.7),('zoom_whoosh',22.3,.9),('metallic_riser',23.5,.45)]
C+=[('clink',24.95+i*.07,.6) for i in range(6)]+[('impact',25.6,.6),('reveal',25.7,.9),('whoosh',26.0,.6),('whoosh',27.6,.5),('whoosh',28.4,.5),('ding',28.95,.4),('zoom_whoosh',28.9,.8),('whoosh',31.4,.7),('pop',32.45,.9),('zoom_whoosh',33.4,.8)]
C+=[('pop',34.0+i*.16,.5) for i in range(13)]+[('pop',35.5,.9),('zoom_whoosh',36.85,.9),('ding',39.5,.5)]+[('pop',39.6+i*.21,.55) for i in range(11)]+[('whoosh',41.8,.7)]+[('ding',a,.45) for a in (42.4,43.3,44.2,45.02,46.0,46.72)]+[('whoosh',47.5,.7),('pop',48.6,.8),('whoosh',49.5,.7),('pop',50.15,.6),('pop',51.2,.8),('zoom_whoosh',51.85,.8)]
C+=[('pop',53.35+i*.12,.6) for i in range(5)]+[('impact',55.25,.6),('pop',56.0,.6),('zoom_whoosh',57.6,.9),('metallic_riser',57.6,.45),('bass_impact',58.75,.9),('whoosh',59.55,.7),('whoosh',60.2,.7),('ding',61.35,.6),('reveal',61.35,1),('zoom_whoosh',61.9,.7),('impact',65.85,.8),('zoom_whoosh',66.6,.8)]
C+=[('pop',66.8+i*.13,.5) for i in range(5)]+[('whoosh',69.25,.8),('impact',69.62,.9),('zoom_whoosh',69.9,.8),('impact',71.75,.9),('reveal',73.95,.6),('pop',74.8,.8),('whoosh',75.4,.7),('zoom_whoosh',77.1,.8),('impact',77.85,.7)]
C+=[('splash',77.6+i*.42,.35+.09*i) for i in range(7)]+[('splash',80.38,1.5),('splash',81.6,.4),('splash',82.4,.45),('pop',82.1,.7),('pop',82.75,.7),('pop',83.1,.7),('zoom_whoosh',83.55,.8)]+[('pop',84.8+i*.05,.7) for i in range(6)]+[('pop',86.55,.7),('zoom_whoosh',89.0,.8),('pop',89.95,.8),('whoosh',92.1,.5),('pop',93.45,.7),('pop',94.0,.7),('pop',94.55,.7),('ding',95.1,.5),('whoosh',95.5,.7),('reveal',95.8,.7)]
bed=np.zeros(D)
for n,a0,g in C:
    x=fx[n]; x=x/(np.abs(x).max()+1e-9)*.13*g*({'ding':.5,'clink':.45}.get(n,1)); a=int(a0*SR)
    if n=='metallic_riser': x=x[-int(1.2*SR):]*np.linspace(0,1,min(len(x),int(1.2*SR)))
    x=x[:D-a]; bed[a:a+len(x)]+=x
def rms(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice dB',rms(out),'effects dB',rms(bed))
y=np.clip(out+bed,-.98,.98)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True)
