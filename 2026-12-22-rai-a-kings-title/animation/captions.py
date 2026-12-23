# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=86.0
for w in W:   # 0.1 s of the 0.69 s pause at 5.6 is cut in mix.py
    for k in 's','e': w[k]=round(w[k]-(.1 if w[k]>5.65 else 0),2)
CAP="""The *same title | that *landlords | in Bihar used... | is a *surname | in *Tulunadu. |
*Rai. | If your surname | is *Rai, | wait for | the *twist. | Because even | the *Oxford | dictionary | got *stuck | on *YOUR *name. |
First, | go *north. | There, | Rai comes | from *Raja. | *KING. |
*Rulers used it. | *Chieftains | used it. | *Landlords | in Bihar and | Uttar Pradesh | used it. |
The *Mughals | gave it | a *title. | Then the *British | made it | an *award. | *Rai *Sahib. | *Rai *Bahadur. |
And the spelling | kept *changing. | *Roy. | *Ray. | *Rao. |
One *king... | and *nobody | could agree on | the *spelling. |
*Simple, no? | Rai means *king. | *Finished. |
*Not *so *fast. | Now come *home, | to *Tulunadu. |
Oxford's book | of *surnames | has a | *separate entry | for *OUR *Rai. | A name found | in the *Bunt | community of | coastal *Karnataka. |
And the *meaning? | It says... | *unexplained. |
*Yes. | The *experts | in Oxford | do *not *know. |
A Tulu | *researcher has | *one *idea. | He puts *Rai | in a list with | *Alva, | *Ballal and | *Bhandary. | Names that | may have started | as *titles. |
So it could be | the *same *king. | Or it could be | a word of | *our *own, | that we *forgot. |
We are not | saying which | one is *right. |
But maybe | *your *ajja | *knows. | Ask him *tonight... | and tell us in | the *comments. |
*Share this with | your *Rai friends. | Follow | *Ooru~Kathe+2 | for more."""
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
