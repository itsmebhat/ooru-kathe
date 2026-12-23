# matches every sentence of the script to the pauses in the voice -> subs.json, ../subtitles_kn.srt
import re,subprocess as sp,json,unicodedata as U,os
H=os.path.dirname(os.path.abspath(__file__))+'/..'
def dur(f): return float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def sil(f):
    o=sp.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=n=-36dB:d=0.1','-f','null','-'],capture_output=True,text=True).stderr
    return list(zip(map(float,re.findall(r'silence_start: ([\d.]+)',o)),map(float,re.findall(r'silence_end: ([\d.]+)',o))))
ln=lambda s:sum(U.category(c)=='Lo' or c.isdigit() for c in s)+.45*sum(U.category(c) in('Mn','Mc') for c in s)
# lines that are in the script but NOT in the voice files (checked with speech-to-text). Delete this when the new voice is in
MISSING={1:('ಮಣ್ಣು ಅಗೆಯಿತು. ಗಿಡ ಮುರಿಯಿತು.','ಆದ್ರೆ ಕೊನೆ ಎರಡರಲ್ಲೂ'),2:('ಹಾಗೆ ಶುರು ಆದ ನಂಬಿಕೆ','ಊರಿನ ಹೆಸರು ಹಾಕಿ')}
shots=[]
out=[];sils=[];off=0;GAPS=[]
for p in (1,2):
    f=f'{H}/voice/part{p}.mp3'; T=dur(f); S=[x for x in sil(f) if x[1]<T-.2]; S.append((T,T))
    txt=[l.strip() for l in open(f'{H}/panjurli_part{p}.txt',encoding='utf8') if l.strip()]
    sen=[s.strip() for l in txt for s in re.findall(r'[^.?!]+[.?!]+|[^.?!]+$',l) if ln(s)]
    i0=[i for i,q in enumerate(sen) if MISSING[p][0].startswith(q[:14]) and MISSING[p][0][:14]==q[:14]][0]; i1=[i for i,q in enumerate(sen) if q.startswith(MISSING[p][1])][0]; lost=sen[i0:i1]; sen=sen[:i0]+sen[i1:]; print('missing',len(lost),lost[0],'...',lost[-1])
    speech=T-sum(b-a for a,b in S); r=speech/sum(map(ln,sen)); n,m=len(sen),len(S); INF=1e9
    AN=[any(abs(off+x[1]-t)<.16 for t in shots) for x in S]; an=[0]
    for q in AN: an.append(an[-1]+q)
    cum=[0]                                  # speech time up to silence j
    for j in range(m): cum.append(cum[-1]+S[j][0]-(S[j-1][1] if j else 0))
    best=[[INF]*(m+1) for _ in range(n+1)]; bk=[[0]*(m+1) for _ in range(n+1)]; best[0][0]=0
    for i in range(1,n+1):
        for h in range(max(0,i-4),i):        # sentences h..i-1 share one stretch between two pauses
            pr=sum(ln(q) for q in sen[h:i])*r
            for j in range(1,m+1):
                for k in range(max(0,j-9),j):
                    if best[h][k]>=INF: continue
                    d=cum[j]-cum[k]; c=best[h][k]+(d-pr)**2/(pr+.3)-.5*min(S[j-1][1]-S[j-1][0],.5)+.35*(i-h-1)+.8*(an[j-1]-an[k])-.5*AN[j-1]
                    if c<best[i][j]: best[i][j]=c; bk[i][j]=(h,k)
    i,j=n,m; ends=[]; bad=0
    while i:
        h,k=bk[i][j]; a=S[k-1][1] if k else 0; b=S[j-1][0]; q=(cum[j]-cum[k])/(sum(map(ln,sen[h:i]))*r); bad+=q<.65 or q>1.5; tot=sum(map(ln,sen[h:i])); g=b
        for z in range(i-1,h-1,-1): g0=a+(b-a)*sum(map(ln,sen[h:z]))/tot; ends.append((g0,g)); g=g0
        i,j=h,k
    ends=ends[::-1]
    GAPS.append(dict(at=round(off+ends[i0][0],2),lines=[[q,round(ln(q)*r+.35,2)] for q in lost]))
    for s,(a,b) in zip(sen,ends):
        mid=[x for x in S if a<x[0] and x[1]<b]
        parts=[s]
        if len(s)>46:                        # long line: split near the middle, at a pause if there is one
            c=[m_.end() for m_ in re.finditer(r', | ',s) if .3*len(s)<m_.end()<.72*len(s)]; c.sort(key=lambda z:abs(z-len(s)/2)-(12 if s[z-2]==',' else 0)); z=c[0]; parts=[s[:z].strip(),s[z:].strip()]
        if len(parts)==2:
            g=a+(b-a)*ln(parts[0])/ln(s); near=[x for x in mid if abs((x[0]+x[1])/2-g)<.8]
            if near: x=min(near,key=lambda x:abs((x[0]+x[1])/2-g)); out+=[[off+a,off+x[0]+.05,parts[0]],[off+x[1]-.05,off+b,parts[1]]]
            else: out+=[[off+a,off+g,parts[0]],[off+g,off+b,parts[1]]]
        else: out.append([off+a,off+b,s])
    print('anchors',sum(AN),'part',p,n,'sentences',m,'pauses',bad,'doubtful',round(T,2)); sils+=[[off+a,off+b] for a,b in S]; off+=T+.5
out=[[round(max(0,a-.03),2),round(b+.12,2),s] for a,b,s in out]
for x,y in zip(out,out[1:]): x[1]=round(min(x[1],y[0]),2)
# seconds the missing lines would need, and where they belong
json.dump(dict(gaps=GAPS,subs=out,sil=sils,end=off-.5),open(os.path.dirname(os.path.abspath(__file__))+'/subs.json','w'),ensure_ascii=False,indent=0)
tc=lambda t:f'{int(t//3600):02}:{int(t//60%60):02}:{int(t%60):02},{int(round(t%1*1000))%1000:03}'
open(f'{H}/subtitles_kn.srt','w',encoding='utf8').write('\n'.join(f'{i+1}\n{tc(a)} --> {tc(b)}\n{s}\n' for i,(a,b,s) in enumerate(out)))
