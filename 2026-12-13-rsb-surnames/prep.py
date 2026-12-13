import sys; sys.path.insert(0,"/home/claude/ooru-kathe/video-tools/reel-pipeline")
from images import vertical, card, sheet
from PIL import Image, ImageFilter, ImageDraw, ImageFont
import render_v3 as r, glob, os
U="/mnt/user-data/uploads/"; P="photos/"
def up(src, crop=None, maxw=1000, maxh=740):
    im=Image.open(src).convert("RGB")
    if crop: im=im.crop((int(im.width*crop[0]),int(im.height*crop[1]),int(im.width*crop[2]),int(im.height*crop[3])))
    s=min(maxw/im.width,maxh/im.height)
    im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
    return im
real={"orange":("42952e2e-image.jpg",None),"gate":("2daf750d-image.jpg",None),"bridge":("4e7e66fc-image.jpg",None),
"collage":("3d9aae88-image.jpg",None),"sachin":("388c1414-image.jpg",None),"priest":("9db7ac27-image.jpg",None),
"prabha":("4b072488-image.jpg",(0,0,1,0.93)),"swami":("e8ee6d2e-image.jpg",None),"delhi1":("d3b6723b-image.jpg",None),
"pink":("3e5b5acd-image.jpg",None),"pernem":("0ab13a50-image.jpg",(0,0,1,0.9)),"delhi2":("3e25441a-image.jpg",None)}
for k,(f,c) in real.items(): card(up(U+f,c),P+k+".jpg",cy=790,maxh=740)
card(up("photos/rajapur_temple_raw.jpg",None,1040,740),P+"rajapur.jpg",cy=790,maxh=740)
ai={"a_boats":"351992d7-image.png","a_lane":"7620622d-image.png","a_elders":"0a99a325-image.png","a_gram":"7d510243-image.png",
"a_ledger":"41480442-image.jpg".replace("jpg","png"),"a_scroll":"e0205938-image.png","a_herbs":"79d556e1-image.png"}
for k,f in ai.items(): vertical(U+f,P+k+".jpg",crop_bottom=0.07)
# maps
W,H=1080,1920
coast=[(17.3,72.95),(17.0,73.2),(16.6,73.38),(16.0,73.55),(15.5,73.75),(15.0,73.95),(14.5,74.25),(14.0,74.5),(13.35,74.7),(12.9,74.83),(12.4,74.9)]
def xy(lat,lon): return (int(300+(lon-73.3)*330), int(520+(17.0-lat)*190))
def font(s): return ImageFont.truetype(r.BOLD,s)
def mk(stage,out):
    im=Image.new("RGB",(W,H),(14,40,58)); d=ImageDraw.Draw(im)
    pts=[xy(*c) for c in coast]; land=pts+[(W,pts[-1][1]),(W,pts[0][1])]
    d.polygon(land,fill=(52,62,46)); d.line(pts,fill=(210,190,140),width=6)
    d.text((70,1480),"ARABIAN SEA",font=font(40),fill=(90,130,160))
    d.text((690,640),"MAHARASHTRA",font=font(34),fill=(120,130,110)); d.text((760,1060),"KARNATAKA",font=font(34),fill=(120,130,110))
    G,R_,U_,B_=xy(15.5,73.8),xy(16.6,73.45),xy(13.35,74.7),xy(12.9,74.85)
    def dot(p,c,lab,dx=34,dy=-22,sz=50):
        d.ellipse([p[0]-20,p[1]-20,p[0]+20,p[1]+20],fill=c,outline=(255,255,255),width=5); d.text((p[0]+dx,p[1]+dy),lab,font=font(sz),fill=c)
    def arrow(a,b,c):
        d.line([a,b],fill=c,width=10); import math
        ang=math.atan2(b[1]-a[1],b[0]-a[0]); 
        for s in (-0.5,0.5): d.line([b,(b[0]-45*math.cos(ang+s),b[1]-45*math.sin(ang+s))],fill=c,width=10)
    Y=(255,214,64); C=(255,128,104); O=(255,170,60)
    dot(G,O,"GOA")
    if stage>=2:
        arrow((G[0]-60,G[1]-30),(R_[0]-60,R_[1]+40),Y); dot(R_,Y,"RAJAPUR")
    if stage>=3:
        arrow((R_[0]+55,R_[1]+30),(U_[0]-40,U_[1]-50),C); dot(U_,C,"UDUPI",dx=-250,dy=-22); dot(B_,C,"BANTWAL",dx=-330,dy=-18)
    im.save(out,quality=93)
mk(1,P+"map1.jpg"); mk(2,P+"map2.jpg"); mk(3,P+"map3.jpg")
sheet(sorted(glob.glob(P+"*.jpg")),"sheet.jpg",cell=210,cols=8)
