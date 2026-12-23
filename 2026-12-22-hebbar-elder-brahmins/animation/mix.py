# voice_raw.mp3 + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a   (train, whistle, phone, stamp, ding are made here; the rest is from reel-pipeline/sfx)
import subprocess,sys,numpy as np
SR=44100; END=95.08; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
v=load('../voice/voice_raw.mp3'); k=int(.02*SR); a,b=int(5.32*SR),int(5.48*SR); f=np.linspace(0,1,k); v=np.concatenate([v[:a],v[a:a+k]*(1-f)+v[b:b+k]*f,v[b+k:]]); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
t=T(.45); fx['drum']=np.sin(2*np.pi*(78*t+26*(1-np.exp(-t*30))/30*4))*np.exp(-t*11)+.25*rn.normal(size=len(t))*np.exp(-t*70)
t=T(.5); fx['ding']=(np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*2640*t)+.3*np.sin(2*np.pi*3710*t))*np.exp(-t*11)
def lowpass(x,k): return np.convolve(x,np.ones(k)/k,'same')
t=T(1.0); fx['splash']=lowpass(rn.normal(size=len(t)),7)*np.minimum(t*18,1)*np.exp(-t*4.2)
t=T(.16); fx['clink']=(np.sin(2*np.pi*2900*t)+.7*np.sin(2*np.pi*4130*t))*np.exp(-t*32)
t=T(.22); fx['knock']=(np.sin(2*np.pi*(190*t+22*(1-np.exp(-t*60))/60*8))+.5*np.sin(2*np.pi*610*t)*np.exp(-t*50))*np.exp(-t*24)+.25*lowpass(rn.normal(size=len(t)),3)*np.exp(-t*90)
t=T(.62); fx['buzz']=np.tanh(3*np.sin(2*np.pi*118*t)+1.5*np.sin(2*np.pi*121*t))*((t<.24)|(t>.32))*np.minimum(1,(.62-t)*30)
t=T(.75); fx['whistle']=sum(np.sin(2*np.pi*f*t+.25*np.sin(2*np.pi*6*t)) for f in (587,740,880))*np.minimum(t*14,1)*np.minimum((.75-t)*6,1)*(.8+.2*rn.normal(size=len(t))*.3)
t=T(.8); fx['ring']=(np.sin(2*np.pi*1180*t)+.7*np.sin(2*np.pi*1480*t))*(np.sin(2*np.pi*11*t)>0)*np.minimum(t*40,1)*((t<.33)|(t>.45))*np.minimum((.8-t)*20,1)
t=T(.09); fx['chug']=lowpass(rn.normal(size=len(t)),9)*np.exp(-t*38)*np.minimum(t*300,1)
C=[('whistle',.05,.6),('pop',.08,.7),('knock',.32,.8),('whoosh',3.1,.4),('pop',4.45,.7),('whoosh',5.4,.35),('pop',8.49,.9),('pop',10.09,.9),('pop',11.51,1),('impact',11.62,.7),('knock',12.1,1.1),('knock',12.45,.7),('zoom_whoosh',13.35,.6),('pop',13.8,.6),('pop',14.5,.6)]
C+=[('zoom_whoosh',15.2,.7),('whistle',15.55,.4),('pop',17.75,.8),('whoosh',18.3,.5),('pop',21.15,.8),('whoosh',22.6,.6),('whistle',23.0,.45),('metallic_riser',24.5,.5),('whoosh',25.1,.7),('bass_impact',25.83,1.1),('reveal',26.1,.7)]
C+=[('zoom_whoosh',26.6,.6),('pop',27.55,.6),('pop',29.2,.7),('ding',30.1,.4),('knock',31.05,.9),('reveal',31.12,.7),('zoom_whoosh',31.85,.7)]+[('pop',32.0+i*.18,.6) for i in range(3)]
C+=[('zoom_whoosh',34.2,.7),('whistle',34.0,.4),('impact',34.75,.7),('knock',36.6,.7),('pop',36.5,.8)]+[('pop',37.9+i*.16,.6) for i in range(9)]+[('zoom_whoosh',40.5,.7),('whoosh',41.6,.7),('reveal',43.12,.9),('ding',43.2,.5)]
C+=[('zoom_whoosh',45.3,.7),('whistle',45.55,.6),('whoosh',46.7,.8),('bass_impact',46.95,.7),('pop',47.05,.5),('whoosh',47.8,.8),('whistle',48.0,.4),('impact',48.6,.8),('impact',49.5,.8),('whoosh',50.2,.5),('pop',50.8,.7),('reveal',51.52,.7)]
C+=[('zoom_whoosh',52.2,.7),('pop',53.45,.6),('reveal',55.35,.7),('whoosh',56.95,.5),('pop',56.9,.7),('pop',58.0,.7),('knock',58.85,.8),('whoosh',59.2,.5),('reveal',59.7,.8),('zoom_whoosh',60.95,.7),('impact',67.0,.7),('whoosh',67.3,.5),('reveal',69.6,.6),('ding',70.2,.5),('ding',70.8,.45)]
C+=[('zoom_whoosh',71.1,.6),('pop',73.0,.7),('whoosh',74.2,.4)]+[('pop',74.45+i*.17,.7) for i in range(4)]+[('zoom_whoosh',75.8,.7),('pop',76.6,.6),('pop',77.6,.6)]+[('pop',78.45+i*.1,.7) for i in range(3)]+[('ring',80.35,1.0)]+[('pop',81.0+i*.2,.7) for i in range(3)]+[('pop',81.45+i*.22,.6) for i in range(3)]
C+=[('zoom_whoosh',84.8,.7),('whistle',84.95,.35)]+[('pop',85.0+i*.22,.6) for i in range(3)]+[('reveal',86.05,.6),('zoom_whoosh',86.8,.7),('pop',87.0,.8),('pop',87.7,.8),('pop',88.45,.8),('impact',89.55,1.1),('knock',89.55,1.4)]+[('whoosh',90.95+i*.28,.5) for i in range(3)]+[('impact',93.25,.9),('ding',93.5,.5)]
bed=np.zeros(D)
# train wheels, four soft beats at a time, only while a train is moving
for a,b,g in ((0,15.2,.5),(15.5,26.6,.8),(31.9,34.2,.6),(34.3,36.3,.9),(45.3,47.8,1.0),(47.9,50.6,.8),(76,84.8,.45),(84.9,86.2,.6),(86.9,95,.4)):
    p=a+.1; k=0
    while p<b-.15:
        x=fx['chug']/np.abs(fx['chug']).max()*.05*g*(1 if k%4==0 else .6); i0=int(p*SR); bed[i0:i0+len(x)]+=x[:D-i0]; p+=.15 if k%2==0 else .27; k+=1
for n,a0,g in C:
    x=fx[n]; x=x/(np.abs(x).max()+1e-9)*.13*g*({'ding':.5,'whistle':.4,'ring':.42}.get(n,1)); a=int(a0*SR)
    if n=='metallic_riser': x=x[-int(1.2*SR):]*np.linspace(0,1,min(len(x),int(1.2*SR)))
    x=x[:D-a]; bed[a:a+len(x)]+=x
def rms(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice dB',rms(out),'effects dB',rms(bed))
y=np.clip(out+bed,-.98,.98)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True)
