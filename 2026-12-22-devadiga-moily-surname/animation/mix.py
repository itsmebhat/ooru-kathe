# voice_raw.mp3 (one long pause shortened, speed untouched) + drum made in code from beats.json + quiet effects -> mix.m4a. usage: python3 mix.py out.m4a
import json,subprocess,sys,numpy as np
SR=44100; J=json.load(open('beats.json')); END=J['end']; SFX='../../video-tools/reel-pipeline/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=load('../voice/voice_raw.mp3'); a,b=[int(q*SR) for q in J['cut']]; v=np.concatenate([v[:a],v[b:]]); D=int(END*SR); out=np.zeros(D); out[:min(D,len(v))]+=v[:D]
rn=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
def chende(g,acc):
    t=T(.42); f=(760 if acc else 980)*(1+.35*np.exp(-t*90)); ph=2*np.pi*np.cumsum(f)/SR
    q=np.sin(ph)*np.exp(-t*(26 if acc else 42))+.55*np.sin(1.59*ph)*np.exp(-t*40)+.35*np.sin(2.3*ph)*np.exp(-t*60)
    n=rn.normal(size=len(t)); n=n-np.convolve(n,np.ones(9)/9,'same'); q+=.9*n*np.exp(-t*210)
    if acc: q+=.8*np.sin(2*np.pi*185*t*(1+.15*np.exp(-t*30)))*np.exp(-t*15)
    return q*g
def wed(g,acc):
    t=T(.4); q=np.sin(2*np.pi*np.cumsum((420 if not acc else 150)*(1+.5*np.exp(-t*45)))/SR)*np.exp(-t*(30 if not acc else 13))+.6*np.sin(2*np.pi*890*t)*np.exp(-t*45); n=rn.normal(size=len(t)); q+=.7*n*np.exp(-t*170)
    if acc: q[:len(t)]+=.10*np.sin(2*np.pi*3150*t)*np.exp(-t*9)+.08*np.sin(2*np.pi*4730*t)*np.exp(-t*11)   # small cymbal
    return q*g
def bell():
    t=T(3.2); return sum(w*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,w,d in [(660,1,1.3),(1322,.6,2),(1985,.35,3),(2790,.25,4.5)])*np.minimum(t*400,1)
drum=np.zeros(D+SR*4); fxb=np.zeros(D+SR*4)
for q,g,k in J['beats']:
    s=bell()*.45 if k=='b' else (wed if k=='w' else chende)(g,g>=.6); i=int(q*SR); (fxb if k=='b' else drum)[i:i+len(s)]+=s
# small echo of a temple yard
for d,g in ((.083,.22),(.141,.14),(.23,.08)): n=int(d*SR); drum[n:]+=drum[:-n]*g
drum=drum[:D]/np.abs(drum).max()
# quiet under the voice, strong in the gaps
w=int(.06*SR); e=np.sqrt(np.convolve(out**2,np.ones(w)/w,'same')); talk=np.convolve((e>.02).astype(float),np.ones(int(.12*SR))/int(.12*SR),'same'); drum*=.40*(1-talk)+.115*talk
fx={n:load(SFX+n+'.wav') for n in ['pop','whoosh','zoom_whoosh','impact','bass_impact','reveal']}
C=[('bass_impact',4.31,1.3),('impact',10.86,.6),('pop',13.1,.5),('pop',14.3,.5),('pop',23.75,.5),('pop',25.5,.5),('whoosh',26.7,.5),('whoosh',32.5,.4),('whoosh',37.3,.4),('whoosh',41.2,.4),('reveal',46.6,.5),('zoom_whoosh',59.1,.8),('bass_impact',59.35,.8),('whoosh',63.6,.5),('pop',67.2,.6),('pop',67.35,.6),('pop',67.5,.6),('whoosh',68.35,.7),('bass_impact',68.92,1.5),('impact',74.83,.9),('whoosh',75.6,.5)]+[('pop',q,.5) for q in (76.9,77.15,77.5,77.7,77.95)]+[('whoosh',q,.45) for q in (78.9,79.68,80.5,81.16,81.98,89.7,94.4,101.1)]+[('pop',q,.5) for q in (84.9,86.4,88.75,96.5,97.4,99.8,100.1,100.5,103.6)]
for n,q,g in C:
    s=fx[n]/(np.abs(fx[n]).max()+1e-9)*.12*g; i=int(q*SR); s=s[:len(fxb)-i]; fxb[i:i+len(s)]+=s
t=T(.05); 
for k in range(5):                                # lamps being lit
    i=int((50.55+k*.2)*SR); s=.02*rn.normal(size=int(.12*SR))*np.exp(-np.arange(int(.12*SR))/SR*30); fxb[i:i+len(s)]+=s
nt=np.arange(D)/SR; cr=.0035*np.sin(2*np.pi*4200*nt)*(np.sin(2*np.pi*17*nt)>0)*(np.sin(2*np.pi*.9*nt)>-.2)*((nt<4.2)|((nt>39.6)&(nt<41.2))|((nt>48.4)&(nt<50.5)))   # crickets in the silent places
fxb=fxb[:D]*np.where(nt>0,1,0); fxb[:]=np.where((nt>39)&(nt<43),fxb*.3,fxb)
m=out+drum+fxb+cr; db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); print('voice',db(out),'drum',db(drum),'drum under voice',db(drum[talk>.5]),'fx',db(fxb)); m[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=18','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',sys.argv[1]],input=np.clip(m,-.98,.98).astype(np.float32).tobytes(),check=True)
