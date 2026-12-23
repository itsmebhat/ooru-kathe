# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=82.2
CAP="""*Bhandary | means *keeper | of the *treasury. | So... | who held | the *KEYS? |
If your surname | is *Bhandary, | this one | is about *YOU. |
Start with an | old *Sanskrit word. | *Bhandara. | A *treasury. | A *storehouse. |
And the person | in charge of it? | *Bhandary. |
So this name | began as | a *job. | And think | about *that job. |
*Gold. | *Grain. | Everything | the *king owned... | behind | *one *door. |
And one person | with the *key. |
You don't give | that key to | the *strongest man. | You give it | to the one | you *TRUST. |
Every house | still has one, no? |
The person | who knows | exactly where | the *chakkuli | is *hidden. | And how many | are *left. |
That is your | family *Bhandary. |
Now the *twist. |
Go to *sea. | On the old *ships, | Indian sailors | had a *Bhandary too. |
But he was not | guarding | any *gold. |
He was... | the *COOK. |
And honestly, | on a ship, | in the middle | of the *ocean... | *FOOD is | the *treasure. |
So who are | the *Bhandary | families? |
*Not *one | community. | You find | the name | on *our *coast, | in *Goa, | in *Maharashtra, | in *Punjab, | even in *Nepal. |
Same *word. | *Different families. | We are *not saying | they are | all *related. |
*Bhandary | with a *Y, | or with an *I? | How does | *YOUR family | *spell it? | Tell us in | the *comments. |
And *share this | with your | *Bhandary friends. |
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
