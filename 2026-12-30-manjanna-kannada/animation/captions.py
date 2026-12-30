# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=106.2
CAP="""He ate | *TWENTY *kilos | of rice | in *one sitting. | And then he | picked up | a *BRIDGE. |
This is not | a Marvel movie. | This is | *Suratkal. |
If your ajji | ever *scolded you, | you eat like | *Manjanne... | this is | *that man. |
*Agoli | *Manjanne. | The *Bhima of | *Tulunadu. |
And that name? | *Agoli is | a *huge | cooking *vessel. | The kind you see | at a *wedding. |
For us, | that feeds the | whole *ooru. | For *him... | that was | *lunch. |
But he *worked | for it also. |
Once, they say, | he carried home | a bundle of | *green *leaves | so *big, | that a *wild *pig | was stuck *inside. | And he did | *not notice. |
Then came | the day at | *Yermalu. |
Some people wanted | to *insult him. | They gave him | a bundle of | *sugarcane,+2 | and said, | *break *this. | But inside, | they had hidden | an *IRON *rod. |
He *broke it. | *Cane, *rod, | *everything. |
And the *prize | they promised? | They quietly | *ran *away. |
Did he *fight | them? | *No. | He just | picked up the | *stone *slab | from their stream. | Their *bridge. | And he *walked. | About *nine | *kilometres. | To the | *Bappanadu temple | in *Mulki. |
Imagine | their *faces | the next morning. | No *prize given. | And no *bridge | to go home. |
Now the | *twist. |
Many *heroes | of our land | became *daivas. | *Manjanne | did *not. | *Nobody built | a shrine for him. | He lived | only in *stories... | told to *children | at dinner time. |
And that *stone? | They say it is | *still there. | At *Bappanadu. | A *news report | found it lying | in a corner, | *forgotten. |
So next time | you go to | *Mulki, | *look for it. | Stand next to it, | and imagine | *lifting it | *alone. |
Did *your *ajji | tell you a | *Manjanne *story? | Tell us in | the *comments. |
*Share this with | the friend who | *eats like *him. |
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
