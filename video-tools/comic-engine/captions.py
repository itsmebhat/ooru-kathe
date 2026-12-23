# run inside <reel>/animation. cap.txt (script words) + words.json (Whisper) -> timing.js. usage: captions.py <end seconds>
# cap.txt: "|" new caption, "*" punch word, "{name}" anchor A.name = start of the next word, "a=b" show a, match b, "~" joins
import json,re,sys,difflib
W=json.load(open('words.json')); END=float(sys.argv[1]); N=lambda s:re.sub(r'\W','',s).lower()
toks=[];caps=[[]];anc={}
for tok in re.sub(r'(\{\w+\})',r' \1 ',open('cap.txt').read()).replace('|',' | ').split():
    if tok=='|': caps.append([]); continue
    m=re.fullmatch(r'\{(\w+)\}',tok)
    if m: anc[m.group(1)]=len(toks); continue
    p=tok[0]=='*'; tok=tok.lstrip('*'); a,_,b=tok.partition('='); caps[-1].append(len(toks)); toks.append([a.replace('~',' '),int(p),N(b or a)])
caps=[c for c in caps if c]; n,m=len(toks),len(W); wn=[N(q['w']) for q in W]
def sim(a,b): return 1 if a==b else difflib.SequenceMatcher(None,a,b).ratio()
D=[[0]*(m+1) for _ in range(n+1)]; B=[[0]*(m+1) for _ in range(n+1)]
for i in range(1,n+1): D[i][0]=-.4*i; B[i][0]=1
for j in range(1,m+1): D[0][j]=-.4*j; B[0][j]=2
for i in range(1,n+1):
    for j in range(1,m+1):
        D[i][j],B[i][j]=max((D[i-1][j-1]+2*sim(toks[i-1][2],wn[j-1])-.9,0),(D[i-1][j]-.4,1),(D[i][j-1]-.4,2))
i,j=n,m; T=[None]*n
while i or j:
    b=B[i][j]
    if b==0:
        i-=1;j-=1;T[i]=(W[j]['s'],W[j]['e'])
        if toks[i][2]!=wn[j]: print(f"  {W[j]['s']:.2f} script '{toks[i][0]}' heard '{W[j]['w']}'")
    elif b==1: i-=1; print(f"  missing '{toks[i][0]}'")
    else: j-=1; print(f"  extra {W[j]['s']:.2f} '{W[j]['w']}'")
for i in range(n):
    if T[i] is None:
        k=i
        while k<n and T[k] is None: k+=1
        s=T[i-1][1] if i else 0; e=T[k][0] if k<n else END
        if e-s<.05*(k-i): s=T[i-1][0]+.1
        for q in range(i,k): T[q]=(round(s+(e-s)*(q-i)/(k-i),2),round(s+(e-s)*(q-i+1)/(k-i),2))
out=[[max(0,round(T[c[0]][0]-.03,2)),T[c[-1]][1],[[toks[q][0],toks[q][1],T[q][0]] for q in c]] for c in caps]
for a,b in zip(out,out[1:]): a[1]=round(b[0] if b[0]-a[1]<.5 else a[1]+.35,2)
out[0][0]=0; out[-1][1]=END
A={k:max(0,round(T[v][0]-.03,2)) for k,v in anc.items()}; A['end']=END
open('timing.js','w').write('window.CAPS='+json.dumps(out)+';\nconst A='+json.dumps(A)+';\n'); print(A)
