# Adds close-up cuts so the picture changes at least every 3 s. Usage: python3 punchin.py in.mp4 out.mp4
import subprocess,sys
P=[(24.0,25.0,140,498),(27.9,28.95,140,498),(30.0,30.95,140,498),(38.9,40.15,140,425),(64.5,65.5,140,410),(67.0,68.3,140,498),(80.95,81.85,140,200),(85.1,86.2,140,498)]
n=len(P); f=f"[0:v]split={n+1}[b]"+''.join(f'[s{i}]' for i in range(n))+';'
for i,(a,b,x,y) in enumerate(P): f+=f"[s{i}]crop=800:1422:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1[c{i}];"
p='b'
for i,(a,b,x,y) in enumerate(P):
    f+=f"[{p}][c{i}]overlay=enable='between(t,{a},{b})'[o{i}];"; p=f'o{i}'
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-filter_complex',f.rstrip(';'),'-map',f'[{p}]','-map','0:a','-c:v','libx264','-crf','23','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',sys.argv[2]],check=True)
