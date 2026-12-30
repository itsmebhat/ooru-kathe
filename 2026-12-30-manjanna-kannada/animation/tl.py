import json,re,subprocess,numpy as np,soundfile as sf
W=json.load(open('words.json')); a,sr=sf.read('raw.wav',dtype='float32')
o=subprocess.run('ffmpeg -hide_banner -i raw.wav -af silencedetect=n=-38dB:d=0.22 -f null -',shell=True,capture_output=True,text=True).stderr
ST=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)];EN=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
KEEP={11.41:.5,37.36:.45,111.29:.45,77.31:.32,7.66:.3,95.11:.3}
line_end=[max(w['e'] for w in W if w['l']==l) for l in range(23)]
cuts=[]
for s,e in zip(ST,EN):
    d=e-s; k=next((v for q,v in KEEP.items() if abs(q-s)<.06),None)
    if k is None: k=.34 if any(abs(s-x)<.25 for x in line_end) else .27
    if d>k: m=(s+e)/2; cuts.append((m-(d-k)/2,m+(d-k)/2))
F=int(.012*sr); out=None; p=0; parts=[]
for s,e in cuts+[(len(a)/sr,None)]:
    parts.append(a[int(p*sr):int(s*sr)]); p=e
out=parts[0]
for q in parts[1:]:
    r=np.linspace(0,1,F); out=np.concatenate([out[:-F],out[-F:]*(1-r)+q[:F]*r,q[F:]])
def nt(t):
    r=0;n=0
    for s,e in cuts:
        if t>s: r+=min(t,e)-s; n+=t>=e
    return t-r-n*.012
sf.write('v.wav',out,sr); END=round(len(out)/sr+.5,2); print('new length',len(out)/sr,'cuts',len(cuts))
for w in W: w['s']=round(nt(w['s']),3); w['e']=round(nt(w['e']),3)
LW=[[w for w in W if w['l']==l] for l in range(23)]
def T(l,k):
    if isinstance(k,int): return LW[l][k]['s']
    c=[w for w in LW[l] if k in w['w']]; assert c,(l,k); return c[0]['s']
lead=.06
S=[ # (fn or None, [(line,word,old)...], old end)
(None,[(0,0,.78),(0,3,1.5),(0,5,1.95)],2.6),
('shock',[(0,6,0)],0),
(None,[(1,0,2.62),(1,4,3.1)],3.37),
(None,[(1,5,3.4),(1,7,4.2),(1,8,4.62)],5.85),
('why',[(1,9,0)],0),
(None,[(2,0,5.95),(2,3,7.0),(2,4,7.7),(2,5,8.25)],9.6),
(None,[(3,0,9.66),(3,2,10.9),(3,3,11.75),(3,5,12.4),(3,7,13.66),(3,8,14.3)],15.15),
(None,[(4,0,15.24),(4,1,15.6),(4,2,16.6),(4,3,17.3)],18.35),
(None,[(5,0,18.45),(5,2,19.3),(5,3,19.85),(5,4,20.62),(5,6,21.9),(5,9,23.0)],23.38),
(None,[(6,0,23.45),(6,1,24.9),(6,2,25.2),(6,4,25.8),(6,5,26.15),(6,6,27.4),(6,8,28.0),(6,9,28.19),(7,0,28.75)],29.7),
(None,[(7,5,29.8),(7,6,30.2),(7,7,30.62)],31.58),
(None,[(8,0,31.64),(8,2,33.6),(8,3,34.4),(8,6,35.3),(8,8,35.9),(8,11,36.65),(8,12,37.35),(8,13,38.26),(8,14,38.95)],40.08),
(None,[(9,0,40.13),(9,2,41.05),(9,4,41.8)],42.18),
(None,[(10,0,42.23),(10,2,43.2),(10,4,44.23),(10,7,45.3),(10,8,46.25),(10,11,47.2),(10,12,47.73),(10,13,48.0),(10,15,49.62),(10,18,50.3)],50.6),
(None,[(11,0,50.7),(11,1,51.02),(11,2,51.9),(11,4,52.8)],53.38),
(None,[(12,0,53.43),(12,2,54.3),(12,3,55.7),(12,5,56.3)],57.3),
(None,[(13,0,57.33),(13,3,58.61),(13,4,59.21),(13,7,60.2),(13,8,60.45),(13,9,61.6),(13,10,61.9)],62.88),
(None,[(14,0,62.93),(14,2,64.0),(14,4,64.7),(14,5,65.13),(14,6,65.9)],68.15),
(None,[(15,0,68.21),(15,1,69.44),(15,4,69.9),(15,5,70.48),(15,7,71.3),(15,10,71.85),(15,12,72.44)],73.45),
(None,[(16,0,73.51),(16,2,74.4)],74.85),
(None,[(17,0,74.9),(17,4,76.6),(17,6,77.45),(17,7,78.6),(17,8,79.21),(17,12,81.2),(17,16,82.31),(17,19,83.3)],84.95),
(None,[(18,0,85.01),(18,2,85.5),(18,3,86.2),(18,5,87.1),(18,7,89.11),(18,8,89.3),(18,11,90.5),(18,15,91.44)],92.15),
(None,[(19,0,92.21),(19,1,93.35),(19,3,94.0),(19,6,94.9),(19,8,95.7),(19,10,96.25),(19,12,96.9)],98.1),
(None,[(20,0,98.21),(20,2,98.8),(20,4,100.5),(20,5,101.1)],101.75),
(None,[(21,0,101.81),(21,3,103.0),(21,5,103.4)],104.05),
(None,[(22,0,104.11),(22,1,104.5)],106.1)]
TL=[]
for i,(fn,K,oe) in enumerate(S):
    ks=[[round(max(0,T(l,k)-lead),3),t] for l,k,t in K]
    if i==0: ks[0][0]=0
    TL.append(dict(fn=fn,k=ks))
for i,(q,s) in enumerate(zip(TL,S)):
    q['a']=q['k'][0][0]; q['b']=TL[i+1]['k'][0][0] if i+1<len(TL) else END; q['k'].append([q['b'],s[2]])
    if not q['fn']:
        for (x0,y0),(x1,y1) in zip(q['k'],q['k'][1:]):
            r=(y1-y0)/max(x1-x0,1e-3)
            if r>1.9 or r<.4: print('rate',round(r,2),'line',s[1][0][0],'old',y0,y1,'dur',round(x1-x0,2))
# captions: 1-3 words, break at punctuation and long pauses
PUNCH='ಇಪ್ಪತ್ತು ಕಿಲೋ ಮನುಷ್ಯರಾ, ಸೇತುವೆಯನ್ನೇ ಯಾಕೆ ಸುರತ್ಕಲ್ ಅಜ್ಜಿ "ಮಂಜಣ್ಣನ ಇವರೇ. ಅಗೋಳಿ ಮಂಜಣ್ಣ. ಭೀಮ. ಪಾತ್ರೆ. ಮದುವೆ ಊರಿಗೆ ಮಧ್ಯಾಹ್ನದ ಊಟ! ಕೆಲಸ ಸೊಪ್ಪಿನ ಕಾಡುಹಂದಿ ಗೊತ್ತೇ ಎರ್ಮಾಳಿನ ಮರ್ಯಾದೆ ಕಬ್ಬಿನ ಮುರಿ ಕಬ್ಬಿಣದ ರಾಡ್ ಮುರಿದೇ ಕಬ್ಬು, ರಾಡ್, ಎಲ್ಲ. ಬಹುಮಾನ? ಓಡಿ ಜಗಳ ಇಲ್ಲ. ಕಲ್ಲು ಸೇತುವೆ! ನಡೆದ್ರು. ಒಂಬತ್ತು ಬಪ್ಪನಾಡು ಮುಖ ಸೇತುವೆ ವೀರರು ದೈವ ಆಗ್ಲಿಲ್ಲ. ಗುಡಿ ಕಥೆಯಲ್ಲಿ ಮಕ್ಕಳಿಗೆ ಕಲ್ಲು? ಬಪ್ಪನಾಡಲ್ಲಿ news ಯಾರಿಗೂ ಮೂಲ್ಕಿಗೆ ಹುಡ್ಕಿ. ಒಬ್ರೇ Comment friend ಕಳ್ಸಿ. ಊರು ಕಥೆ'.split()
C=[];cur=[]
def flush():
    global cur
    if cur: C.append(cur); cur=[]
for i,w in enumerate(W):
    cur.append(w); n=W[i+1] if i+1<len(W) else None
    if n is None or n['l']!=w['l'] or w['w'][-1] in '.!?,"' or n['s']-w['e']>.3 or len(cur)==3 or sum(len(q['w']) for q in cur)+len(n['w'])>17: flush()
i=0
while i<len(C): # join too-short captions
    if C[i][-1]['e']-C[i][0]['s']<.35:
        if i+1<len(C) and C[i+1][0]['l']==C[i][0]['l'] and len(C[i])+len(C[i+1])<4: C[i+1]=C[i]+C[i+1]; del C[i]; continue
        if i and C[i-1][0]['l']==C[i][0]['l'] and len(C[i])+len(C[i-1])<4: C[i-1]+=C[i]; del C[i]; continue
    i+=1
out=[[round(c[0]['s']-.03,2),c[-1]['e'],[[w['w'].strip('"') if 0 else w['w'],int(w['w'] in PUNCH or (w['l']==22)),w['s']] for w in c]] for c in C]
for p,q in zip(out,out[1:]): p[1]=round(min(q[0],p[1]+.5) if q[0]-p[1]<.5 else p[1]+.35,2)
out[0][0]=0; out[-1][1]=END
json.dump(TL,open('tl.json','w')); json.dump(W,open('words_new.json','w'),ensure_ascii=False)
open('an/timing.js','w').write('window.CAPS='+json.dumps(out,ensure_ascii=False)+';\nwindow.TL='+json.dumps(TL)+f';\nwindow.END={END};\n'); print(len(out),'captions END',END)
