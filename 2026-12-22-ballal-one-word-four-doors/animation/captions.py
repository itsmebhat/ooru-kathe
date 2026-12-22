# words.json (Whisper) + script spelling -> timing.js. "~" joins, "+n" eats n Whisper words, "*" punch word, "|" new caption
import json,re
W=json.load(open('words.json')); END=97.9
CAP="""*Ballal | was the | name of a | *KING | So how | did it reach | a *house in | *Tulunadu? |
If your | surname is | *Ballal | this one | is for *you |
The *Hoysala | *kings | the ones from | *Beluru and | *Halebidu | Many of them | carried | *one *name | *Ballala |
Around *1333 | one of them | *Veera *Ballala | came down | to our *coast | to *fight |
And how did | the war *end? | With a | *WEDDING | He married | the *Alupa | *princess | *Chikkayi *Tayi |
So he came | with an *army | and went back | as a | *son-in-law+3 | In *Tulunadu | that is a | *bigger | *responsibility |
After that | *Ballal became | a *title for | local *chiefs | And there were | *so *many |
*Kapu | *Katapadi | *Kuluru | *Panamburu | *Jeppu | *Moodubidire+2 |
It sounds like | a *bus *route | no? | Every *stop | had its own | *Ballal |
Were they all | *family of | that king? | The title was | a *claim | *Nobody can | *prove it | for every | *house |
Now the | *twist | This name was | *not *only | for *men | The *queen | *Chikkayi~Tayi | ruled this land | *herself | from *Barkuru |
And *women *chiefs | had their | own *title | *Ballalthi | There is an | *inscription | from *1673 | It names a | *Ballalthi | in *Sullia | And what | did she *own? |
A *KAMBALA | *field | *350 *years | *ago | A *woman | with her *own | *kambala *gadde |
Today | families from | *many | *communities | carry this *name | We are | *not *ranking | anyone |
So which *ooru | is *YOUR | *Ballal family | from? | Tell us in | the *comments | *Share this with | your *Ballal | friends | Follow | *Ooru~Kathe+2 | for more"""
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
