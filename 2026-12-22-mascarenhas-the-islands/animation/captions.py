# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=[w for w in json.load(open('words.json')) if re.sub(r'\W','',w['w'])]; END=102.95; CUTS=[(57.92,.05),(84.15,.3)] # (time, seconds) taken out of pauses over 0.6 s
T0=lambda q: round(q-sum(d for a,d in CUTS if q>a),2)
for w in W: w['s'],w['e']=T0(w['s']),T0(w['e'])
CAP="""Your friends | go to *Mauritius | for a *honeymoon. | But if | your surname is | *Mascarenhas... | they are going | to *YOUR | *islands. |
I~am | *serious. | Open the | *map. |
*Mauritius. | *Réunion. | *Rodrigues. | *Three islands | in the | *Indian *Ocean. | And together, | they have | *one *name. |
The | *Mascarene | *Islands. | Named after | a man called | *Pedro | *Mascarenhas. |
He was a | *Portuguese *sailor, | about *500 | years ago. | In *1528, | another *captain | named the islands | after *him. |
And that captain's | own *name? | *Rodrigues. | So he kept | *one *island | for *himself also. | *Smart man. |
Later, | *Pedro Mascarenhas | came to *Goa, | as the *Viceroy. | The *big *boss. |
Now, | where did *HE | get the *name? | From a | *small *place | in *Portugal. | It is | *still there. | It is called... | *Mascarenhas. |
So a *village | gave its name | to a *man. | And the man | gave it to | an *ocean | *full of *islands. |
Now the | *twist. | Come *home, | to *Mangaluru. | To *Falnir. |
There is | an *old *family | here, | known as the | *Mascarenhas | *PRABHUS. |
Yes. | *Two *surnames. | One from | *Portugal. | And one | from *HOME. |
One of them, | *Paul *Mascarenhas, | came *back | from captivity in | *Srirangapatna. | He had to | *start *again. | And he *did. | With a | *timber business, | right *here. |
So this name | crossed | an *ocean, | and a *prison... | and it | *still *stood *up | in *Mangaluru. |
We are *not | saying these families | come from *Pedro. | *Many families | share *one name. |
Are you a | *Mascarenhas?+2 | From *which | *ooru? | Tell us in | the *comments. |
*Share this with | your *Mascarenhas+2 | friends. | And ask them | for *one | *free *ticket | to *Mauritius. |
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
