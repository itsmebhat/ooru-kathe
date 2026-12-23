# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=95.6
# hand fixes, from the loudness curve: real start of the long words, 'Olo... khoira' split, "we're" split
f=lambda w,t,s,e:next(q for q in W if q['w'].startswith(w) and abs(q['s']-t)<1).update(s=s,e=e)
f('Olokhoira',19.2,18.7,19.62); f('Alva',6.9,6.72,7.1); f('Salator',57.9,57.72,58.2)
i=next(i for i,q in enumerate(W) if q['w'].startswith('Olokhoira') and q['s']>21); W[i:i+1]=[dict(w='Olo',s=21.38,e=22.05),dict(w='khoira',s=22.25,e=22.8)]
i=next(i for i,q in enumerate(W) if q['w']=="we're"); W[i:i+1]=[dict(w='we',s=83.2,e=83.35),dict(w='are',s=83.35,e=83.5)]
CAP="""Almost | *nineteen~hundred | years ago, | a *Greek *map... | may have had | *YOUR *surname | on it. |
*Alva. | If your surname | is *Alva, | stay with me. |
The man was | *Ptolemy. | He wrote down | *places from | all over | the *world. | And for | *our *coast, | he wrote | one *strange | *word. | *Olo-khoira. |
Say it | *slowly. | *Olo... | *khoira. |
A *historian | named *Saletore | looked at | that word | and said... | *wait. | This is | *Alvakheda. | The *land | of the *ALVAS. |
And *Alvakheda | was *real. | It was the | *kingdom of | the *Alupa | *kings, | who ruled | this coast | for *centuries. |
But the | old *stones | could *not | agree on | their *name. | *Alupa. | *Aluva. | *ALVA. | *Aluka. | *Alapa. |
*Five *spellings. | So next time | the *bank gets | your name | *wrong... | *relax. | It happened | to *kings also. |
And the | *meaning? | In *Tulu, | *aalpuni | is *to *rule. | That is | *one idea. | *Saletore himself | had *another one. | He linked it | to the *divine | *serpent. |
Now the | *twist. | There is | *another *Alva. | In *Mangaluru, | some *Catholic | *families | are also | *Alva. | And the | *same name | is found | *far *away, | in *Europe. |
So is it | the *same *Alva? | Some say | theirs came | from *Portugal. | *Nobody has | *settled it. |
One *name. | A *kingdom | on one side. | An *ocean | on the other. |
And we are | not saying | *every *Alva | comes from | the *kings. |
So, which | *Alva are | *YOU? | Tell us in | the *comments. |
*Share this with | your *Alva | *friends. | Not just | the ones from | the *college. |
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
