# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=92.47
CAP="""A Dutch | sailor named | a bay | *Saldanha | by *MISTAKE | And | the *name | *stayed |
If your | surname is | *Saldanha | this one | is for *you |
The year is | *1503 | A Portuguese | *captain | *António | de *Saldanha | is *lost in | *South *Africa |
He doesn't | know where | he is | So he does | what we all do | when the | *network | is *gone |
He climbs | *up | to *check | That was | *Table | *Mountain | The *first | *recorded | *climb |
And the bay | below got | his *name | *Saldanha's | *watering | *place |
Then in | *1601 | a *Dutch | *sailor comes | He reaches | a *DIFFERENT | *bay | further | *north |
He thinks | this must be | *Saldanha's | *bay | It was | *not |
But the name | *stayed there | Even today | that place | is called | *Saldanha *Bay | And the | *real one | became | *Table *Bay |
Now | the *surname | It may | come from | *Saldanya | a *town | in *Spain | So | a town became | a man's | *name | And the | man's name | became a | *town again |
And in | *Mangaluru? | *Konkani | families | who came | from *Goa | carry this | *name too | And some | add a *place | to it |
*Umzoor | *Saldanha | *Gadialgar | *Saldanha | Because here | *one Saldanha | is *never | *enough | You have | to ask | *WHICH | *Saldanha? |
We are | *not saying | these families | come from | that *captain | *Many families | share | *one *name |
So | *which | *Saldanha | are *you? | Tell us in | the *comments | *Share this | with your | *Saldanha | friends | Follow | *Ooru~Kathe | for more"""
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
open('timing.js','w').write('window.CAPS='+json.dumps(out)+';\n'); print(len(out))
