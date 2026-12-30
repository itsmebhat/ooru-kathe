import json,re,subprocess,numpy as np,soundfile as sf
sr=44100; F=int(.012*sr); out=np.zeros(0,np.float32); W=[]; 
def words(n): return json.load(open(f'a/{n}.json'))['words']
J4=words('p4'); s4=next(o for i,o in enumerate(J4) if 'ಸಂಪಿಗೆ' in o['w']); i4=J4.index(s4)-1; endp4=J4[i4-1]['e']
J5=words('p4_1'); y0=next(o for o in J5 if o['w'].startswith('ಅಂದ್ರೆ') and o['s']>42)['e']; y1=next(o for o in J5 if o['w']=='ಏಳನೇ')['s']
PL=[('brahmara_p1',[],None),('p2',[],None),('p3',[],None),('p4',[],endp4+min(.2,max(.05,J4[i4]['s']-endp4-.06))),('p4_1',[(y0+.12,y1-.1)],None)]
print('next word at',J4[i4]['w'],J4[i4]['s'],'p4 ends after',J4[i4-1]['w'],endp4,'cut year',y0,y1)
for pi,(n,xc,end) in enumerate(PL):
    a,_=sf.read(f'a/{n}.wav',dtype='float32'); J=words(n)
    o=subprocess.run(f'ffmpeg -hide_banner -i a/{n}.wav -af silencedetect=n=-40dB:d=0.25 -f null -',shell=True,capture_output=True,text=True).stderr
    S=[float(x) for x in re.findall(r'silence_start: ([\d.-]+)',o)];E=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    le={}; 
    for w in J: le[w['l']]=w['e']
    stop=[w['e'] for w in J if w['w'][-1] in '.?!"']; cuts=[]
    for s,e in zip(S,E):
        if s<=0.05 or (end and e>end) or e>=len(a)/sr-.05: continue
        k=.62 if any(abs(s-x)<.3 for x in le.values()) else .42 if any(abs(s-x)<.25 for x in stop) else .26
        if n=='p4' and any('ಜೂಂಯ್' in w['w'] and abs(w['e']-s)<.6 for w in J): k=.8
        if e-s>k: m=(s+e)/2; cuts.append((m-(e-s-k)/2,m+(e-s-k)/2))
    cuts=sorted([c for c in cuts if not any(c[0]<b and c[1]>q for q,b in xc)]+xc)
    st=max(0,J[0]['s']-.12); en=end or min(len(a)/sr,J[-1]['e']+.3); p=st; ps=[]
    for s,e in cuts:
        if s>p and e<en: ps.append((p,s)); p=e
    ps.append((p,en)); q=None; mp=[]; 
    for s,e in ps:
        c=a[int(s*sr):int(e*sr)]
        if q is None: q=c; mp.append((s,e,0.))
        else:
            r=np.linspace(0,1,F); mp.append((s,e,(len(q)-F)/sr)); q=np.concatenate([q[:-F],q[-F:]*(1-r)+c[:F]*r,c[F:]])
    fd=int(.03*sr); q[-fd:]*=np.linspace(1,0,fd)
    g=10**((-24.8+float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(f'ffmpeg -hide_banner -i a/{n}.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr)[-1])*-1)/20)
    off=len(out)/sr+(.7 if pi else 0)
    if pi: out=np.concatenate([out,np.zeros(int(.7*sr),np.float32)])
    for w in J:
        for s,e,t in mp:
            if s-.02<=w['s']<e-.03: W.append(dict(w=w['w'],part=pi+1,l=w['l'],s=round(off+t+w['s']-s,2),e=round(off+t+min(w['e'],e)-s,2)))
    out=np.concatenate([out,q*g]); print(n,'raw',round(len(a)/sr,1),'->',round(len(q)/sr,1))
sf.write('voice.wav',out,sr); json.dump(W,open('words.json','w'),ensure_ascii=False); print('total',len(out)/sr,len(W),'words')
