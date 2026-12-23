# voice_raw.mp3 (only the CUTS are taken out) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (page, scribble, chende, brick and squeak are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=104.55; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
CUTS=[(3.52,.05)]
v=load('../voice/voice_raw.mp3')
for a,d in sorted(CUTS,reverse=True): v=np.concatenate([v[:int(a*SR)],v[int((a+d)*SR):]])
D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.42); n=rn.normal(size=len(t)); fx['page']=(n-low(n,9))*np.sin(np.pi*np.minimum(t/.42,1))**1.5*(.6+.4*np.sin(2*np.pi*31*t))
t=T(.5); n=rn.normal(size=len(t)); fx['scrib']=(n-low(n,4))*np.abs(np.sin(2*np.pi*7*t))*np.exp(-t*1.5)
t=T(.2); fx['chende']=(np.sin(2*np.pi*(620*np.exp(-t*30)+380)*t)+.5*np.sin(2*np.pi*1180*t))*np.exp(-t*34)+.7*rn.normal(size=len(t))*np.exp(-t*110)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(.05); fx['click']=rn.normal(size=len(t))*np.exp(-t*160)
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(.22); fx['brick']=(np.sin(2*np.pi*150*t)+.6*rn.normal(size=len(t)))*np.exp(-t*34)
t=T(.6); fx['squeak']=tone(330+90*np.sin(2*np.pi*6*t),t)*np.sin(np.pi*t/.6)*.6
import re
SC=re.findall(r"^SC\(([\d.]+),'(\w+)'",open('scenes.js').read(),re.M); C=[]
for a,k in SC[1:]:
    if k=='turn': C.append(('page',float(a)+.03,1.0))
def beat(w,a,b,g): return [('chende',n*w+.35*w-d,g*(1 if d==0 else .7)) for n in range(int(a/w),int(b/w)+1) for d in (0,.16) if a<=n*w+.35*w-d<b]
C+=[('impact',.02,.6),('pop',1.35,.4),('pop',2.85,.6)]+beat(.3,4.2,5.75,.75)+[('step',7.2,1.3),('scrib',8.15,.6),('pop',10.0,.6),('ding',10.85,.4)]
C+=[('impact',12.95,.5)]+[('scrib',14.55+i*.42,.55) for i in range(3)]+[('impact',19.33,1.1),('impact',20.33,1.1),('impact',21.33,1.2),('squeak',21.7,.3)]
C+=[('pop',23.8,.4),('pop',24.95,.6),('pop',26.1,.6),('pop',30.25,.7),('pop',30.45,.7),('scrib',33.0,.6),('scrib',33.45,.6),('impact',33.5,.5),('pop',34.45,.5),('pop',36.85,.6)]+beat(.32,37.8,41.5,.62)+[('impact',39.2,.5),('impact',40.35,.4)]
C+=[('brick',42.15+i*.07,.55) for i in range(13)]+[('impact',43.05,.6),('page',44.15,.8),('impact',44.45,.4),('pop',47.2,.7),('pop',50.2,.7),('pop',51.1,.7),('pop',52.4,.8)]
C+=[('impact',54.0,.5),('impact',54.35,.7),('pop',56.2,.4)]+[('step',57.75+i*.1,.8) for i in range(8)]+[('bass_impact',58.2,.8),('impact',60.2,.5),('pop',60.85,.5),('pop',62.45,.6)]+[('step',62.8+i*.22,.6) for i in range(8)]+[('brick',64.45+i*.26,.8) for i in range(5)]+[('pop',65.4,.4)]
C+=[('pop',67.2,.4),('pop',69.6,.5),('impact',71.03,.7),('zoom_whoosh',72.05,.7),('bass_impact',72.14,.9),('pop',72.9,.6)]+beat(.34,73.9,76.35,.62)+[('ding',76.9,.25),('ding',77.7,.18),('step',78.8,.8)]
C+=[('impact',79.83,.7)]+[('squeak',80.45+i*.62,.38) for i in range(5)]+[('bass_impact',81.8,.8),('pop',83.75,.5),('pop',84.1,.5)]+[('click',84.8+i*.11,.8) for i in range(10)]+[('pop',86.0,.7),('impact',86.9,.6),('pop',88.4,.4)]
C+=[('pop',91.35,.7),('pop',92.1,.7),('impact',93.2,.7),('pop',95.95,.5),('pop',96.15,.5),('ding',96.4,.3),('ding',97.5,.3),('pop',99.1,.6),('pop',99.35,.6),('whoosh',100.75,.6),('scrib',102.25,.6),('pop',102.9,.5)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
