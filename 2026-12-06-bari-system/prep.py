import sys; sys.path.insert(0,'/home/claude/ooru-kathe/video-tools/reel-pipeline')
from images import vertical, card
from PIL import Image
U="/mnt/user-data/uploads/%s-image.%s"
real={"inscr1":"30a6769e","inscr2":"e9eac91d","elder":"4c061d29","drum":"565401b0","flute":"8d22b3b0","weavecol":"04ea5d59","woman1":"f10f0ecb","group":"934999f9","woman2":"f63fbd22","door":"3bf22f25","yellow":"47665907","interior1":"9cf6fb92","stairs":"f7351d47","jeep":"b50e4173","aerial":"6330909b","palm":"f58de988","aband":"442863c9","interior2":"2cbd9da5","night":"ada34429"}
for k,i in real.items():
    src=U%(i,"jpg"); im=Image.open(src); r=im.width/im.height
    # portrait-ish (r<0.75) -> fill vertically; others -> blurred card with sharp framed photo
    if r<0.62: vertical(src,f"photos/{k}.jpg")
    else: card(src,f"photos/{k}.jpg",cy=860,maxw=1040,maxh=1100,dark=0.45)
ai={"ai_stone":"4b25d1c0","ai_drum":"60f1d093","ai_weave":"b8e83be5","ai_couple":"b34f54bf","ai_elders":"0da90830","ai_mother":"ee8afa43"}
for k,i in ai.items(): vertical(U%(i,"png"),f"photos/{k}.jpg",crop_bottom=0.07)
card("real/malpe.jpg","photos/malpe.jpg",cy=860,maxw=1040,maxh=1100,dark=0.45)
card("real/docks.jpg","photos/docks.jpg",cy=860,maxw=1040,maxh=1100,dark=0.45)
card("real/aksharamale.png","photos/aksha.jpg",cy=860,maxw=1040,maxh=1100,dark=0.45)
