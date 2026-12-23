# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=[w for w in json.load(open('words.json')) if re.sub(r'\W','',w['w'])]; END=104.55; CUTS=[(3.52,.05)] # (time, seconds) taken out of pauses over 0.6 s
for w in W:
    for a,d in CUTS:
        for k in 'se':
            if w[k]>a: w[k]=round(w[k]-d,2)
CAP="""Two people. | *Same *surname. | *Sherigar. | One family | played the *drums. | The other | guarded the *FORT. |
If your surname | is *Sherigar, | which family | are *YOU? |
First, | a small *test. | Write your *name | on a *bank *form. |
Now see how | the bank | writes it back. | *Sherigar. | *Sheregar. | *Shervegar. |
*Three spellings. | One *poor man, | standing in the | *same queue *again. |
But here is | the thing. | Those spellings | may be hiding | *two *different | *stories. |
Story *one.+1 | The *temple. |
Many *Devadiga | families also | use the name | *Sherigar. | The *musicians. | The *chende | you hear at | every *festival. |
Story *two.+1 | The *fort. |
A book | from *1909 | talks about | a community called | *Shervegar. | And it lists | their *titles. |
*Nayak. | *Rao. | And... *Sheregar. |
And the | *meaning? | *Sherve, | it says, | is an old | Kannada word | for an *ARMY. |
They were | the men of | the *Kote. | The *fort. | The kings of | *Keladi | brought *warriors | to guard | their *forts, | all along | this *coast. |
So now | *imagine. | *Two boys | in one *class. | The teacher calls... | *Sherigar! | *Both | *stand *up. |
One *grandfather | woke up | the *god | with a *drum. | The *other | stayed awake | *all *night, | on a | *fort *wall. |
And the | two boys? | *Fighting over | the last | *golibaje.+2 |
Did both names | come from the | *same *word? | We could not | find *proof. | So we are | *not saying it. |
And we are | not *ranking | anyone. | The *drum | or the *fort, | both were | *duty. |
So ask | at *home tonight. | Are you the | *temple Sherigar, | or the | *fort Sherigar? | Tell us in | the *comments. |
*Share this with | your *Sherigar | friends. |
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
