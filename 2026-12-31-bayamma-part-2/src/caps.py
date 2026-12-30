import re,json
W=[(m[0],float(m[1]),float(m[2])) for m in re.findall(r'(\S+?)@([\d.]+)-([\d.]+)',open('asr.txt').read())]
# one token per heard word; | ends a caption, * marks yellow, _ joins two written words
T='''*ಬಾಯಮ್ಮ is *ಬಾಯಮ್ಮ everywhere. | But her *HUSBAND? | His name changes | every few *kilometres. | And all his names | are hiding *ONE *secret. | *Wait for it. | In *ಮಂಗಳೂರು, | he_is *ಪರ್ಬು. | "*ಪರ್ಬುಲೆ, | take your change!" |
Go past *ಮಲ್ಪೆ. | Some villages say, | *ನಾಯ್ಕೆರ್. | Reach *ಬ್ರಹ್ಮಾವರ. | Now he_is | *ನಾಯ್ಕ್‌ರು. | And in *ಗೋವಾ? | *ಪಾತ್ರಾಂವ್! | Poor man. | *FOUR *names. | And not one of them | is on his | *Aadhaar *card. |
We didn't make this up. | *YOU people told us, | in the *comments. | So what is | the *secret? | See what | each name *means. | *ಪರ್ಬು. | It comes from *ಪ್ರಭು. | *Lord. | *ನಾಯ್ಕೆರ್, *ನಾಯ್ಕ್‌ರು. | Sounds like *ನಾಯಕ. | *LEADER. | *ಪಾತ್ರಾಂವ್. |
That one is *Portuguese. | It means... *BOSS. | See it? | Different *ಊರು, | different *name. | But everywhere, | they are calling him | the *BOSS! | And *ಬಾಯಮ್ಮ? | We told you last time. | *ಬಾಯಿ, elder *sister. | No lord. | No leader. | No *boss. |
But go to that house, | and ask him | for something. | He_will say, | "One *minute. | I_will ask *her." | So who is the | *REAL *boss? | Same in your | house also, *no? | What do they call him | in YOUR *ಊರು? | Comment the *name, | and the *place. | And send this | to one *husband, |
who still thinks | he is the *boss. | Follow *Ooru_Kathe.'''.split()
n=len([t for t in T if t!='|']); print(n,len(W))
if n!=len(W):
    i=0
    for t in T:
        if t!='|':
            print(t,'<',W[i][0] if i<len(W) else None,end='; '); i+=1
    raise SystemExit
CAPS=[];g=[];i=0;WT=[]
for t in T:
    if t=='|': CAPS.append(g);g=[];continue
    h='*' in t; s=t.replace('*','').replace('_',' '); g.append([s,int(h),W[i][1],W[i][2]]); WT.append((s,W[i][1],W[i][2])); i+=1
out=[]
for k,g in enumerate(CAPS):
    a=g[0][2]; nx=CAPS[k+1][0][2]-.03 if k+1<len(CAPS) else 80.1; out.append([max(0,a-.03),min(nx,g[-1][3]+.45),[[s,h,x] for s,h,x,_ in g]])
json.dump(out,open('caps.json','w'),ensure_ascii=False); print(len(out),[ (round(b-a,1),[q[0] for q in g]) for a,b,g in out if b-a<.35])
