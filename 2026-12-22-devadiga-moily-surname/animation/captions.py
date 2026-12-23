# words.json (Whisper on voice_raw.mp3) + script spelling + drum beats -> timing.js, beats.json. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
CUT=(1.62,1.81)   # the one pause over 0.6 s, shortened (mix.py cuts the same piece)
CD=CUT[1]-CUT[0]; END=107.0
fix=lambda s:round(s if s<=CUT[0] else max(CUT[0],s-CD),2)
SIL=[(1.47,2.24),(5.03,5.60),(6.51,6.95),(24.41,24.81),(30.01,30.37),(39.55,39.86),(41.30,41.57)]
W=[w for w in json.load(open('words.json')) if w['s']<105.4]
for w in W:
    for a,b in SIL:
        if a-.05<=w['s']<b and w['e']>b-.05: w['s']=b
    w['s']=fix(w['s']); w['e']=fix(w['e'])
CAP="""Close | *your *eyes. | Temple | festival. | What do you | hear *FIRST? |
The *CHENDE. |
You have heard it | *all *your *life. | But did you | ever ask... | *WHO | is playing it? |
If your surname | is *Devadiga, | or *Moily, | you already | *know. |
Traditionally, | it was the | *Devadiga families. | The *musicians | of our *temples. |
And look | at the name. | *Deva | is *God. | *Adiga... | one who *serves. | Their own | association gives | a more | *beautiful meaning. |
The one who | *entertains *God. |
Think about that. | Every *singer | in the world | wants a *big *star | in the *front *row. |
Their front row... | was *GOD. |
And it was | not only music. | In many temples, | when the deity | comes out for | the *procession, | *a~Devadiga+2 | walks in front, | with a *sword. | And the whole | temple goes | *quiet. |
They lit | the *lamps too. | *Hundreds | of them. | *One *by *one. |
Now the twist. |
The *same *hands | that played | in the temple... | also played | at the *WEDDING. |
Yes. | The *wedding *band. | It was their | traditional work | too. |
So maybe | your *grandparents' | wedding procession, | that music that | *woke *up the | whole village... | was a | *Devadiga family. |
First they called | the *god. | Then they called | the *madumaga, | who was *late | as usual. |
And today, | you will find | the name | *everywhere. | *Offices, | *colleges, | *Dubai, | *Mumbai. |
One small thing. | Some *Sherigar | families are | *Devadiga. | Some are *not. | That is a | different story, | for a different | *reel. |
So next festival, | when the | *chende starts... | don't just | *record it | on your phone. | Go and say | *thank *you. |
*Devadiga or | *Moily, | which one is in | *YOUR family? | Tell us in | the *comments. |
*Share this with | your *Devadiga | *friends. |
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
out[0][0]=0; out[-1][1]=END-.4
# ---- drum: [time, strength 0..1, kind]  kind c=chende, w=wedding drum, b=bell. Times are draft times.
B=[]
def pat(a,b,step,acc,g=1,k='c'):
    i=0
    while a+i*step<b-1e-6:
        q=acc[i%len(acc)]
        if q: B.append([round(a+i*step,3),round(q*g,2),k])
        i+=1
def hit(*ts,g=1,k='c'):
    for q in ts: B.append([q,g,k])
A=[1,.35,.5,.9,.35,.5,.8,.4]                 # 3+3+2
hit(4.31); hit(4.86,4.98,5.10,g=.45); hit(5.22,g=.7)
hit(5.70); pat(5.94,6.8,.12,[.5,.35,.9,.35]); 
pat(6.90,10.0,.31,[1,0,.5,.9,0,.5,.8,0],.8)                # heard it all your life
hit(10.26,10.86,11.46,g=1)                                  # WHO / is playing it
pat(12.0,16.2,.27,[1,0,.4,.8,0,.4,.7,.4],.6)                # the son
pat(16.38,21.3,.27,A,.8)                                    # players in a row
hit(21.5,22.6,23.75,24.62,25.5,26.0,g=.9); pat(26.9,30.0,.54,[.8,.5],.8)
pat(30.18,32.5,.27,A)                                       # entertains God
pat(33.3,36.9,.6,[.5,.35],.8)                               # the singer (soft)
hit(37.4,g=.6); hit(39.02,g=1,k='b')                        # GOD: one bell, then silence
pat(41.4,47.2,.98,[.9,.6]); hit(47.3,g=1)                   # procession: slow, stops for "quiet"
hit(50.1,50.5,51.0,g=.4); pat(51.3,54.3,.375,[.45,.6])      # lamps
hit(54.75,55.05,55.35,g=.8); pat(55.68,59.0,.27,A,.8); hit(59.32)
pat(59.95,63.6,.24,[1,.4,.7,.4],.85,'w'); pat(63.6,69.0,.24,[1,.4,.7,.7],.8,'w'); pat(69.1,70.7,.48,[.8,.5],.8,'w')
pat(70.8,72.5,.27,A,.8); pat(72.9,74.4,.24,[.6,.3],.7,'w'); pat(74.55,75.6,.12,[1,.6,.8,.6],1,'w')
pat(75.7,78.7,.36,[.8,.4,.6],.7); pat(78.88,81.9,.2,[1,.5,.7,.5],.75)
hit(82.0,g=.7); pat(83.1,89.7,.72,[.6,.4],.7)
pat(90.0,91.0,.5,[.5]); pat(91.2,94.2,.27,A); hit(94.5,95.1,95.8,g=.7)
pat(96.4,103.3,.27,A,.75); pat(103.5,105.0,.27,A,.8); pat(105.24,106.2,.12,[.8,.5,.7,.5]); hit(106.2)
B.sort()
open('timing.js','w').write('window.CAPS='+json.dumps(out)+';\nwindow.BEATS='+json.dumps(B)+';\nwindow.END=%s;\n'%END); json.dump(dict(cut=CUT,end=END,beats=B),open('beats.json','w')); print(len(out),'captions',len(B),'beats')
print(' '.join(f"{w['w']}@{w['s']}" for w in W))
