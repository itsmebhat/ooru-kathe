# voice_clean.m4a + quiet effects (library + chisel, bell, rain made here) -> mix.m4a. No music. usage: python3 mix.py out.m4a
import subprocess,sys,numpy as np
SR=44100;DUR=105.8;D=int(DUR*SR);SFX='../../video-tools/reel-pipeline/sfx/'
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).astype(float)
v=load('../voice/voice_clean.m4a');out=np.zeros(D);out[:min(D,len(v))]=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
R=np.random.default_rng(4)
def ring(f,parts,d,dec,noise=0):
    t=np.arange(int(d*SR))/SR;x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*dec*q) for r,a,q in parts)
    if noise:x+=noise*R.normal(size=len(t))*np.exp(-t*140)
    return x*np.minimum(1,t/.001)
fx['tink']=ring(2300,[(1,1,1),(1.52,.6,1.4),(2.71,.4,2.2)],.5,16,.8)
fx['bell']=ring(620,[(1,1,1),(2.0,.55,1.3),(2.76,.4,1.8),(4.07,.22,2.6),(1.006,.5,1)],3.6,1.5,.05)
C=[('whoosh',.55,.5),('tink',1.55,1.3),('bass_impact',1.55,.8),('reveal',2.6,.45),('impact',5.55,.7),
('whoosh',6.4,.4),('whoosh',10.3,.5),('impact',11.62,.5),('reveal',12.75,.7),
*[('tink',16.98+i*1.0134,.38) for i in range(5)],('whoosh',21.7,.5),*[('tink',22.2+i*.45,.16) for i in range(6)],('bass_impact',24.9,.7),
('whoosh',26.85,.4),('pop',30.25,.5),('reveal',31.3,.45),('bass_impact',32.2,.8),('bass_impact',33.7,.5),('tink',35.65,.5),
*[('tink',h,1) for h in(42.35,43.1,43.95,44.62)],('whoosh',45.3,.35),('whoosh',47.9,.35),('pop',49.3,.5),('whoosh',49.65,.4),
('whoosh',52.45,.9),('impact',53.04,.8),('whoosh',53.3,.4),('impact',57.2,.6),('impact',58.85,.6),('tink',60.4,.4),
('zoom_whoosh',65.0,.7),('bass_impact',65.35,.9),('reveal',68.45,.8),*[('bell',h,g) for h,g in((70.4,1),(71.3,.7),(72.05,.9),(73.1,.9))],
('zoom_whoosh',74.0,.7),*[('tink',77.25+i*.22,.45) for i in range(4)],('pop',79.2,.5),('whoosh',80.1,.4),('impact',81.1,.6),
('pop',82.7,.5),('pop',84.4,.5),('impact',86.15,.8),('pop',88.1,.6),('reveal',91.8,.7),('whoosh',95.2,.35),('pop',97.0,.5),('whoosh',99.9,.35),('bell',102.4,.6),('pop',102.6,.5)]
bed=np.zeros(D)
for n,t,g in C:
    x=fx[n];x=x/np.abs(x).max()*.16*g;a=int(t*SR);x=x[:D-a];bed[a:a+len(x)]+=x
def rain(a,b,g):
    n=int((b-a)*SR);w=R.normal(size=n);w=np.convolve(w,np.ones(9)/9,'same')-np.convolve(w,np.ones(90)/90,'same');t=np.arange(n)/SR
    i=int(a*SR);bed[i:i+n]+=w/np.abs(w).max()*g*np.minimum(1,t/.6)*np.minimum(1,(b-a-t)/.6)
rain(35.6,39.3,.055);rain(62.5,65.2,.03)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voice dB',rms(out),'effects dB',rms(bed))
y=np.clip(out+bed,-.98,.98).astype(np.float32)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=y.tobytes(),check=True)
