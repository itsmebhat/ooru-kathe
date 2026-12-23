# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=[w for w in json.load(open('words.json')) if re.sub(r'\W','',w['w'])]; END=75.48; CUTS=[] # (time, seconds) to take out of pauses over 0.6 s; none needed
for w in W:
    for a,d in CUTS:
        for k in 'se':
            if w[k]>a: w[k]=round(w[k]-d,2)
CAP="""In | *1787, | a *Pinto *plot | tried to | change who | ruled *GOA. |
If your surname | is *Pinto, | this one | is for *you. |
Goa was under | the *Portuguese. | And in a village | called *Candolim, | some *priests | had *had *enough. |
*Why? | One reason was | *promotion. | They were | *passed *over | for bishop posts. |
So they made | a *plan. | End Portuguese | rule in *Goa. | They even | contacted | *Tipu *Sultan | for help. |
And how did | the *secret | come out? | One account | says... | a *BAKER. |
They wanted him | to *poison | the army's *bread. | He went *straight | to the | *authorities. |
Never trust | your *secret | to the man | who makes | your *breakfast. |
*47 people | were *caught. | *17 of them | were *priests. |
And history | named it... | the *Pinto *Revolt. |
Now the *twist. | Out of | those *47, | how many | were actually | *Pintos? |
One account | says... | only *THREE. | And one of them | was let *off. |
*Three Pintos. | And the | whole revolt | got *their *name. |
We're *not saying | every Pinto | comes from | that family. | *Many families | carry this *name. |
Pinto from | *Mangaluru, | *Goa, | or *Mumbai? | Tell us in | the *comments. |
*Share this with | your *Pinto | friends. |
Follow | *Ooru~Kathe | for more."""
i=0;out=[]
for ch in CAP.replace('\n',' ').split('|'):
    ws=[]
    for tok in ch.split():
        n=1;m=re.search(r'\+(\d)$',tok)
        if m:n=int(m.group(1));tok=tok[:m.start()]
        w=W[i:i+n]
        a=re.sub(r'\W','',tok).lower();b=re.sub(r'\W','',''.join(q['w'] for q in w)).lower()
        if a!=b: print('spelling',tok,'<-',[q['w'] for q in w],w[0]['s'])
        i+=n; ws.append([tok.lstrip('*').replace('~',' '),int(tok[0]=='*'),w[0]['s']]); e=w[-1]['e']
    out.append([round(ws[0][2]-.03,2),e,ws])
assert i==len(W),(i,len(W))
for a,b in zip(out,out[1:]): a[1]=round(min(b[0],a[1]+.5) if b[0]-a[1]<.5 else a[1]+.35,2)
out[0][0]=0; out[-1][1]=END
open('timing.js','w').write('window.CAPS='+json.dumps(out)+';\n'); print(len(out),'captions')
