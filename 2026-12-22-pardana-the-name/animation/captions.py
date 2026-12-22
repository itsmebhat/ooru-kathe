# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch, "|" new caption
import json,re
W=json.load(open('words.json'))
CAP="""Tamil says *PAATTU | Kannada says *HAADU | and Tulu says | *PAADDANA | *Three words | from *ONE *mother |
If you speak | any *South~Indian+2 | *language | that *mother | is *yours also |
*Long long ago | before *Tulu | before *Kannada | before *Tamil | there was | one *old *language | Scholars call it | *Proto-Dravidian+2 |
And she had | a small *word | *PAADU | *to *sing |
Then her | children *grew~up+2 | They *left *home | and each one | took that *word | along |
Tamil *kept it | *PAATTU | a *song | Malayalam *kept it | *PAATTU | Telugu *kept it | *PAATA |
But *Kannada? | Kannada did | something *naughty | It *took the *P | and made it *H | *PAADU became | *HAADU |
And not only | that word | Flower was *POO | Kannada made | it *HOO | Pig is *PANJI | in Tulu | In Kannada | *HANDI |
And *Tulu? | Tulu kept | the *P *safe | like *ajji keeps | every *plastic *cover |
So from that | old word *PAADU | Tulu made | its *own | *PAADDANA | The thing | that is *SUNG |
Now the *twist | For the others | it became | a *song | *Three minutes | *four minutes |
For *us | it became our | *history *book | Our *heroes | our *daivas | our *ooru | all inside | a *song | And one of them | the *PAADDANA | of *SIRI | takes about | *25 *HOURS | to sing |
Nobody *wrote | it *down | for *hundreds | of *years | Our people | *carried it | in the *voice |
*PAADDANA | or *PAARDANA? | How do they | say it in | *YOUR house? | Tell us in | the *comments |
*Share this with | your *Tulu friends | Follow | *Ooru~Kathe+2 | for more"""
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
out[0][0]=0; out[-1][1]=104.6
open('timing.js','w').write('(typeof window!=="undefined"?window:globalThis).CAPS='+json.dumps(out)+';\n'); print(len(out))
