import numpy as np,json,subprocess,importlib.util,sys
sys.argv=['x']; sp=importlib.util.spec_from_file_location('b','build.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
SR=48000; N=int(b.D*SR); o=np.zeros(N+SR*3); R=np.random.default_rng(3); SX='/home/claude/ooru-kathe/video-tools/reel-pipeline/sfx/'
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
W={n:rd(SX+n+'.wav') for n in('bass_impact','impact','metallic_riser','pop','reveal','whoosh','zoom_whoosh')}
W={k:v/max(1e-6,abs(v).max()) for k,v in W.items()}
def add(x,t,v):
    i=max(0,int(t*SR)); x=x[:len(o)-i]; o[i:i+len(x)]+=x*v
def band(n,lo,hi):
    X=np.fft.rfft(R.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); X[(f<lo)|(f>hi)]=0; y=np.fft.irfft(X,n); return y/abs(y).max()
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def dig(): n=int(.35*SR); t=np.arange(n)/SR; return .8*np.sin(2*np.pi*95*t*np.exp(-t*3))*np.exp(-t/.05)+.6*band(n,900,5200)*env(n,.001,.035)
def drop(f0=900): n=int(.5*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(f0+700*np.minimum(1,t/.05))/SR)*np.exp(-t/.07)
def echo(x,d=.19,g=.42,k=4):
    y=np.zeros(len(x)+int(d*SR)*k); 
    for i in range(k+1): a=int(d*SR)*i; y[a:a+len(x)]+=x*g**i
    return y
def water(s): n=int(s*SR); y=.7*band(n,300,2200)+.4*band(n,2500,7000); t=np.arange(n)/SR; return y*np.minimum(1,t/.12)*np.minimum(1,(s-t)/.5)*(1+.25*np.sin(2*np.pi*1.7*t))
add(W['impact'],0,.35); add(W['bass_impact'],.9,.3)
for i,s in enumerate(b.S[1:],1):
    if 68<=s[0]<71.9: continue
    add(W['whoosh' if i%3 else 'zoom_whoosh'],s[0]-.12,.10 if i%2 else .13)
    for x in s[2]:
        if isinstance(x,tuple) and x[4]>.02: add(W['pop'],s[0]+x[4],.10)
add(W['zoom_whoosh'],15.3,.3); add(W['impact'],17.2,.3); add(W['reveal'],3.3,.22); add(W['bass_impact'],9.36,.3); add(W['bass_impact'],32.38,.35)
for t in (44.3,44.75,45.2,45.65,53.3,53.75,54.5,54.95,55.4,57.25,58.55,58.95,59.6,60.0,66.5,66.95,67.4,67.8,102.3,102.75,103.2): add(echo(dig(),.11,.25,2),t,.20)
for t,_ in b.X: add(W['impact'],t,.38)
add(echo(drop()),69.58,.5); add(echo(drop(1000)),70.34,.55); add(W['reveal'],70.95,.35)
add(water(2.6),71.0,.34); add(water(2.0),46.1,.14); add(water(1.9),48.9,.16); add(water(1.9),96.3,.18); add(water(1.3),100.85,.2); add(band(int(3.1*SR),1500,9000)*.5,76.8,.11)
for j in range(6): add(W['pop'],105.25+.16*j,.2)
for t in np.arange(74.2,75.6,.09): add(W['pop'],t,.07)
add(W['reveal'],90.05,.3); add(W['bass_impact'],87,.2)
v=rd('/home/claude/ooru-kathe/2027-01-01-mahalinga-naik-tunnel-man/voice/voice.mp3'); v=np.pad(v,(0,max(0,len(o)-len(v))))[:len(o)]
m=(v+o*.8)[:N]; m[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))
import wave
w=wave.open('mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.tanh(m*1.02)*32000).astype('<i2').tobytes()); w.close()
print('voice peak',abs(v).max(),'sfx rms',o.std(),'voice rms',v.std())
