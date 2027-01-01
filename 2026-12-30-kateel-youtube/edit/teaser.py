# python3 teaser.py [stills] -> ../teaser.mp4, ../teaser_cover.jpg. Vertical teaser cut from the film's voice, pictures, movement and sounds
import os,sys,re,json,subprocess as sp,numpy as np,cv2
H=os.path.dirname(os.path.abspath(__file__)); WK='/tmp/kt'; os.makedirs(WK+'/txt',exist_ok=True); os.environ['WK']=WK; sys.path.insert(0,H)
from teaser_plan import SEG,S,CARD
w=json.load(open(H+'/../voice/words.json')); FPS=24; GAP=.2; X=['ffmpeg','-v','error','-y']
S=[list(s) for s in S]
for s in S:
    if s[1] is None: s[1]=min((x['s']-.06 for x in w if 314<x['s']<315.6),key=lambda t:abs(t-314.7))
off=[]; t=0
for a,b in SEG: off.append(t); t=round((t+b-a+GAP)*FPS)/FPS
TEND=t; END=TEND+CARD
tt=lambda v:next(o+v-a for (a,b),o in zip(SEG,off) if a-.01<=v<b)
SH=[[k,tt(v),(cx,cy,z),((-1)**i*16,0,.05*(1 if i%3 else -1)),fx] for i,(k,v,cx,cy,z,fx) in enumerate(S)]+[['36',TEND,(.60,.5,3.3),(10,0,.03),'mk']]
for a,b in zip(SH,SH[1:]+[[0,END]]): assert .5<b[1]-a[1]<=3.02,(a,b[1]-a[1])
src=open(H+'/film.py').read().split('if __name__')[0].replace('W,Hh,FPS=1920,804,24','W,Hh,FPS=1080,1920,24').replace('__file__',repr(H+'/film.py')); F={'__name__':'f'}; exec(src,F); F['SHOTS']=SH; F['END']=END
print(len(SH),'shots, end',round(END,2))
if 'stills' in sys.argv:
    g=[]
    for k,a,c,*_ in SH: im=cv2.resize(F['crop'](cv2.imread(f'{H}/../pictures/{k}.jpg'),c),(216,384),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{k} {a:.1f}',(6,20),0,.6,(255,255,255),2); g.append(im)
    g+=[g[0]*0]*(-len(g)%10); cv2.imwrite(WK+'/stills.jpg',np.vstack([np.hstack(g[i:i+10]) for i in range(0,len(g),10)])); sys.exit()
def work(i): return F['shot'](i)
from multiprocessing import Pool
for k in {s[0] for s in SH}: F['depth'](k,cv2.imread(f'{H}/../pictures/{k}.jpg'))
fs=Pool(2).map(work,range(len(SH)),1); open(WK+'/l.txt','w').write(''.join(f"file '{f}'\n" for f in fs))
# captions: the film's subtitle lines, moved to teaser time
P=lambda q:sum(float(x)*m for x,m in zip(q.replace(',','.').split(':'),(3600,60,1))); cap=[]
for blk in open(H+'/../subtitles_kn.srt').read().strip().split('\n\n'):
    l=blk.split('\n'); a,b=[P(x) for x in l[1].split(' --> ')]; m=(a+min(b,a+.5))/2
    for (s,e),o in zip(SEG,off):
        if s<=m<e: cap.append([max(o,o+a-s),o+min(b,e)-s,l[2]])
cap.sort(); bg=F['crop'](cv2.imread(H+'/../pictures/01.jpg'),(.55,.5,3.19)); cv2.imwrite(WK+'/cover.png',cv2.resize(bg,(1080,1920),interpolation=cv2.INTER_LANCZOS4))
json.dump(cap,open(WK+'/cap.json','w')); sp.run(['node',H+'/teaser_text.js',WK,H+'/../teaser_cover.jpg'],check=True); [print(f'{a:.2f} {b:.2f} {s}') for a,b,s in cap]
sp.run(X+['-f','lavfi','-i','color=black@0:s=1080x1920,format=rgba','-frames:v','1',WK+'/txt/none.png'],check=True); L=[]; pos=0
def put(f,n):
    if n>0: L.append(f"file '{WK}/txt/{f}.png'\nduration {n/24:.6f}\n")
for i,(a,b,s) in enumerate(cap+[[TEND+.1,END,'card']]): a=max(round(a*24),pos); b=round(b*24); put('none',a-pos); put('card' if s=='card' else f'c{i}',b-a); pos=max(a,b)
open(WK+'/t.txt','w').write(''.join(L)+f"file '{WK}/txt/none.png'\n")
# sound: the film's sound recipe with teaser times
J=tt(313.14); Z=tt(316.29); q=tt(235.59); z=open(H+'/sound.py').read().replace('from film import SHOTS,END','')
for a,b in [("T0(313.3,317.4,1.5)",f"T0({J},{Z},1)"),("T0(317.2,323.2,.8)",f"T0({Z-.2},{TEND+.6},.5)"),("T0(337.2,340,.6)","0"),("T0(155.6,158.2,.6)","0"),("T0(311.3,324,1.2)",f"T0({J-1},{TEND+.3},.8)"),("T0(235.3,241,1)",f"T0({q},{q+4},.8)")]: assert a in z,a; z=z.replace(a,b)
exec(z,{'SHOTS':SH,'END':END,'__name__':'s'})
n=len(SEG); g=f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.2dB,asplit={n}"+''.join(f'[w{i}]' for i in range(n))+';'
for i,((a,b),o) in enumerate(zip(SEG,off)): g+=f"[w{i}]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=in:d=0.02,afade=out:st={b-a-.04:.3f}:d=0.04,adelay={round(o*1000)}:all=1[q{i}];"
g+=''.join(f'[q{i}]' for i in range(n))+f"amix={n}:normalize=0:duration=longest,apad=whole_dur={END}[vo];[vo][1:a]amix=2:normalize=0:duration=longest,volume=0.8dB,alimiter=limit=0.84:level=0[a]"
sp.run(X+['-i',H+'/../voice/voice.mp3','-i',WK+'/bed.wav','-filter_complex',g,'-map','[a]','-t',str(END),'-c:a','aac','-b:a','192k',WK+'/a.m4a'],check=True)
sp.run(X+['-f','concat','-safe','0','-i',WK+'/l.txt','-f','concat','-safe','0','-i',WK+'/t.txt','-i',WK+'/a.m4a','-filter_complex',f"[1:v]fps=24,format=rgba[t];[0:v][t]overlay=eof_action=pass,fade=out:st={END-.35}:d=0.35,format=yuv420p[v]",'-map','[v]','-map','2:a','-t',str(END),'-r','24','-c:v','libx264','-preset','veryfast','-b:v','7M','-maxrate','11M','-bufsize','16M','-c:a','copy','-movflags','+faststart',H+'/../teaser.mp4'],check=True); print(os.path.getsize(H+'/../teaser.mp4')/1e6,'MB')
