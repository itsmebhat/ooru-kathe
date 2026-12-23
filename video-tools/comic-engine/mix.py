# voice + quiet effects -> mix.m4a. usage (inside <reel>/animation): mix.py <voice> <end sec> <cues.json from render.js cues> out.m4a
import subprocess,sys,json,os,numpy as np
SR=44100; voice,END,cues,outp=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]; SFX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../reel-pipeline/sfx/')
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=load(voice); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal','metallic_riser']}
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR; low=lambda q,k:np.convolve(q,np.ones(k)/k,'same')
def tone(f,t): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.5); fx['snap']=rn.normal(size=len(t))*np.exp(-t*45)+.8*np.sin(2*np.pi*180*t)*np.exp(-t*16)
t=T(1.0); fx['splash']=low(rn.normal(size=len(t)),7)*np.minimum(t*18,1)*np.exp(-t*4.2)
t=T(1.6); fx['rain']=low(rn.normal(size=len(t)),5)*np.sin(np.pi*t/1.6)
t=T(.6); fx['ding']=(np.sin(2*np.pi*1320*t)+.4*np.sin(2*np.pi*2640*t))*np.exp(-t*8)
t=T(1.8); fx['bell']=(np.sin(2*np.pi*660*t)+.5*np.sin(2*np.pi*1330*t)+.3*np.sin(2*np.pi*1990*t))*np.exp(-t*2.6)
t=T(.05); fx['click']=rn.normal(size=len(t))*np.exp(-t*160)
t=T(.18); fx['step']=np.sin(2*np.pi*70*t)*np.exp(-t*26)
t=T(.3); fx['drum']=np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*14)
t=T(.45); fx['whistle']=tone(2300+120*np.sign(np.sin(2*np.pi*28*t)),t)*np.sin(np.pi*t/.45)
t=T(1.4); fx['crowd']=low(rn.normal(size=len(t)),24)*(.7+.3*np.sin(2*np.pi*5*t))*np.sin(np.pi*t/1.4)
t=T(1.6); fx['creak']=tone(140+60*np.sin(2*np.pi*1.7*t),t)*np.sign(np.sin(2*np.pi*23*t))*np.sin(np.pi*t/1.6)
bed=np.zeros(D)
for n,a0,g in json.load(open(cues)):
    q=fx[n]; q=q/(np.abs(q).max()+1e-9)*.12*g; a=int(a0*SR)
    if a>=D: continue
    if n=='metallic_riser': q=q[-int(1.1*SR):]*np.linspace(0,1,min(len(q),int(1.1*SR)))
    q=q[:D-a]; bed[a:a+len(q)]+=q
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',outp],input=np.clip(out+bed,-.98,.98).astype(np.float32).tobytes(),check=True)
