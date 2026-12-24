# puts the two late recordings into the main voice, at pauses -> ../voice/part1_full.mp3, part2_full.mp3
import subprocess as sp,os,re
V=os.path.dirname(os.path.abspath(__file__))+'/../voice/'
def lufs(f,af='anull'): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',sp.run(['ffmpeg','-hide_banner','-i',f,'-af',af+',ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
# keep part a..b, new c..d (missing_1 was read about 2 semitones deeper and brighter: raised a little, highs softened)
J=[(1,153.10,3.55,46.56,154.10,'rubberband=pitch=1.1225:formant=preserved:pitchq=quality,equalizer=f=100:t=q:w=1:g=-3,highshelf=f=5500:g=-4'),(2,143.02,3.95,54.0,149.74,'highshelf=f=6000:g=-2')]
for p,a,c,d,b,fx in J:
    m,n=f'{V}part{p}.mp3',f'{V}missing_{p}.mp3'; g=lufs(m)-lufs(n,fx); print(p,'gain',round(g,2)); F='aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono'
    sp.run(['ffmpeg','-v','error','-y','-i',m,'-i',n,'-filter_complex',f"[0:a]{F},asplit[x][y];[x]atrim=0:{a},afade=out:st={a-.03:.2f}:d=0.03[A];[1:a]{fx},volume={g}dB,{F},atrim={c}:{d},asetpts=PTS-STARTPTS,afade=in:d=0.03,afade=out:st={d-c-.03:.2f}:d=0.03,apad=pad_dur={.25 if p==1 else .3}[B];[y]atrim=start={b},asetpts=PTS-STARTPTS,afade=in:d=0.02[C];[A][B][C]concat=n=3:v=0:a=1[o]",'-map','[o]','-b:a','192k',f'{V}part{p}_full.mp3'],check=True)
