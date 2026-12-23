# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
# The one pause over 0.6 s (5.04-5.75 raw) loses 0.16 s: cut 5.32-5.48, so draft time = raw time - 0.16 after it. mix.py does the same cut.
import json,re
W=json.load(open('words.json')); END=95.08
k=[i for i,x in enumerate(W) if x['w']=='Wait'][0]  # Whisper missed "Yes, Tamil." (found with voice.py zoom)
W[k:k+1]=[dict(w='Yes,',s=12.51,e=13.02),dict(w='Tamil.',s=13.25,e=13.64),dict(w='Wait',s=13.88,e=14.7)]; W[k+3]['s']=14.78
for x in W:
    if x['s']>5.4: x['s']=round(x['s']-.16,2); x['e']=round(x['e']-.16,2)
CAP="""*Hebbar | means | *ELDER | *Brahmins | But which | *Hebbar | are *YOU? |
If your | surname is | *Hebbar | your family | may speak | *Tulu | at home | Or | *Kannada | Or | *TAMIL | Yes, | *Tamil | Wait | for it |
First, | the word | *Hiriya | *Elder | *Haaruva | An old | Kannada word | for a | *Brahmin |
Join them | say it *fast | for a few | *hundred *years | and you get | *Hebbar |
So in a | *Hebbar house | even the | *one-year-old+3 | *baby | is an | *elder |
Now, | who are the | *Hebbar | families? |
*One | The *Tulu | *Hebbar | Tulu at home | and you find | many of them | around | *Puttur |
*Two | The *Havyaka | families | *Hebbar | is on their | *surname *list | too |
And *three | Here is | the *twist | Go to | *Hassan | Go to | *Mysuru | You will meet | the *Hebbar | *Iyengar |
They have | their own | *language | at home | It is called | *Hebbar *Tamil | Tamil | *mixed with | *Kannada | And they have | their own | *story | about | the *name |
They say, | *long *ago | a group of | *elderly | Kannada | Brahmins | went to meet | *Ramanuja | near | *Melukote | And he | *lovingly | called them | *Hiriya | *Haaruva |
That is | *their story | We can't | *prove it | But what | a way to | get a | *surname |
So imagine | *three *Hebbar | in *one *train | *Same *name | on the | *ticket | And *three | *different | *languages | when | *amma *calls |
We are | *not ranking | anyone | *Same *word | *different | *roads |
*Tulu, | *Havyaka | or *Iyengar? | Tell us in | the *comments | *Share this | with your | *Hebbar | friends | Follow | *Ooru~Kathe+2 | for more"""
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
    out.append([round(ws[0][2]-.03,2),e,ws])
assert i==len(W),(i,len(W))
for a,b in zip(out,out[1:]): a[1]=round(min(b[0],a[1]+.5) if b[0]-a[1]<.5 else a[1]+.35,2)
out[0][0]=0; out[-1][1]=END
open('timing.js','w').write('window.CAPS='+json.dumps(out)+';\n'); print(len(out)); print(' '.join(f"{c[0]}:{'_'.join(w[0] for w in c[2])}" for c in out))
