# python3 assemble30.py out.mp4  picture + bars + Kannada subtitles + voice + bed
import json,os,subprocess as sp,sys
from plan import LINES,END
H=os.path.dirname(os.path.abspath(__file__)); WK=os.environ.get('WK','/tmp/k'); w=json.load(open(H+'/../voice/words.json')); X=['ffmpeg','-v','error','-y']
L=[]
for x in w:
    if x['s']>=END: break
    if x['s'] in LINES: L.append([x['s'],x['e'],x['w']])
    else: L[-1][1]=x['e']; L[-1][2]+=' '+x['w']
assert len(L)==len(LINES)
for i,l in enumerate(L): l[0]=max(0,l[0]-.06); l[1]=min(l[1]+.35,L[i+1][0]-.12 if i+1<len(L) else END)
ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
open(H+'/../subtitles_first30.srt','w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{s}\n' for i,(a,b,s) in enumerate(L)))
json.dump(dict(lines=L,titles={}),open(WK+'/tl.json','w')); os.makedirs(WK+'/txt',exist_ok=True); sp.run(['node',H+'/text.js',WK+'/tl.json',WK+'/txt'],check=True)
inp=['-i',WK+'/pic.mp4']; v='[0:v]pad=1920:1080:0:138:black[a0];'
for i,(a,b,s) in enumerate(L): print(round(a,2),round(b,2),s); inp+=['-i',f'{WK}/txt/l{i}.png']; v+=f"[a{i}][{i+1}:v]overlay=enable='between(t,{a:.3f},{b:.3f})'[a{i+1}];"
n=len(L); inp+=['-i',H+'/../voice/voice.mp3','-i',WK+'/bed.wav']
v+=f"[a{n}]fade=in:st=0:d=0.3,fade=out:st={END-.4}:d=0.4,format=yuv420p[v];[{n+1}:a]atrim=0:{END},aresample=48000,aformat=channel_layouts=stereo,volume=1.2dB,afade=out:st={END-.06}:d=0.06[vo];[vo][{n+2}:a]amix=2:normalize=0:duration=longest,alimiter=limit=0.84:level=0[a]"
sp.run(X+inp+['-filter_complex',v,'-map','[v]','-map','[a]','-t',str(END),'-r','24','-c:v','libx264','-preset','veryfast','-b:v','8M','-maxrate','12M','-bufsize','16M','-movflags','+faststart','-c:a','aac','-b:a','192k',sys.argv[1]],check=True); print(os.path.getsize(sys.argv[1])/1e6,'MB')
