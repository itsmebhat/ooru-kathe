# voice_raw.mp3 (timing untouched) + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (snap, splash, glup, ding, click, step are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=98.9; SFX='../../video-tools/reel-pipeline/sfx/'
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
t=T(.35); fx['tok']=(np.sin(2*np.pi*2100*t)+.7*np.sin(2*np.pi*3350*t))*np.exp(-t*30)+low(rn.normal(size=len(t)),5)*np.exp(-t*40)*1.6+np.sin(2*np.pi*190*t)*np.exp(-t*30)  # chisel
t=T(1.1); fx['rubble']=low(rn.normal(size=len(t)),14)*(rn.random(len(t)//441+1).repeat(441)[:len(t)]**3)*np.exp(-t*3)*3+np.sin(2*np.pi*62*t)*np.exp(-t*9)*.25
t=T(.6); fx['grind']=low(rn.normal(size=len(t)),30)*np.sin(np.pi*t/.6)*(.7+.3*np.sin(2*np.pi*27*t))
t=T(9.4); fx['rain']=(rn.normal(size=len(t))-low(rn.normal(size=len(t)),3))*np.minimum(t*2,1)*np.minimum((9.4-t)*2,1)
t=T(1.2); fx['bell']=(np.sin(2*np.pi*880*t)+.5*np.sin(2*np.pi*1770*t)+.3*np.sin(2*np.pi*2640*t))*np.exp(-t*3.4)
t=T(4.6); fx['fire']=low(rn.normal(size=len(t)),9)*(.4+.6*rn.random(len(t)//900+1).repeat(900)[:len(t)]**4)*np.sin(np.pi*t/4.6)
tk=lambda H,g=.75:[('tok',h,g) for h in H]
C=tk([.10,.62,1.42,2.15,2.92,3.6,4.4,5.02,5.6],.8)+[('whoosh',6.2,.5)]+tk([7.9+i*.52 for i in range(10)],.42)+[('reveal',10.45,.5)]
C+=[('grind',13.12,1.0),('impact',13.6,.5),('impact',14.75,.5),('pop',15.65,.6),('pop',16.6,.6),('pop',18.35,.7),('rubble',19.7,1.0),('tok',20.75,1),('rubble',20.8,1),('pop',21.0,.5),('tok',22.5,1),('rubble',22.55,.9)]
C+=[('grind',24.38,.9),('impact',24.75,.5),('pop',25.05,.6),('bass_impact',26.87,.9),('pop',27.42,.8),('rubble',28.2,.8),('pop',28.25,.5),('rubble',29.85,.5),('whoosh',30.0,.5),('impact',31.8,.4),('impact',32.5,.4)]
C+=[('grind',33.28,.9),('impact',34.15,.6),('bass_impact',36.45,.7)]+[x for a in (37.65,38.35,39.15,39.9,40.65) for x in (('grind',a-.1,.6),('tok',a+.2,.8))]+[('rubble',41.45,.5)]+tk([42.45,43.05,43.75],.8)
C+=[('grind',44.2,.9),('whoosh',46.55,.5),('impact',47.05,.6)]+tk([49.55+i*.13 for i in range(6)],.75)+[('rubble',50.4,.5),('metallic_riser',51.4,.45),('bell',52.5,.7),('bell',53.1,.4)]
C+=[('rubble',54.15,1.0),('impact',54.25,.7),('rubble',55.22,.5),('reveal',55.6,.6),('pop',56.5,.4),('grind',57.75,.9),('fire',58.1,.35),('fire',61.0,.3),('impact',61.9,.45),('impact',63.45,.45)]
C+=[('rubble',64.85,.5)]+tk([67.75+i*.13 for i in range(8)],.7)+[('pop',69.0,.6),('ding',69.75,.6),('rubble',70.5,.9),('whoosh',70.6,.5),('pop',72.0,.6),('ding',72.05,.35),('impact',72.9,.6)]
C+=[('grind',75.45,.8),('rain',75.6,.11)]+tk([76.2+i*.74 for i in range(12) if 76.2+i*.74<84.8],.42)+[('impact',77.7,.55),('pop',79.3,.6),('whoosh',79.85,.4)]
C+=[('rubble',84.95,.5),('impact',85.1,.5)]+[('pop',86.05+i*.13,.4) for i in range(4)]+[('impact',87.2,.5),('grind',88.6,.8),('tok',88.75,.7),('tok',89.55,.7),('tok',90.45,.7),('impact',91.15,.6)]+[('pop',a,.5) for a in (92.95,93.15,93.35)]
C+=[('grind',94.05,.7),('whoosh',94.45,.5),('ding',95.15,.5),('rubble',96.05,.8),('impact',96.35,.7),('ding',96.65,.5)]
bed=np.zeros(D)
for n,a0,g in C:
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.13*g; a=int(a0*SR)
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
rms=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice dB',rms(out),'effects dB',rms(bed))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
