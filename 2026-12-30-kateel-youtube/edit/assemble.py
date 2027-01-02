# python3 assemble.py out.mp4 [kbit]  picture + bars + Kannada subtitles + voice + bed
import json,os,re,subprocess as sp,sys
from plan import LINES
H=os.path.dirname(os.path.abspath(__file__)); WK=os.environ.get('WK','/tmp/kf'); w=json.load(open(H+'/../voice/words.json')); X=['ffmpeg','-v','error','-y']
from film import END
V=w[-1]['e']; w=[x for x in w if abs(x['s']-372.97)>.01]; LIM=52; L=[]; cur=[]   # 372.97 = tiny leftover word
def add(g):
    s=' '.join(x['w'] for x in g)
    if len(s)>LIM: k=min(range(1,len(g)),key=lambda q:abs(len(' '.join(x['w'] for x in g[:q]))-len(s)/2)); add(g[:k]); add(g[k:])
    else: L.append([g[0]['s'],g[-1]['e'],s])
for x in w:
    if x['s']<31.3:
        if x['s'] in LINES: L.append([x['s'],x['e'],x['w']])
        else: L[-1][1]=x['e']; L[-1][2]+=' '+x['w']
        continue
    cur.append(x)
    if re.search(r'[.?!,"”]$',x['w']): add(cur); cur=[]
if cur: add(cur)
k=1
while k<len(L):       # join very short pieces with the line before, when it is the same sentence
    p,c=L[k-1],L[k]
    if c[0]>31.3 and p[0]>31.3 and not re.search(r'[.?!]$',p[2]) and c[0]-p[1]<.6 and len(p[2]+c[2])<40 and min(len(p[2]),len(c[2]))<16: p[1]=c[1]; p[2]+=' '+c[2]; L.pop(k)
    else: k+=1
for i,l in enumerate(L): l[0]=max(0,l[0]-.06); l[1]=min(l[1]+.35,L[i+1][0]-.12 if i+1<len(L) else END)
ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
open(H+'/../subtitles_kn.srt','w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{s}\n' for i,(a,b,s) in enumerate(L)))
if len(sys.argv)<2 or sys.argv[1]=='subs': [print(f'{a:.2f} {b:.2f} {s}') for a,b,s in L]; sys.exit()
import base64; th=base64.b64encode(open(H+'/../../2026-12-24-koragajja-youtube/thumbnail.jpg','rb').read()).decode(); tx="position:absolute;text-align:center;"
card=f"<div style='{tx}left:860px;width:940px;top:232px;font-size:54px'>ಮುಂದಿನ ಕಥೆ: ಕೊರಗಜ್ಜ</div><img style='position:absolute;left:890px;top:330px;width:880px;height:495px;border-radius:14px;box-shadow:0 0 0 4px rgba(243,239,230,.85)' src='data:image/jpeg;base64,{th}'><div style='{tx}left:110px;width:700px;top:640px;font-size:76px'>Ooru Kathe</div><div style='{tx}left:110px;width:700px;top:745px;font-size:42px'>subscribe ಮಾಡಿ</div><div style='{tx}left:0;width:1920px;top:876px;font-size:28px'>Story scenes made with AI. Voice: AI audio.</div><div style='position:absolute;left:335px;top:345px;width:250px;height:250px;border-radius:50%;border:4px solid rgba(243,239,230,.85);display:flex;align-items:center;justify-content:center;font-size:58px;line-height:1.25;text-align:center'>ಊರು<br>ಕಥೆ</div>"
T=WK+'/txt'; json.dump(dict(lines=L,card=card),open(WK+'/tl.json','w')); os.makedirs(T,exist_ok=True); sp.run(['node',H+'/text.js',WK+'/tl.json',T],check=True)
sp.run(X+['-f','lavfi','-i','color=black@0:s=1920x1080,format=rgba','-frames:v','1',T+'/none.png'],check=True)
F=lambda t:round(t*24); l=[]; pos=0
def put(f,n):
    if n>0: l.append(f"file '{f}'\nduration {n/24:.6f}\n")
for i,(a_,b_,s) in enumerate(L+[[V+.35,END,'card']]): x,y=max(F(a_),pos),F(b_); put(T+'/none.png',x-pos); put(f"{T}/{'card' if s=='card' else 'l%d'%i}.png",y-x); pos=max(y,x)
l.append(f"file '{T}/none.png'\n"); open(WK+'/t.txt','w').write(''.join(l))
KB=int(sys.argv[2]) if len(sys.argv)>2 else 1480
v=f"[0:v]pad=1920:1080:0:138:black[a];[1:v]fps=24,format=rgba[t];[a][t]overlay=eof_action=pass,fade=in:st=0:d=0.3,fade=out:st={END-.7}:d=0.7,format=yuv420p[v]"
sp.run(X+['-i',WK+'/pic.mp4','-f','concat','-safe','0','-i',WK+'/t.txt','-filter_complex',v,'-map','[v]','-t',str(END),'-r','24',*(['-c:v','libx265','-preset','fast','-tag:v','hvc1','-x265-params',f'log-level=error:vbv-maxrate={KB*4}:vbv-bufsize={KB*8}'] if 'hevc' in sys.argv else ['-c:v','libx264','-preset','veryfast','-maxrate',f'{KB*3}k','-bufsize',f'{KB*6}k']),'-b:v',f'{KB}k',WK+'/v.mp4'],check=True)
sp.run(X+['-i',H+'/../voice/voice.mp3','-i',WK+'/bed.wav','-filter_complex',f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.2dB,volume=0:enable='between(t,372.93,373.72)',apad=whole_dur={END}[vo];[vo][1:a]amix=2:normalize=0:duration=longest,alimiter=limit=0.84:level=0[a]",'-map','[a]','-t',str(END),'-c:a','aac','-b:a','160k',WK+'/a.m4a'],check=True)
sp.run(X+['-i',WK+'/v.mp4','-i',WK+'/a.m4a','-c','copy','-movflags','+faststart',sys.argv[1]],check=True); print(os.path.getsize(sys.argv[1])/1e6,'MB')
