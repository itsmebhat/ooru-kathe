import cv2,numpy as np,torch,subprocess,math
from PIL import Image,ImageDraw,ImageFont,features
from transformers import AutoImageProcessor,AutoModelForDepthEstimation
print('raqm',features.check('raqm'))
W,H=1080,1920; N=135
src=cv2.resize(cv2.imread('A_fixed.png'),(W,H),interpolation=cv2.INTER_AREA)
I='depth-anything/Depth-Anything-V2-Small-hf';p=AutoImageProcessor.from_pretrained(I);m=AutoModelForDepthEstimation.from_pretrained(I)
with torch.inference_mode(): d=m(**p(images=Image.fromarray(src[...,::-1]),return_tensors='pt')).predicted_depth[0].numpy()
d=(d-d.min())/(d.max()-d.min()); d=cv2.resize(d.astype(np.float32),(W,H)); cv2.imwrite('depth.jpg',(d*255).astype(np.uint8))
g=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY)
ds=cv2.GaussianBlur(cv2.dilate(d,np.ones((61,61))),(0,0),48)
hd=float(np.median(d[600:720,540:640])); bg=float(np.median(d[250:400,300:700])); print('head',hd,'house',bg)
t0=bg+(hd-bg)*.35; mask=np.clip((d-t0)/((hd-bg)*.25),0,1).astype(np.float32); mask=cv2.GaussianBlur(mask,(0,0),1.5)
K='/root/.fonts/NotoSansKannada-Black.ttf'; A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def layer(txt,f,size,cx,cy,col):
    ft=ImageFont.truetype(f,size); im=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(im); sh=Image.new('L',(W,H),0)
    ImageDraw.Draw(sh).text((cx,cy+10),txt,font=ft,fill=200,anchor='mm'); sh=cv2.GaussianBlur(np.array(sh),(0,0),14).astype(np.float32)/255
    dr.text((cx,cy),txt,font=ft,fill=col+(255,),anchor='mm'); a=np.array(im); return a[...,2::-1].astype(np.float32),a[...,3].astype(np.float32)/255,sh
T1=layer('ಬಾಯಮ್ಮ',K,212,540,468,(255,208,64)); T2=layer('= MOUTH AMMA?!',A,138,540,1330,(255,250,235))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); cx,cy=560.,760.
rng=np.random.default_rng(3); P=rng.random((70,5)); vig=np.clip(1.12-.55*(((xx-540)/900)**2+((yy-900)/1300)**2),.45,1)[...,None]
def ease(x): x=min(max(x,0),1); return 1-(1-x)**4
def comp(fr,L,al,sc,occ=None):
    rgb,a,sh=L; M=cv2.getRotationMatrix2D((540,cyT),0,sc); 
    a=cv2.warpAffine(a,M,(W,H)); s=cv2.warpAffine(sh,M,(W,H)); c=cv2.warpAffine(rgb,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    c=np.broadcast_to(rgb.reshape(-1,3).max(0),rgb.shape)
    if occ is not None: a=a*(1-occ); s=s*(1-occ)
    fr=fr*(1-(s*al*.75)[...,None]); return fr*(1-(a*al)[...,None])+c*(a*al)[...,None]
ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p sample.mp4'.split(),stdin=subprocess.PIPE)
for i in range(N):
    t=i/(N-1); z=1+ (.03+.13*ds)*(t**.9); sx=(ds-hd)*26*math.sin(t*math.pi*1.1-.5)
    X=((xx-cx)/z+cx+sx).astype(np.float32); Y=((yy-cy)/z+cy).astype(np.float32)
    fr=cv2.remap(src,X,Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32); oc=cv2.remap(mask,X,Y,cv2.INTER_LINEAR)
    cyT=468; fr=comp(fr,T1,1.,1.0+.05*t,oc)
    du=np.zeros((H,W),np.float32)
    for a,b,c,e,s in P: cv2.circle(du,(int((a*W+30*math.sin(t*4+e*6))%W),int((b*H-t*120*(.4+c))%H)),int(1+c*3),.25+.5*e,-1,cv2.LINE_AA)
    fr=fr+cv2.GaussianBlur(du,(0,0),1.6)[...,None]*np.array([120,190,240],np.float32)
    k=(i-36)/9
    if k>0: cyT=1330; fr=comp(fr,T2,min(k*2,1),.9+.1*ease(k)+.02*t)
    fr*=vig; ff.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
