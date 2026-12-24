# python3 assemble.py out.mp4  after film.py: joins the picture track, bars, subtitles, titles, voice and a quiet rain/room bed
import json,sys,os,subprocess as sp,shutil
H=os.path.dirname(os.path.abspath(__file__)); B=H+'/..'; WK=os.environ.get('WK','/tmp/panfilm'); out=sys.argv[1]; J=json.load(open(WK+'/tl.json')); END=J['end']
CUTS={}
for k,a,b in J['cuts']: CUTS.setdefault(k,[a,b])[1]=b
from cut import C
J['titles']={
 'S11':"<div class=t style='top:430px;font-size:110px'>ಪಂಜಿ = ಹಂದಿ</div>",
 'S66':"<div class=t style='top:430px;font-size:130px'>1897</div>",
 'S81':"<div style='position:absolute;top:138px;left:0;width:1920px;height:804px;background:rgba(0,0,0,.45)'></div><div class=t style='top:400px;font-size:96px'>Ooru Kathe</div><div class=t style='top:560px;font-size:30px'>Story scenes made with AI. Voice: AI audio.</div>"}
json.dump(J,open(WK+'/tl2.json','w'),ensure_ascii=False); T=WK+'/txt'; shutil.rmtree(T,ignore_errors=True); os.makedirs(T); sp.run(['node',H+'/text2.js',WK+'/tl2.json',T],check=True)
# one transparent text track from a concat list: cheap, however many lines there are
ev=[(a,b,f'{T}/l{i}.png') for i,(a,b,s,m) in enumerate(J['lines'])]; ev.sort(); sp.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','color=black@0:s=1920x1080,format=rgba','-frames:v','1',T+'/none.png'],check=True)
F=lambda t:round(t*24); l=[];pos=0
def add(f,n):
    if n>0: l.append(f"file '{f}'\nduration {n/24:.6f}\n")
for i,(a,b,f) in enumerate(ev):
    a=max(F(a),pos); b=min(F(b),F(ev[i+1][0]) if i+1<len(ev) else F(END)); add(T+'/none.png',a-pos)
    if b>a: add(f,b-a); pos=b
    else: pos=a
add(T+'/none.png',F(END)-pos+24); l.append(f"file '{T}/none.png'\n"); open(WK+'/t.txt','w').write(''.join(l))
inp=['-f','concat','-safe','0','-i',WK+'/l.txt','-f','concat','-safe','0','-i',WK+'/t.txt',]; n=2
v="[0:v]pad=1920:1080:0:138:black[a0];[1:v]fps=24,format=rgba[tx];[a0][tx]overlay=eof_action=pass[a1];"; last='a1'
for k in ('S11','S66','S81'):
    if k not in CUTS: print('no shot',k); continue
    a,b=CUTS[k]; inp+=['-loop','1','-framerate','24','-t',f'{b-a:.3f}','-i',f'{T}/{k}.png']; st=.6; v+=f"[{n}:v]format=rgba,fade=in:st={st}:d=0.8:alpha=1,"+('' if k=='S81' else f"fade=out:st={max(st+.9,b-a-.7):.2f}:d=0.6:alpha=1,")+f"setpts=PTS+{a}/TB[c{n}];[{last}][c{n}]overlay=eof_action=pass[a{n}];"; last=f'a{n}'; n+=1
v+=f"[{last}]fade=in:st=0:d=0.4,fade=out:st={END-1.2:.2f}:d=1.2,format=yuv420p[v];"
au=f"[0:a]aresample=48000,aformat=channel_layouts=mono,apad=pad_dur=0.5[p1];[1:a]aresample=48000,aformat=channel_layouts=mono[p2];[p1][p2]concat=n=2:v=0:a=1,apad=whole_dur={END}[vo];[vo][2:a]amix=2:normalize=0:duration=shortest,volume=1.8dB,alimiter=limit=0.84:level=0,aformat=channel_layouts=stereo[a]"
# picture and sound are made side by side, then joined (one big graph could hang at the end)
LEN=os.environ.get('LEN',str(END)); X=['ffmpeg','-v','error','-y']
pv=sp.Popen(X+[*inp,'-filter_complex',v.rstrip(';'),'-map','[v]','-t',LEN,'-r','24','-c:v','libx264','-preset',os.environ.get('PRE','veryfast'),'-b:v',os.environ.get('BR','1380k'),'-maxrate','4M','-bufsize','8M',WK+'/v.mp4'])
pa=sp.Popen(X+['-i',B+'/voice/part1_full.mp3','-i',B+'/voice/part2_full.mp3','-i',WK+'/bed.wav','-filter_complex',au,'-map','[a]','-t',LEN,'-c:a','aac','-b:a','192k',WK+'/a.m4a'])
assert pa.wait()==0 and pv.wait()==0
sp.run(X+['-i',WK+'/v.mp4','-i',WK+'/a.m4a','-c','copy','-movflags','+faststart',out],check=True); print(out,os.path.getsize(out)/1e6,'MB')
