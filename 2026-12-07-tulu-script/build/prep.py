import sys,glob,os
sys.path.insert(0,"/home/claude/ooru-kathe/video-tools/reel-pipeline")
from images import vertical, card
R="raw/"; O="photos/"
os.makedirs(O,exist_ok=True)
for f in glob.glob(O+"wm*.jpg"): os.remove(f)
def g(k): return glob.glob(R+k+".*")[0]
# AI verticals (Gemini sparkle: crop 7% bottom)
for key,k in dict(porch="f9b52763",read="b7e8fb5a",phone_ai="398becec",press="6c8f93ad",lib="2f0e4520",stylus="aa7d5829",leaves="919fa15d").items():
    vertical(g(k),O+key+".jpg",crop_bottom=0.07)
card(g("db0f312d"),O+"collage.jpg",cy=830,maxw=800,maxh=760)
# real images as cards (cap size so tiny sources don't over-blur)
cards=dict(tibetan="bf0d43dc",tig_chart="bcd45344",kb_poster="66a50b01",np_news="c465d31d",nag="2dd9247f",encoding="d938e36a",
 tuluvas="f0b40c84",mlr_poster="685a78c0",page="ecf8ccb7",wiki="e88392ce",hand="e401a62c",dict_="668e48ec",script_letters="f2428780",
 desc="7b47184f",lipi_page="dc226f66",lipi_day="713f1b5f",bundle="1292766b",om="ba67f32f",pal2="2e99d36c",official="99a175cf",nameboard="70c179b3")
for key,k in cards.items():
    card(g(k),O+key+".jpg",maxw=900,maxh=720,cy=810)
R2="/home/claude/ooru-kathe/2026-12-07-tulu-script/photos/"
card(R2+"real_krishna_matha.jpg",O+"krishna_matha.jpg",maxw=1040,maxh=700)
card(R2+"real_tigalari_manuscript.jpg",O+"tig_ms.jpg",maxw=1040,maxh=700)
print(len(os.listdir(O)))
