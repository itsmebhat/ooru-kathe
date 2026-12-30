# voice_raw.mp3 (timing untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (snap, splash, glup, ding, click, step are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; import json; TL=json.load(open('../tl.json')); END=TL[-1]['b']; SFX='/home/claude/ooru-kathe/video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=load('../v.wav'); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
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
C=[('impact',.57,.8),('glup',1.0,.8),('glup',1.75,.8),('burp',2.74,.7),('whoosh',3.38,.7),('zoom_whoosh',4.15,.8),('bass_impact',4.6,1),('impact',5.95,.7),('reveal',6.25,.6),('click',7.65,1.2),('pop',8.25,.8),('whoosh',9.62,.6),('pop',11.75,.7),('whoosh',12.2,.5)]
C+=[('bass_impact',15.27,.8),('impact',15.6,1),('pop',16.75,.7),('whoosh',18.42,.7),('bass_impact',19.85,.9),('pop',20.65,.7),('zoom_whoosh',23.42,.7),('pop',25.2,.8),('impact',26.12,.5),('pop',26.75,.6),('ding',26.95,.3),('impact',28.18,.8)]+[('whoosh',a,.6) for a in (29.85,30.25,30.65)]
C+=[('whoosh',31.62,.6)]+[('step',32+i*.483,.6) for i in range(10)]+[('pop',36.72,1),('impact',37.33,.5),('pop',37.78,.8)]+[('whistle',38.35+i*.42,.35) for i in range(4)]+[('whoosh',40.12,.6),('pop',41.05,.7),('pop',41.5,.5),('whoosh',42.22,.6),('pop',42.4,.5),('pop',43.35,.6),('whoosh',44.22,.6),('impact',45.45,.4),('pop',46.25,.9)]
C+=[('zoom_whoosh',47.72,.7),('metallic_riser',48.6,.6),('ding',49.7,.7),('impact',49.68,.7),('snap',51.02,2.2),('bass_impact',51.04,.9),('whoosh',52.42,.7),('whoosh',53.42,.6),('plate',53.8,.35),('zoom_whoosh',55.75,1),('whoosh',56.2,.7),('impact',57.32,.6),('impact',58.6,.8),('whoosh',59.2,.6),('ding',59.62,.5),('bass_impact',60.62,.9),('pop',61.9,.8)]
C+=[('whoosh',62.92,.6)]+[('step',63.2+i*.449,.5) for i in range(11)]+[('ding',64.88,.5),('zoom_whoosh',65.12,.6),('pop',65.9,.6),('whoosh',68.2,.6),('pop',69.45,.7),('impact',70.5,.7),('impact',71.85,.8),('splash',72.45,1.9),('zoom_whoosh',73.5,.8)]+[('ding',74.95+i*.3,.22) for i in range(5)]
C+=[('whoosh',82.4,.35),('whoosh',85.0,.5),('pop',86.2,.4),('whoosh',89.15,.7),('impact',91.45,.5),('whoosh',92.2,.6),('pop',93.35,.7),('impact',96.3,.6),('pop',97.5,.7),('impact',98.2,.5),('pop',98.75,.6)]+[('pop',a,.6) for a in (100.55,100.85,101.2,101.4)]+[('whoosh',101.8,.6),('plate',101.9,.25),('ding',103.05,.4),('impact',104.15,.7),('pop',104.5,.8)]
def back(o):
    for q in TL:
        if q['fn']: continue
        k=q['k']
        if k[0][1]-.12<=o<k[-1][1]:
            for (a0,b0),(a1,b1) in zip(k,k[1:]):
                if o<b1: return max(0,a0+(o-b0)/(b1-b0)*(a1-a0))
N=[]; last={}
for n,o,g in sorted(C,key=lambda c:c[1]):
    t=back(o)
    if t is None or (n in last and t-last[n]<.12): continue
    last[n]=t; N.append((n,t,g))
for q in TL:
    if q['fn']=='shock': N+=[('impact',q['a'],.8),('bass_impact',max(q['a']+.1,q['b']-.62),.9)]
    if q['fn']=='why': N+=[('whoosh',q['a']-.05,.7),('pop',q['a']+.05,.9)]+[('step',q['a']+i*.45,.5) for i in range(int((q['b']-q['a'])/.45))]
C=N; print(len(C),'sounds')
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
