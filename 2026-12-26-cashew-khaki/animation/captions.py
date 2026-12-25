# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=108.2
CAP="""Police *khaki | started in | *Mangaluru. | And the colour | came from | cashew's *COUSIN. |
So next time | police stop you | near *Majestic | in Bangalore, | look at | that *khaki. | It is from | *Tulunadu. |
*Wait. | First, | the *cashew. |
It is *not | even Indian. | The *Portuguese | brought it | from Brazil | to *Goa. | The books say, | to hold | the *soil. |
But *imagine | one sailor | on that ship. | *Rust everywhere. | He rubs | *cashew oil on it | and says, | "Super, *no?" |
That part is | my *imagination. | The soil part | is *true. |
Now *1851. | *Balmatta. | A weaver | called *Haller | comes from | Europe. |
He needs | a colour | that hides *DIRT. | In *Mangaluru. | In the *rain. | *Good luck. |
Then he finds | a *wild nut. | Cashew's *cousin. | Washermen | used it to | *mark clothes. |
He *boils, | he *dips, | he *waits... | *KHAKI! |
And a *1904 journal | says the | *first police | to wear | khaki cloth | were the police | in *Mangalore. |
*Cousin | became *police. | And cashew? | Cashew went into | *BUSINESS. |
*1925. | *Jeppu. | India's first | organised | *cashew factory. |
And today, | one out of | every *FOUR | cashews processed | in India | goes through | *Tulunadu, | Udupi and | Dakshina~Kannada. |
Now open | the cashew | association's *book | for Karnataka. | Read the *names. |
*Kamath. | *Prabhu. | *Pai. | *Nayak. | *Shenoy. | Konkani homes | know these | names well. |
Number *one? | *KAMATH! | Number *two? | *SHETTY! |
So one cousin | *catches you. | The other one | comes in your | *kaju *katli. |
Is your *surname | in the cashew | business? | *Yes or *no? | Comment below. |
*Send this | to one | *police friend | and one *Kamath. |
Follow | *Ooru *Kathe."""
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
