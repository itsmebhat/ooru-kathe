import subprocess,json,os,shutil,glob
R='/home/claude/ooru-kathe/'; E=R+'video-tools/comic-engine/'; W='/tmp/m2/'
P={'2':([(0,41.0),(80.967,94.94),(114.667,120.5)],[(80.9,82.6),(114.6,120.5)]),
   '3':([(48.0,53.467),(42.1,47.9),(53.5,80.934),(94.967,114.634),(118.934,120.5)],[(47.9,50.2),(42.0,45.5),(53.2,55.2),(80.4,81.0),(94.9,96.6),(114.4,114.7),(118.9,120.5)])}
for n,(seg,redo) in P.items():
    reel=f'{R}2026-12-27-manjanna-part-{n}/'; A=reel+'animation'
    d=W+'re'+n; shutil.rmtree(d,ignore_errors=True)
    for a,b in redo: subprocess.run(['node',E+'render.js','video',d,str(a),str(b)],cwd=A,check=True)
    subprocess.run(['node',E+'render.js','cover','../cover.jpg'],cwd=A,check=True)
    subprocess.run(['node',E+'render.js','cues',W+f'c{n}.json','120.5'],cwd=A,check=True)
    cues=json.load(open(W+f'c{n}.json')); out=W+'seq'+n; shutil.rmtree(out,ignore_errors=True); os.makedirs(out); k=0; nc=[]; fl=''; T=0
    for i,(a,b) in enumerate(seg):
        fa,fb=round(a*30),round(b*30)
        for c in cues:
            if fa/30<=c[1]<fb/30-.05: nc.append([c[0],round(c[1]-fa/30+k/30,3),c[2]])
        for f in range(fa,fb):
            s=f'{d}/{f:05d}.jpg'; s=s if os.path.exists(s) else f'{W}fr/{f:05d}.jpg'; os.symlink(s,f'{out}/{k:05d}.jpg'); k+=1
        L=(fb-fa)/30; fl+=f'[0:a]atrim={fa/30:.4f}:{fb/30:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={L-.02:.4f}:d=0.02,apad=whole_dur={L:.4f}[a{i}];'
    fl+=''.join(f'[a{i}]' for i in range(len(seg)))+f'concat=n={len(seg)}:v=0:a=1[o]'
    os.makedirs(reel+'voice',exist_ok=True); v=reel+'voice/voice_cut.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-i',R+'2026-12-27-manjanna-part-2/voice/voice_final.mp3','-filter_complex',fl,'-map','[o]','-b:a','192k',v],check=True)
    json.dump(nc,open(W+f'n{n}.json','w')); subprocess.run(['python3',E+'mix.py',v,str(k/30),W+f'n{n}.json',W+f'm{n}.m4a'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',out+'/%05d.jpg','-i',W+f'm{n}.m4a','-c:v','libx264','-preset','medium','-crf','20','-maxrate','7000k','-bufsize','14000k','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',reel+'final.mp4'],check=True)
    print(n,k/30,os.path.getsize(reel+'final.mp4')//1000000,'MB',len(nc),'cues',flush=True)
