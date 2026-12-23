# trim long gaps without touching speed: cut.py <voice_raw> <words_in.json> <out.m4a> <words_out.json> a1-b1 [a2-b2 ...]  (raw seconds to remove)
import sys,json,subprocess
raw,wi,out,wo=sys.argv[1:5]; C=[tuple(map(float,q.split('-'))) for q in sys.argv[5:]]
keep=[];p=0
for a,b in C: keep.append((p,a)); p=b
keep.append((p,9999))
f=[]
for i,(a,b) in enumerate(keep): f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS"+(",afade=t=in:d=0.02" if i else "")+f"[s{i}]")
f.append(''.join(f'[s{i}]' for i in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=18[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-filter_complex',';'.join(f),'-map','[o]','-ar','44100','-c:a','aac','-b:a','192k',out],check=True)
W=json.load(open(wi)); m=lambda t:round(t-sum(max(0,min(t,b)-a) for a,b in C),2)
for q in W: q['s'],q['e']=m(q['s']),m(q['e'])
json.dump(W,open(wo,'w')); print('last word ends',W[-1]['e'])
