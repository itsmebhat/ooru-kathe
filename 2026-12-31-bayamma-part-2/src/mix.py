import json,subprocess as sp
X='/home/claude/ooru-kathe/video-tools/reel-pipeline/sfx/';Q=json.load(open('cues.json'));ins=['-i','v.wav'];fc=['[0:a]aresample=48000,loudnorm=I=-14.5:TP=-1.5:LRA=9,aresample=48000,aformat=channel_layouts=stereo[v]']
for i,(n,t,v) in enumerate(Q):
    ins+=['-i',X+n+'.wav'];d=int(max(0,t)*1000);fc.append(f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v*.42:.3f},adelay={d}|{d}[e{i}]')
fc.append('[v]'+''.join(f'[e{i}]' for i in range(len(Q)))+f'amix=inputs={len(Q)+1}:normalize=0:duration=first,alimiter=limit=0.89:level=0[a]')
sp.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[a]','-c:a','aac','-b:a','192k','mix.m4a'],check=True)
