# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=[w for w in json.load(open('words.json')) if re.sub(r'\W','',w['w'])]; END=103.83; CUTS=[] # (time, seconds) to take out of pauses over 0.6 s; none needed
for w in W:
    for a,d in CUTS:
        for k in 'se':
            if w[k]>a: w[k]=round(w[k]-d,2)
CAP="""*Poojary. | You think it | only means | a *priest? | Wait till | you hear where | they *trained. |
If your surname | is *Poojary, | this one is | about *YOUR | *family. |
First, | the word. | *Pooje is *worship. | *Poojary is | the one who | *does it. |
So this name | began as | a *duty. | Then it became | a *family name. |
Now, in | *Tulunadu, | Poojary is | a name you hear | in many | *Billava homes. |
Traditionally, | they led | the *worship | at the *Garadi. | The shrine of | *Koti | and *Chennaya. |
And here is | the *twist. | The word | *Garadi... | means | a *GYM. |
Yes. | Long ago, | it was a | *training school. | *Archery. | *Martial *arts. | *Strength. |
And *Billava? | It comes from | *Billu. | The *bow. |
So think | about it. | The same | community held | the *lamp | in one hand... | and the *bow | in the other. |
And no *monthly | *membership. | Nobody joined | on January *first... | and *vanished | by the *tenth. |
Now come to | *Mangaluru, | a little over | a *hundred | years ago. | Many temples | were *closed | to them. |
So what | did they do? | They did | *not *wait | outside. |
A businessman | named *Koragappa | went to meet | *Narayana *Guru. | And in *1912, | the Guru came, | and consecrated | a *temple... | *open to them. |
You know it. | *Kudroli. | Today, *half | of Mangaluru | stands there | for *Dasara. |
And one more | *surprise. | Go up | the coast, | to *Maharashtra. | There is | a family called | *Pujare. | Temple priests... | who also grow | *Alphonso | *mangoes. |
*Same word. | A *different | family. | We are | *not saying | they are related. |
Poojary with | double *O, | or with a *U? | How does | *YOUR family | spell it? | Tell us in | the *comments. |
*Share this with | your *Poojary | friends. |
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
