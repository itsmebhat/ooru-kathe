# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=98.9
CAP="""*Acharya. | *Achari. | *Achar. | Looks like | *ONE name. | Is it? |
If this is | your *surname, | somebody | carved it | on a *temple wall... | about | *1,300 years ago. |
First, | the word. | *Acharya | is *Sanskrit. | A *teacher. | One who shows | the *right *way. |
*Achari is | the *short form. | And *Achar is | even *shorter. | But say that one | in *Delhi... | and they will | bring you *pickle. |
Now, who uses | this name? | Some are | *Brahmin families. | *Teachers and | *scholars. |
And some are | *Vishwakarma | families. | The people of | *FIVE *crafts.+2 | *Wood. | *Iron. | *Bronze. | *Gold. | And *stone. |
But why is | a *sculptor called | a *teacher? | Because in old | temple *inscriptions, | the *master | *craftsman had | that same *title.+2 | *Achari. |
Think about it. | Who taught | a *stone to | become a *god? |
Now the *twist. | Go to | *Pattadakallu, | in north | Karnataka. | On one old | *sculpture, there is | a *signature. |
It says, | made by | *Baladeva. | Son of | *Duggi *Achari. | See that? | The *father used | *Achari. | The *son... | just *Baladeva. |
*1,300 years | before *Instagram, | the youngsters | were already | *dropping | the surname. |
And the craft | never left | our *coast. | *Shyamaraya | *Acharya, | from *Karkala, | learnt from | his *father, | and became one | of~Karnataka's | most respected | *sculptors. |
Same *root. | *Different families. | We're not | *ranking anyone. |
*Acharya, | *Achari, | or *Achar? | How does | *YOUR family | say it? | Tell us in | the *comments. |
*Share this with | your *Acharya | friends. | Follow | *Ooru~Kathe | for more."""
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
