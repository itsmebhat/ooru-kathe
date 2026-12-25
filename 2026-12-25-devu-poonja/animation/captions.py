# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=98.05
CAP="""*ONE house. | No *leader. | And the man | next in line | suddenly had... | *other plans. |
This is | *Perinje *Guttu. |
*Manjanna *Poonja | had died. | The king said, | nobody to lead | in war? | Then hand over | your *power. |
By custom, | the *nephew | was next. | Everyone turned | to *look at him. | He started | looking at | the *roof. |
"War? *Me? | My *stomach | is not okay." |
His mother | sat *crying | in a dark room. |
In walks her son, | *Devu. | Age *SIXTEEN. | Today's *sixteen~year~old+3 | cannot get up | for *college. |
"Amma, | *I will go." |
"You? | You can't even | finish your *ganji." |
He said, | "A *tiger | gives birth | to a tiger. | Not a *rat." |
Somewhere, | the *nephew | felt that one. |
The enemy was | *Dugganna *Konde. | *Seven wars. | *Seven wins. |
So *Devu | trained with | his uncle. | Soon he was | *beating the teacher. | The uncle said, | ask for a gift. | Any normal boy | asks for *gold. | He asked for | his uncle's *daiva, | *Jumadi. |
On the | battlefield, | *Dugganna laughed. | "Boy, go home. | Your *mother | is calling." |
*Devu said, | "You talk very well. | Can you *fight also?" |
Very *brave line. | Next second, | he was stuck | under the | man's *armpit. | No war training | prepares you | for *THAT. |
Then, they say, | *Jumadi's strength | entered him. | He broke free | and *won the war. |
But some | tellings say, | years later, | he forgot a *promise | made to the daiva. | And that | changed *everything. |
Did your *ajji | tell you | this story? | *Comment below. |
*Send this to | that cousin | who *disappears | when there is work. |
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
