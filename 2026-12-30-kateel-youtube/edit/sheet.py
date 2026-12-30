import glob
from PIL import Image,ImageDraw,ImageFont
F=sorted(glob.glob('pic/[0-9][0-9].png'));C=2 if len(F)<=10 else 4;W=800 if C==2 else 480;H=W*9//16
s=Image.new('RGB',(C*W,-(-len(F)//C)*H));f=ImageFont.load_default(36)
for i,p in enumerate(F):
    m=Image.open(p).convert('RGB').resize((W,H));ImageDraw.Draw(m).text((10,6),p[4:6],fill='white',font=f,stroke_width=3,stroke_fill='black');s.paste(m,(i%C*W,i//C*H))
s.save('Kateel_pictures_sheet.jpg',quality=88)
