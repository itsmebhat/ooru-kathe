# python3 assemble.py out.mp4  after film.py: joins the picture track, bars, subtitles, titles, voice and a quiet rain/room bed
import json,sys,os,subprocess as sp,shutil
H=os.path.dirname(os.path.abspath(__file__)); B=H+'/..'; WK=os.environ.get('WK','/tmp/panfilm'); out=sys.argv[1]; J=json.load(open(WK+'/tl.json')); END=J['end']
CUTS={}
for k,a,b in J['cuts']: CUTS.setdefault(k,[a,b])[1]=b
from cut import C
J['titles']={
 'S11':"<div class=t style='top:430px;font-size:110px'>ಪಂಜಿ = ಹಂದಿ</div>",
 'S66':"<div class=t style='top:430px;font-size:130px'>1897</div>",
 'S81':"<div class=t style='top:400px;font-size:96px'>Ooru Kathe</div><div class=t style='bottom:160px;font-size:24px;opacity:.85'>Story scenes made with AI. Voice: AI audio.</div>"}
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
inp=['-f','concat','-safe','0','-i',WK+'/l.txt','-f','concat','-safe','0','-i',WK+'/t.txt','-i',B+'/voice/part1.mp3','-i',B+'/voice/part2.mp3']; n=4
v="[0:v]pad=1920:1080:0:138:black[a0];[1:v]fps=24,format=rgba[tx];[a0][tx]overlay=eof_action=pass[a1];"; last='a1'
for k in ('S11','S66','S81'):
    if k not in CUTS: print('no shot',k); continue
    a,b=CUTS[k]; inp+=['-loop','1','-framerate','24','-t',f'{b-a:.3f}','-i',f'{T}/{k}.png']; st=.6; v+=f"[{n}:v]format=rgba,fade=in:st={st}:d=0.8:alpha=1,"+('' if k=='S81' else f"fade=out:st={max(st+.9,b-a-.7):.2f}:d=0.6:alpha=1,")+f"setpts=PTS+{a}/TB[c{n}];[{last}][c{n}]overlay=eof_action=pass[a{n}];"; last=f'a{n}'; n+=1
v+=f"[{last}]fade=in:st=0:d=0.4,fade=out:st={END-1.2:.2f}:d=1.2,format=yuv420p[v];"
# voice, opened up at the two missing places
g=J['gaps']; p=[0]+[x['at'] for x in g]+[9999]; off=[0]; [off.append(off[-1]+x['d']) for x in g]
v+="[2:a]aresample=48000,aformat=channel_layouts=mono,apad=pad_dur=0.5[p1];[3:a]aresample=48000,aformat=channel_layouts=mono[p2];[p1][p2]concat=n=2:v=0:a=1,asplit=3[w0][w1][w2];"
for i in range(3): v+=f"[w{i}]atrim={p[i]}:{p[i+1]},asetpts=PTS-STARTPTS,afade=in:d=0.01,adelay={int((p[i]+off[i])*1000)}[q{i}];"
v+="[q0][q1][q2]amix=3:normalize=0:duration=longest,asplit=2[vo][key];"
# rain under the shots where rain falls, soft room tone everywhere (made here, no outside sounds)
m={k:x for k,_,x in C}; R=[(a,b) for k,a,b in J['cuts'] if k in('S01','S02','S03') or (m.get(k) and 'r' in str(m[k][3]))]; M=[]
for a,b in R:
    if M and a-M[-1][1]<.1: M[-1][1]=b
    else: M.append([a,b])
e='+'.join(f"clip(min((t-{a-.6:.2f})/1.2\\,({b+.6:.2f}-t)/1.2)\\,0\\,1)" for a,b in M) or '0'
v+=f"anoisesrc=c=pink:r=48000:a=.5:d={END}:s=3,highpass=500,lowpass=7500,volume='.035*({e})':eval=frame[rn];anoisesrc=c=brown:r=48000:a=.5:d={END}:s=9,lowpass=400,volume=.03[rm];[rn][rm]amix=2:normalize=0[bed];[vo]apad=whole_dur={END},atrim=0:{END}[vo2];[vo2][bed]amix=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,afade=out:st={END-1.5:.2f}:d=1.5[a]"; v=v.replace('asplit=2[vo][key]','anull[vo]')
# picture and sound are made side by side, then joined (one big graph could hang at the end)
k=v.index('[2:a]'); LEN=os.environ.get('LEN',str(END)); X=['ffmpeg','-v','error','-y']
pv=sp.Popen(X+[*inp,'-filter_complex',v[:k].rstrip(';'),'-map','[v]','-t',LEN,'-r','24','-c:v','libx264','-preset',os.environ.get('PRE','veryfast'),'-b:v',os.environ.get('BR','1500k'),'-maxrate','4M','-bufsize','8M',WK+'/v.mp4'])
pa=sp.Popen(X+['-i',B+'/voice/part1.mp3','-i',B+'/voice/part2.mp3','-filter_complex',v[k:].replace('[2:a]','[0:a]').replace('[3:a]','[1:a]'),'-map','[a]','-t',LEN,'-c:a','aac','-b:a','160k',WK+'/a.m4a'])
assert pa.wait()==0 and pv.wait()==0
sp.run(X+['-i',WK+'/v.mp4','-i',WK+'/a.m4a','-c','copy','-movflags','+faststart',out],check=True); print(out,os.path.getsize(out)/1e6,'MB')
