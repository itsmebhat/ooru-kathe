# vertical teaser from a finished film. python3 teaser.py <film folder>  (needs edit/teaser_plan.py there, and vertical pictures in PV)
# teaser_plan.py: S=[(picture, voice start, voice end, movement, clip crop or None)], PV, VOICE=[files], PAD
import sys,os,json,re,subprocess as sp,shutil,importlib.util
TD=os.path.dirname(os.path.abspath(__file__)); D=os.path.abspath(sys.argv[1]); H=D+'/edit'; WK='/tmp/teaser_'+os.path.basename(D)[11:20]; os.makedirs(WK,exist_ok=True); os.environ['WK']=WK; sys.path.insert(0,H); os.chdir(H)
src=open(H+'/film.py').read().replace('W0,H0=1920,804','W0,H0=1080,1920').split("if __name__==")[0].replace('__file__',repr(H+'/film.py')); F={'__name__':'film'}; exec(src,F)
sp_=importlib.util.spec_from_file_location('plan',H+'/teaser_plan.py'); P=importlib.util.module_from_spec(sp_); sp_.loader.exec_module(P)
F['pic']=lambda k:f'{P.PV}/{k}.png'; FF=['ffmpeg','-v','error','-y']; CARD=4.0; GAP=.3
lines=[x[:3] for x in json.load(open(H+'/subs.json'))['subs']]; t=0; clips=[]; aud=[]; cap=[]
for n,(k,a,b,mv,crop) in enumerate(P.S):
    nx=P.S[n+1] if n+1<len(P.S) else None; cont=nx and abs(nx[1]-b)<.45; e=nx[1] if cont else b+GAP; d=e-a   # same voice stretch runs on, else a short breath
    fr=round((t+d)*24)-round(t*24); f=f'{WK}/{n:02}_{k}_{fr}.mp4'; enc=['-frames:v',str(fr),'-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-r','24',f]; gr=F['GR']+',vignette=PI/8,noise=alls=6:allf=t'
    if not os.path.exists(f):
        if crop: sp.run(FF+['-i',f'{D}/clips/{k}.mp4','-vf',f'fps=24,crop={crop},scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1,{gr},tpad=stop_mode=clone:stop=60','-an',*enc],check=True)
        else:
            p=sp.Popen(FF+['-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-vf',gr,*enc],stdin=sp.PIPE)
            for x in F['frames'](k,mv,fr,n): p.stdin.write(x.tobytes())
            p.stdin.close(); p.wait()
    clips.append(f); aud.append((a,e if cont else b+.12,t))
    for x,y,s in lines:
        if x>=a-.06 and x<b-.1: cap.append([t+x-a,min(t+y-a+.05,t+d),s])
    t+=d
END=t+CARD; bg=P.S[-1][0]
json.dump(dict(cap=cap,end=t),open(WK+'/cap.json','w'),ensure_ascii=False); T=WK+'/txt'; shutil.rmtree(T,ignore_errors=True); os.makedirs(T)
os.environ['COVER_SHIFT']=str(getattr(P,'COVER_SHIFT',0)); sp.run(['node',TD+'/teaser_text.js',WK,H,P.PV+'/'+P.COVER+'.png',P.COVER_TEXT,D+'/teaser_cover.jpg'],check=True)
open(WK+'/l.txt','w').write(''.join(f"file '{f}'\n" for f in clips)); inp=['-f','concat','-safe','0','-i',WK+'/l.txt','-loop','1','-framerate','24','-t',str(CARD),'-i',T+'/card.png']; v=f"[0:v]settb=1/24[a];[1:v]scale=1080:1920,setsar=1,format=yuv420p,fade=in:d=0.4,settb=1/24[b];[a][b]concat=n=2:v=1:a=0[c0];"
n=2
ev=[]
for i,(a,b,_) in enumerate(cap): b=min(b,cap[i+1][0]) if i+1<len(cap) else b; ev.append((round(a*24),round(b*24),f'{T}/c{i}.png'))
sp.run(FF+['-f','lavfi','-i','color=black@0:s=1080x1920,format=rgba','-frames:v','1',T+'/none.png'],check=True); L=[]; pos=0
for a,b,f in ev:
    a=max(a,pos)
    if a>pos: L.append((T+'/none.png',a-pos))
    if b>a: L.append((f,b-a)); pos=b
L.append((T+'/none.png',round(END*24)-pos+24)); open(WK+'/t.txt','w').write(''.join(f"file '{f}'\nduration {k/24:.6f}\n" for f,k in L)+f"file '{T}/none.png'\n")
inp+=['-f','concat','-safe','0','-i',WK+'/t.txt']; v+="[2:v]fps=24,format=rgba[x];[c0][x]overlay=eof_action=pass,format=yuv420p[v]"
sp.run(FF+[*inp,'-filter_complex',v,'-map','[v]','-t',f'{END:.3f}','-r','24','-c:v','libx264','-preset','fast','-crf','19','-maxrate','9M','-bufsize','18M',WK+'/v.mp4'],check=True)
vi=sum((['-i',D+'/voice/'+f] for f in P.VOICE),[]); N=len(P.VOICE); g=''.join(f"[{i}:a]aresample=48000,aformat=channel_layouts=mono{',apad=pad_dur=0.5' if i<N-1 else ''}[p{i}];" for i in range(N))+''.join(f'[p{i}]' for i in range(N))+f"concat=n={N}:v=0:a=1,asplit={len(aud)}"+''.join(f'[w{i}]' for i in range(len(aud)))+';'
for i,(a,b,o) in enumerate(aud): g+=f"[w{i}]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=in:d=0.01,afade=out:st={b-a-.02:.3f}:d=0.02,adelay={int(o*1000)}[q{i}];"
g+=''.join(f'[q{i}]' for i in range(len(aud)))+f"amix={len(aud)}:normalize=0:duration=longest,apad=whole_dur={END}[vo];[{N}:a]atrim={P.BED}:{P.BED+END},asetpts=PTS-STARTPTS,volume=3dB,afade=in:d=1[bd];[vo][bd]amix=2:normalize=0:duration=shortest,volume=2.6dB,alimiter=limit=0.84:level=0,afade=out:st={END-1.2:.2f}:d=1.2,aformat=channel_layouts=stereo[a]"
sp.run(FF+[*vi,'-i',P.BEDFILE,'-filter_complex',g,'-map','[a]','-t',f'{END:.3f}','-c:a','aac','-b:a','192k',WK+'/a.m4a'],check=True)
sp.run(FF+['-i',WK+'/v.mp4','-i',WK+'/a.m4a','-c','copy','-movflags','+faststart',D+'/teaser.mp4'],check=True); print(round(END,2),'s',os.path.getsize(D+'/teaser.mp4')/1e6,'MB')
