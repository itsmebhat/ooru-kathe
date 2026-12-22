# words.json (Whisper on voice_clean.m4a) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch, "|" new caption
import json,re
W=json.load(open('words.json'))
CAP="""They cut off | her *brother's *hand | and his *leg | Then *Kallurti | made a *vow |
If you have | a *brother | or a *sister | listen to this | till the *end |
This is *not | from a | history *book | It is from | a *paaddana | A *song | our elders carried | for *hundreds | of *years |
Her name was | *Kalamma then | and her brother | was *Beera | *Kalkuda | A *sculptor |
The song says | it was *he | who raised | the *giant | *Gommata | of *Karkala |
And when it | was done | he asked for | only *one thing | His *pay | and to go | *home |
But the king | said | *you will not | *make this for | *anyone else |
And he took | his *left hand | and his | *right leg |
*Beera did | *not *stop | He went | to *Venuru | and he carved | another | *Gommata | with *ONE *hand |
Far away | his sister | knew *nothing | She cooked | *good food | for him | and set out | to see | her *brother |
And on | the way | *she *heard |
She reached him | She asked | *what happened | *to you? |
He had | *stolen *nothing | He had | told *no *lie | This was | the *price of | *good work |
He had stayed | *silent | all that time | *SHE did | *not |
The song says | brother and sister | *vanished together | and they | came back | as *daivas | *Kalkuda | and *Kallurti |
Now the *twist | Go to *Karkala | There is an | *inscription | from *1432 | It has the | king's *name | It does *not say | *Kalkuda |
And between the | *Karkala statue | and the | *Venuru statue | there are | *172 *years | So history | *cannot tell us | who carved | them *both |
But for | our *elders | the answer was | *always | in the *song |
There are | many *versions | of this story | *Which one did | your *ajji | tell you? | Tell us in | the *comments |
And send this | to your *brother | or your *sister | Follow | *Ooru~Kathe | for more"""
i=0;out=[]
for ch in CAP.replace('\n',' ').split('|'):
    ws=[]
    for tok in ch.split():
        n=1;m=re.search(r'\+(\d)$',tok)
        if m:n=int(m.group(1));tok=tok[:m.start()]
        w=W[i:i+n]
        a=re.sub(r'\W','',tok).lower();b=re.sub(r'\W','',''.join(x['w'] for x in w)).lower()
        if a!=b: print('spelling',tok,'<-',[x['w'] for x in w],w[0]['s'])
        i+=n; ws.append([tok.lstrip('*').replace('~',' '),int(tok[0]=='*'),w[0]['s']]); e=w[-1]['e']
    out.append([ws[0][2]-.03,e,ws])
assert i==len(W),(i,len(W))
for a,b in zip(out,out[1:]): a[1]=round(min(b[0],a[1]+.5) if b[0]-a[1]<.5 else a[1]+.35,2)
out[0][0]=0; out[-1][1]=105.8
open('timing.js','w').write('window.CAPS='+json.dumps(out)+';\n'); print(len(out),i)
