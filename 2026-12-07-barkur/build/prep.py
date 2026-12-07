import sys,glob,os
sys.path.insert(0,"/home/claude/ooru-kathe/video-tools/reel-pipeline")
from images import vertical, card
from PIL import Image
O="photos/"; os.makedirs(O,exist_ok=True)
def g(k): return glob.glob("raw/"+k+"*")[0]
for key,k in dict(river="d62d172d",girls="1cf2fd62",king="c282731d",elephant="2ca7ab77",temples="4bc642ac",ajji="3cccbac6").items():
    vertical(g(k),O+key+".jpg",crop_bottom=0.07)
vertical(g("w02"),O+"fort_v2.jpg"); vertical(g("w04"),O+"fort_v4.jpg")
card(Image.open(g("a1d89029")).crop((0,0,572,950)),O+"collage.jpg",cy=820,maxw=820,maxh=1000)
cards=dict(kattale="189dfba9",puhar="5ae332de",basadi_old="1175ab54",mantapa="01e0f468",dig1="e1bc8d5d",dig_bw="330cc2f4",
 deepotsava="acb3bf7e",steps="49a3fc00",small_temple="b1c745d5",hall="84063ee4",doorway="a3860fd9",round="f9f191ae",
 fort1="w01",fort3="w03",town="w08")
for key,k in cards.items():
    im=Image.open(g(k)); s=3.2
    card(g(k),O+key+".jpg",maxw=min(1000,int(im.width*s)),maxh=min(900,int(im.height*s)),cy=820)
print(len(os.listdir(O)))
