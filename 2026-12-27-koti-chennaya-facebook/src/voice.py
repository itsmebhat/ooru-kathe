import numpy as np,subprocess as sp,json
from plan import P
B='/home/claude/ooru-kathe/2026-12-23-koti-chennaya-youtube/';SR=44100
rd=lambda f:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',B+'voice/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
v=np.r_[rd('part1_full.mp3'),np.zeros(SR//2,np.float32),rd('part2_full.mp3')];print(len(v)/SR)
e=np.sqrt(np.convolve(v**2,np.ones(882)/882,'same'))
def snap(t,lo,hi):
    a,b=int(max(0,(t+lo))*SR),int((t+hi)*SR);return (a+int(np.argmin(e[a:b])))/SR
subs=json.load(open(B+'edit/subs.json'))['subs'];out=[];T=.05;shots=[];lines=[];segs=[]
o=np.zeros(int(200*SR),np.float32)
for i,(a,b,g,sh) in enumerate(P):
    if a is None:d=b;t0=T
    else:
        x=0 if a==0 else snap(a,-.08,.05);y=snap(b,-.06,.08);c=v[int(x*SR):int(y*SR)].copy();n=441;c[:n]*=np.linspace(0,1,n);c[-n:]*=np.linspace(1,0,n);o[int(T*SR):int(T*SR)+len(c)]+=c;d=y-x;t0=T
        for s0,s1,s in subs:
            if s0>=x-.15 and s1<=y+.3 and s0<y-.1:lines.append([round(T+s0-x,2),round(T+s1-x,2),s])
        segs.append((round(T,2),a,b))
    q=T if i else 0;L=T+d+g-q
    for s in sh:shots.append([s[0],round(q,3),round(q+L*s[1],3),*s[2:]]);q+=L*s[1]
    T+=d+g
END=round(T,2);sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','vo.wav'],input=o[:int(END*SR)].tobytes(),check=True)
json.dump(dict(end=END,shots=shots,lines=lines,segs=segs),open('tl.json','w'),ensure_ascii=False,indent=0);print(END)
for l in lines:print(l)
for s in shots:print(s[0],s[1],round(s[2]-s[1],2))
