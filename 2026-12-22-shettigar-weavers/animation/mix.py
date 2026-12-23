# voice_raw.mp3 (timing untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (rip, clack, thread, ding, clip, chime are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=98.2; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=load('../voice/voice_raw.mp3'); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.75); fx['rip']=(rn.normal(size=len(t))-low(rn.normal(size=len(t)),5))*(.35+.65*(np.sin(2*np.pi*(38+30*t)*t)>0))*np.minimum(t*14,1)*np.exp(-t*2.2)
t=T(.16); fx['clack']=(np.sin(2*np.pi*420*t)+.7*np.sin(2*np.pi*930*t))*np.exp(-t*38)+.5*rn.normal(size=len(t))*np.exp(-t*90)
t=T(.35); fx['thread']=tone(900*np.exp(-t*3)+160,t)*np.exp(-t*15)+.4*rn.normal(size=len(t))*np.exp(-t*120)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(.05); fx['click']=rn.normal(size=len(t))*np.exp(-t*160)
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(1.4); fx['chime']=sum(np.where(t>k*.09,np.sin(2*np.pi*f*t)*np.exp(-np.maximum(t-k*.09,0)*4),0) for k,f in enumerate([784,988,1175,1568]))
t=T(.7); fx['creak']=tone(190+60*np.sin(2*np.pi*3*t)+40*t,t)*(.5+.5*np.sign(np.sin(2*np.pi*46*t)))*np.sin(np.pi*t/.7)
# sound follows the picture: weave and unravel = whoosh, shuttle = zoom whoosh and a clack
import re
SC=re.findall(r"^SC\(([\d.]+),'(\w+)'",open('scenes.js').read(),re.M); C=[]
for a,k in SC[1:]:
    a=float(a)
    if k in('weave','unravel'): C.append(('whoosh',a,.55))
    elif k.startswith('shuttle'): C+=[('zoom_whoosh',a-.05,.6),('clack',a+.3,.7)]
beat=lambda a,b:[('clack',q,.9) for q in np.arange(.465,98,.62) if a<=q<b]
C+=[('rip',.97,2.3),('impact',1.65,.6),('pop',1.95,.6)]+[('click',3.15+i*.09,.7) for i in range(5)]+[('pop',4.95,.7),('pop',5.2,.4),('pop',5.6,.4),('ding',9.7,.5),('chime',9.0,.25),('pop',11.95,.6)]+[('pop',13.5+i*.12,.4) for i in range(4)]+[('pop',14.95,.5),('impact',16.0,.6),('impact',17.35,.7)]+[('ding',18.3+i*.1,.22) for i in range(5)]
C+=[('impact',20.05,.6),('pop',22.1,.5),('whoosh',24.15,.5),('bass_impact',25.38,.8)]+[('pop',27.0+i*.13,.45) for i in range(10)]+[('impact',28.27,.5),('impact',29.28,.7)]+[('pop',31.1+i*.13,.5) for i in range(10)]+[('ding',32.3+i*.13,.2) for i in range(7)]+[('impact',33.25,.6),('bass_impact',34.46,.8),('pop',34.85,.6),('pop',36.6,.6),('pop',37.95,.6),('impact',39.35,.6)]
C+=[('click',40.75+i*.09,.7) for i in range(9)]+[('creak',41.35,.35),('pop',41.5,.5)]+beat(42.45,44.55)+[('pop',44.75,.5),('impact',46.35,.6)]+[('step',44.8+i*.52,.6) for i in range(6)]+[('bass_impact',48.75,.7)]+[('step',49+i*.2,.4) for i in range(4)]+[('ding',51.05,.35),('pop',52.95,.5),('impact',54.55,.9),('ding',54.6,.4)]
C+=[('whoosh',55.1,.7),('impact',55.7,.6),('impact',56.2,.6)]+[('pop',57.1+i*.07,.3) for i in range(9)]+[('pop',58.02,.5)]+[('click',58.9+i*.17,.4) for i in range(12)]+[('pop',59.85,.5),('impact',61.3,.6),('bass_impact',63.36,1.1),('chime',64.4,.6),('pop',66.0,.5),('pop',67.3,.5)]
C+=[('thread',69.35+i*.085,.9) for i in range(16)]+[('chime',74.1,.35),('impact',74.55,.9),('pop',75.95,.6)]+[('step',75.8+i*.2,.45) for i in range(6)]+[('whoosh',77.25,.4),('pop',77.65,.5)]+beat(77.6,78.63)+[('click',79.3+i*.045,.5) for i in range(24)]+[('bass_impact',80.36,.9),('chime',80.42,.7)]
C+=[('creak',82.5,.5),('chime',82.75,.6),('pop',85.3,.6),('pop',86.75,.5),('pop',87.6,.6),('bass_impact',88.2,1.1),('click',88.17,1.2),('pop',89.3,.6),('pop',89.75,.4),('pop',90.3,.6),('impact',91.7,.6)]+[('pop',92.85+i*.22,.6) for i in range(3)]+[('impact',94.2,.6)]+[('ding',94.9+i*.14,.25) for i in range(4)]+[('whoosh',96.0,.6),('whoosh',96.28,.5),('pop',96.55,.6),('pop',96.7,.5)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
