# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=98.2
CAP="""Shetty | and *Shettigar. | *Same word inside. | Two *DIFFERENT | *stories. |
If your surname | is *Shettigar, | there may be | a *treasure | in your *ajji's | *cupboard. | I'll tell | you *why. |
First, | the *word. |
Shetty was | an *old *title. | A *merchant. | A person | of *trade. |
And a book | from *1909 says, | one *weaver | community | on our coast | called its leader | a *Settigar. | The one who | *advises *ten. |
*Ten people. | *One adviser. | Today, | every family | *WhatsApp group | has ten *advisers... | and *nobody | *listens. |
So one | *theory says, | *Shettigar began | as a *leader's | *title. | Then it became | a *family *name. |
And their craft? | The *handloom. |
A *local story says, | about *700 years ago, | the rulers of | *Barkuru | called *weavers here, | to make | *sacred cloth. |
That is | a *story. | But the saree | is *real. |
The *Udupi | *saree. | *Soft cotton. | *Light. | The one | your ajji wore | *every *day. |
In *2016, | it got its own | *GI *tag. | A big *honour. |
And just | *two years later, | somebody | *counted | the weavers. |
In two | full *districts... | only | *FORTY-FIVE | were left. |
Now the | *twist. | It did *not | end there. | People *came | *back to | the *loom. | *Young ones also. | And the *forty-five | became | *seventy-two. |
So go, | open *ajji's | *cupboard tonight. | If you find | an old | *Udupi saree, | don't let anyone | make it a | *mop *cloth. |
*Shetty or | *Shettigar, | which one is | in *YOUR family? | Tell us in | the *comments. |
*Share this with | your *Shettigar | friends. |
Follow | *Ooru~Kathe+2 | for more."""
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
