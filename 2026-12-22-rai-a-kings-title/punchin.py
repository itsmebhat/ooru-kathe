# Adds close-up cuts so the picture changes at least every 3 s. Usage: python3 punchin.py in.mp4 out.mp4
import subprocess,sys
P=[(1.5,3.3,100,498),(4.4,5.93,240,498),(50.8,52.35,140,420),(62.95,64.3,200,450),(66.5,67.35,200,450),(85.0,87,140,250)]
n=len(P); f=f"[0:v]split={n+1}[b]"+''.join(f'[s{i}]' for i in range(n))+';'
for i,(a,b,x,y) in enumerate(P): f+=f"[s{i}]crop=800:1422:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1[c{i}];"
p='b'
for i,(a,b,x,y) in enumerate(P):
    f+=f"[{p}][c{i}]overlay=enable='between(t,{a},{b})'[o{i}];"; p=f'o{i}'
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-filter_complex',f.rstrip(';'),'-map',f'[{p}]','-map','0:a','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',sys.argv[2]],check=True)
