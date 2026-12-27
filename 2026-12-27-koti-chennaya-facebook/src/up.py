import torch,torch.nn as nn,cv2,numpy as np,sys,os,time
class S(nn.Module):
    def __init__(s,f=64,n=32,u=4):
        super().__init__();s.u=u;b=[nn.Conv2d(3,f,3,1,1),nn.PReLU(f)]
        for _ in range(n):b+=[nn.Conv2d(f,f,3,1,1),nn.PReLU(f)]
        b+=[nn.Conv2d(f,3*u*u,3,1,1)];s.body=nn.ModuleList(b);s.ps=nn.PixelShuffle(u)
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return s.ps(o)+nn.functional.interpolate(x,scale_factor=s.u,mode='nearest')
m=S();d=torch.load('esr.pth',map_location='cpu');m.load_state_dict(d.get('params',d));m.eval();torch.set_num_threads(2)
P='/home/claude/ooru-kathe/2026-12-23-koti-chennaya-youtube/';os.makedirs('up',exist_ok=True)
for k in sys.argv[1:]:
    if os.path.exists(f"up/{k}.jpg"):continue
    v=k[0]=='v';n=k[1:] if v else k;f=P+('pictures_vertical/' if v else 'pictures/')+n+'.jpg';t=time.time()
    im=cv2.imread(f);x=torch.from_numpy(im[...,::-1].copy()).permute(2,0,1)[None].float()/255
    with torch.inference_mode():y=m(x)[0].clamp(0,1).permute(1,2,0).numpy()[...,::-1]
    y=(y*255).astype(np.uint8);b=cv2.resize(im,(y.shape[1],y.shape[0]),interpolation=cv2.INTER_CUBIC);y=cv2.addWeighted(y,.8,b,.2,0)
    if v:y=cv2.resize(y,(1200,2133),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'up/{k}.jpg',y,[1,94]);print(k,y.shape,round(time.time()-t,1),flush=True)
