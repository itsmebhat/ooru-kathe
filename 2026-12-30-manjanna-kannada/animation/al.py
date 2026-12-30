import torch,json,re,numpy as np,soundfile as sf,torchaudio.functional as TF,uroman
from transformers import AutoModelForCTC,AutoTokenizer
N='MahmoudAshraf/mms-300m-1130-forced-aligner'
m=AutoModelForCTC.from_pretrained(N).eval(); V=json.load(open(__import__('glob').glob('/root/.cache/huggingface/hub/models--MahmoudAshraf*/snapshots/*/vocab.json')[0]))
a,_=sf.read('r16.wav',dtype='float32'); W=30*16000;C=2*16000; E=[]
with torch.inference_mode():
    for s in range(0,len(a),W):
        lo=max(0,s-C); hi=min(len(a),s+W+C); z=a[lo:hi]; z=(z-z.mean())/(z.std()+1e-7)
        o=m(torch.tensor(z)[None]).logits[0].log_softmax(-1); k0=(s-lo)//320; n=(min(len(a),s+W)-s)//320; E.append(o[k0:k0+n])
E=torch.cat(E); U=uroman.Uroman()
txt=open('/home/claude/ooru-kathe/2026-12-30-manjanna-kannada/voice/gnani_text.txt').read(); L=[]
toks=[];own=[];wd=[]
for li,l in enumerate(x for x in txt.split('\n') if x.strip()):
    for w in re.sub(r'<[^>]+>','',l).split():
        r=re.sub(r'[^a-z]','',U.romanize_string(w,lcode='kan').lower()).replace('mttaa','ntaa'); i=len(wd); wd.append([w,li,r])
        for c in r: toks.append(V[c]); own.append(i)
bl=V.get('<blank>',V.get('<pad>',0)); al,sc=TF.forced_align(E[None],torch.tensor([toks]),blank=bl); sp=TF.merge_tokens(al[0],sc[0].exp(),blank=bl)
assert len(sp)==len(toks); out=[]
for i,(w,li,r) in enumerate(wd):
    q=[s for s,o in zip(sp,own) if o==i]; out.append(dict(w=w,l=li,s=round(q[0].start*.02,2),e=round(q[-1].end*.02,2),p=round(float(np.mean([x.score for x in q])),2)))
json.dump(out,open('words.json','w'),ensure_ascii=False)
l=-1
for o in out:
    if o['l']!=l: l=o['l']; print()
    print(f"{o['s']}-{o['e']} {o['w']}({o['p']})",end=' ')
