# Never slow a shot with fire (the slowed fire breaks up): move the cut instead.
# python3 build.py gate1.json out.mp4 : cuts clips/ to the voice, one grade, 2.39 bars, Kannada subtitles, clip sound under the voice
import json,sys,subprocess as sp,tempfile,os
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); J=json.load(open(f'{H}/{sys.argv[1]}')); out=os.path.abspath(sys.argv[2]); W=tempfile.mkdtemp(); FF=['ffmpeg','-v','error','-y']
sp.run(['node',f'{H}/text.js',W],check=True)
S=J['shots']; F=lambda t:round(t*24)
for a,b in zip(S,S[1:]+[{'t':J['end']}]): a['n']=F(b['t'])-F(a['t'])
G="eq=contrast=0.95:saturation=0.86,colorbalance=rs=0.015:gs=-0.02:rm=0.02:gm=-0.015"
def shot(s):
    o=f"{W}/{s['id']}.mp4"; d=s['n']/24; enc=['-frames:v',str(s['n']),'-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-r','24']
    if s.get('missing'): sp.run(FF+['-loop','1','-framerate','24','-i',f"{W}/{s['id']}.png",*enc,o],check=True)
    else:
        v=s['speed']; slow=f"setpts=PTS/{v},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1," if v<1 else ''
        fr=f"crop={s['zoomcrop']},scale=1920:804:flags=lanczos,unsharp=5:5:0.5" if s.get('zoomcrop') else f"scale=1920:1080:flags=lanczos,crop={s['crop']}"
        sp.run(FF+['-ss',str(s['in']),'-i',f"{H}/../clips/{s['id']}.mp4",'-vf',f"{slow}{fr},setsar=1,eq=gamma={s['gamma']},{G},vignette=PI/7,noise=alls=7:allf=t,tpad=stop_mode=clone:stop=2,pad=1920:1080:0:138",'-an',*enc,o],check=True)
        sp.run(FF+['-ss',str(s['in']),'-i',f"{H}/../clips/{s['id']}.mp4",'-vn','-af',f"atempo={v},apad,atrim=0:{d+.3},afade=t=in:d=0.15,afade=t=out:st={d+.1}:d=0.2",'-ar','48000','-ac','2',f"{W}/{s['id']}.wav"],check=True)
with ThreadPoolExecutor(3) as e: list(e.map(shot,S))
open(f'{W}/l.txt','w').write(''.join(f"file '{W}/{s['id']}.mp4'\n" for s in S))
cl=[s for s in S if not s.get('missing')]; I=[];fc=[];v='0:v'
for i,(a,b,_) in enumerate(J['subs']): I+=['-i',f'{W}/sub{i}.png']; fc.append(f"[{v}][{i+2}:v]overlay=enable='between(t,{a},{b})'[v{i}]"); v=f'v{i}'
k=2+len(J['subs'])
for i,s in enumerate(cl): I+=['-i',f"{W}/{s['id']}.wav"]; fc.append(f"[{k+i}:a]adelay={int(s['t']*1000)}:all=1[a{i}]")
fc.append(''.join(f'[a{i}]' for i in range(len(cl)))+f"amix=inputs={len(cl)}:normalize=0,volume=-7dB[amb];[1:a]atrim=0:{J['end']},aresample=48000,aformat=channel_layouts=stereo[vo];[vo][amb]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5[au]")
sp.run(FF+['-f','concat','-safe','0','-i',f'{W}/l.txt','-i',f'{H}/../voice/part1.mp3',*I,'-filter_complex',';'.join(fc),'-map',f'[{v}]','-map','[au]','-t',str(J['end']),'-c:v','libx264','-b:v','10M','-maxrate','14M','-bufsize','20M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out],check=True)
