# voice_raw.mp3 (only the CUTS are taken out) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (lamp, bow, sword, paper, bell, crowd are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=103.83; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
CUTS=[]
v=load('../voice/voice_raw.mp3')
for a,d in sorted(CUTS,reverse=True): v=np.concatenate([v[:int(a*SR)],v[int((a+d)*SR):]])
D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.42); n=rn.normal(size=len(t)); fx['page']=(n-low(n,9))*np.sin(np.pi*np.minimum(t/.42,1))**1.5*(.6+.4*np.sin(2*np.pi*31*t))
t=T(.7); n=rn.normal(size=len(t)); fx['lit']=low(n,7)*np.minimum(t*14,1)*np.exp(-t*5)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(1.6); fx['bell']=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in [(1050,1,3),(2110,.6,4),(2890,.4,6),(3900,.2,9)])
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(.5); fx['twang']=(np.sin(2*np.pi*196*t+2*np.sin(2*np.pi*7*t))+.5*np.sin(2*np.pi*392*t))*np.exp(-t*9)
t=T(.4); fx['draw']=(lambda n:(n-low(n,12)))(rn.normal(size=len(t)))*(np.sin(2*np.pi*36*t)>.2)*np.sin(np.pi*t/.4)
t=T(.7); fx['clang']=sum(np.sin(2*np.pi*f*t) for f in (1730,2480,3370,4510))*np.exp(-t*9)
t=T(.4); fx['thud']=(np.sin(2*np.pi*(58+40*np.exp(-t*30))*t)+.3*rn.normal(size=len(t))*np.exp(-t*50))*np.exp(-t*12)
t=T(.2); fx['drum']=(np.sin(2*np.pi*(260*np.exp(-t*25)+150)*t)+.3*rn.normal(size=len(t))*np.exp(-t*90))*np.exp(-t*22)
t=T(4.8); n=rn.normal(size=len(t)); fx['crowd']=low(n-low(n,40),6)*(.6+.4*np.sin(2*np.pi*.9*t))*np.minimum(t*2,1)*np.minimum((4.8-t)*2,1)
t=T(.6); fx['squeak']=tone(330+90*np.sin(2*np.pi*6*t),t)*np.sin(np.pi*t/.6)*.6
C=[('lit',.02,1.0),('bass_impact',.05,.5),('whoosh',6.2,.45),('lit',7.4,1.0),('ding',7.45,.35),('pop',9.15,.5)]
C+=[('lit',12.12,1.0),('bell',13.1,.35),('whoosh',14.2,.5),('lit',14.3,.8),('whoosh',17.1,.4),('ding',18.15,.3),('whoosh',19.4,.4),('ding',20.3,.35)]
C+=[('lit',21.6+i*.62,.8) for i in range(6)]+[('bell',26.3,.4),('lit',29.8,.9),('lit',30.55,.9)]
C+=[('metallic_riser',34.2,.6),('bass_impact',35.4,1.1),('impact',35.8,.8)]+[('drum',36.7+i*.3,.5) for i in range(9)]
C+=[('draw',39.55,.9),('twang',40.05,1.2),('thud',40.12,1.0),('clang',40.68,.7),('clang',41.1,.7),('whoosh',41.38,.6),('thud',41.75,1.2)]
C+=[('whoosh',43.0,.5),('draw',45.2,.9),('ding',45.15,.35),('lit',48.6,1.1),('twang',50.2,1.1),('bass_impact',50.4,.8)]
C+=[('step',51.6+i*.22,.8) for i in range(3)]+[('pop',52.35,.7),('squeak',52.95,.35),('thud',53.1,.6)]
C+=[('step',54.3+i*.35,.5) for i in range(3)]+[('page',55.3+i*.2,.8) for i in range(9)]+[('whoosh',56.45,.6),('pop',57.0,.9)]
C+=[('thud',57.85,.6),('thud',62.55,1.2),('whoosh',64.75,.5),('lit',64.9,1.0)]+[('step',65.0+i*.3,.7) for i in range(5)]
C+=[('step',66.7+i*.45,.6) for i in range(5)]+[('bell',69.35,.25)]+[('thud',70.75+i*.42,.8) for i in range(6)]+[('bell',73.4,.5),('metallic_riser',73.3,.35),('lit',74.35,1.2),('bass_impact',74.4,.6)]
C+=[('crowd',75.9,.42)]+[('drum',76.1+i*.32+(j*.16),.6-j*.2) for i in range(14) for j in (0,1)]+[('ding',76.7,.35),('impact',80.1,.5)]
C+=[('pop',81.35,.6),('whoosh',82.4,.5),('ding',83.6,.35)]+[('bell',84.5+i*.8,.32) for i in range(4)]+[('pop',87.95,.9),('ding',88.5,.35)]
C+=[('whoosh',90.0,.4),('pop',90.1,.5),('pop',91.15,.5),('pop',95.0,.6),('ding',95.36,.35),('ding',96.32,.3),('impact',98.7,.4)]+[('lit',99.95+i*.32,.9) for i in range(4)]+[('pop',102.0,.5),('ding',102.35,.4)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
