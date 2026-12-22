# words.json (Whisper) + the script's spelling -> timing.js. "~" joins words shown together, "+n" eats n Whisper words, "*" = punch word, "|" = new caption.
import json, sys
W=json.load(open(sys.argv[1])); SH=0.55
W=[dict(w=x['w'],s=x['s']-(SH if x['s']>19.8 else 0),e=x['e']-(SH if x['e']>19.8 else 0)) for x in W]
CAP="""For *THIRTEEN days, | Mangaluru was *NOT | under~the+2 *British. | And one of | the men behind~it+2 | was a *GOWDA. |
If your *surname | is *Gowda, | this is a *story | you should | tell your *children. |
The year is | *1837. | *Twenty years | *BEFORE the | famous revolt | of *1857. |
The British had | taken over *Kodagu. | And in *Sullia, | farmers who | always paid tax | with their *crop | were told... | pay in *CASH. |
Imagine that. | No *bank. | No *UPI. | Only *paddy. |
So they | *rose up. | In *Sullia, | one *man | brought them *together. | *Kedambadi | *Ramaiah~Gowda. |
They took the | British *treasury | at *Bellare. | Then they *marched | to *Mangaluru. |
And on the | *fifth~of~April,+3 | they raised | their own *flag... | on a *hill. |
You know | that *hill. | *Bavutagudde.+2 | *Bavuta, a flag. | *Gudde, a hill. | You~have passed it | a *hundred times. | Now you *know. |
*Thirteen days later, | the *British army | came back, and | took the *city. |
Now the *twist. | The rebels were | fighting for a | *leader called | *Kalyanaswamy. | But he was | *already in a | British *jail. |
So *who was | leading the march? | *Another man... | using his *name. | One *account says, | that was | *Ramaiah Gowda's | *idea. |
And the word | *Gowda? | It began as | a *title. | The *head of | a *village. | The one people | *followed. |
Many *communities | use this name. | We are *not | saying this is | every *Gowda's | family story. |
But today, | his *statue stands | on that | same *hill. | Next time | you pass... | *look *up. |
Which *ooru is | *YOUR Gowda | family from? | Tell us in | the *comments. | *Share this with | your *Gowda friends. | Follow *Ooru~Kathe+2 | for more."""
i=0; out=[]
import re
for ch in CAP.replace('\n',' ').split('|'):
    ws=[]; s0=None
    for tok in ch.split():
        n=1; m=re.search(r'\+(\d)$',tok)
        if m: n=int(m.group(1)); tok=tok[:m.start()]
        p=tok.startswith('*'); w=W[i:i+n]; i+=n
        ws.append([tok.lstrip('*').replace('~',' '),int(p),round(w[0]['s'],2)]); e=w[-1]['e']; dbg=[x['w'] for x in w]
        if '--v' in sys.argv: print(tok,dbg)
    out.append([ws[0][2]-.02,e,ws])
assert i==len(W),(i,len(W))
for a,b in zip(out,out[1:]): a[1]=round(min(b[0],a[1]+.45) if b[0]-a[1]<.45 else a[1]+.3,2)
out[0][0]=0; out[0][2][0][2]=0; out[-1][1]=round(out[-1][1]+.8,2)
D=103.6
open('timing.js','w').write("// Built by maketiming.py from words.json. Do not edit by hand.\n(typeof window!=='undefined'?window:globalThis).TIMING = "+json.dumps(dict(duration=D,voice=True,cap=[[round(a,2),b,c] for a,b,c in out],at=dict(thirteen=.36,**{'not':2.5},men=4.2,gowda=6.78,wipe=7.32,scene2=7.65,story=10.15)))+";\n")
print(len(out),'captions, voice words',len(W))
