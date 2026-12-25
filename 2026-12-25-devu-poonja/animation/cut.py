# short cut: armpit cold open, then trimmed story. usage: python3 cut.py <frames> <mix.m4a> <out.mp4>
import sys,os,shutil,subprocess as sp,tempfile
from PIL import Image,ImageDraw,ImageFont
fr,mix,out=sys.argv[1:4]
SEG=[(72.65,74.9),(75.38,77.68),(0,6.65),(19.35,24.9),(24.9,31.38),(34.1,38.65),(45.6,49.9),(49.9,52.3),(54.35,61.6),(61.6,65.53),(66.8,70.4),(71.75,74.9),(77.68,90.45),(93.3,98.05)]
HOOK=sum(round(b*30)-round(a*30) for a,b in SEG[:2])
F=ImageFont.truetype(os.path.join(os.path.dirname(__file__),'fonts/bangers-latin-400-normal.woff2'),76)
ban=Image.new('RGBA',(1080,1920)); g=ImageDraw.Draw(ban)
g.rectangle([0,285,1080,655],fill=(27,21,32,255))
F=F.font_variant(size=108)
for i,t in enumerate(['HOW DID A 16 YEAR OLD','END UP HERE?']):
    g.text((540,400+i*140),t,font=F,anchor='mm',fill=(255,248,232,255) if i==0 else (255,224,70,255))
d=tempfile.mkdtemp(); n=0
for a,b in SEG:
    for i in range(round(a*30),round(b*30)):
        src=f'{fr}/{i:05d}.jpg'; dst=f'{d}/{n:05d}.jpg'
        if n<HOOK: Image.alpha_composite(Image.open(src).convert('RGBA'),ban).convert('RGB').save(dst,quality=95)
        else: os.symlink(src,dst)
        n+=1
fc=''
for k,(a,b) in enumerate(SEG):
    a,b=round(a*30)/30,round(b*30)/30
    fc+=f'[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.02}:d=0.02[a{k}];'
fc+=''.join(f'[a{k}]' for k in range(len(SEG)))+f'concat=n={len(SEG)}:v=0:a=1[a]'
sp.run(['ffmpeg','-v','error','-y','-framerate','30','-i',d+'/%05d.jpg','-i',mix,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
shutil.rmtree(d); print(n/30,HOOK/30)
