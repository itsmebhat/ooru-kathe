import math,subprocess,concurrent.futures as cf,cv2,numpy as np,os
LA,LO=12.692,75.108
def xy(la,lo,z): n=2**z; return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
for z in range(5,12):
    X,Y=xy(LA,LO,z); W,H=(1300,2200) if z<11 else (1400,2300)
    x0,x1=int((X*256-W/2)//256),int((X*256+W/2)//256); y0,y1=int((Y*256-H/2)//256),int((Y*256+H/2)//256)
    im=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256,3),np.uint8)
    def g(j):
        x,y=j; f=f'tiles/{z}_{x}_{y}.jpg'
        for _ in range(3):
            if not os.path.exists(f) or cv2.imread(f) is None:
                subprocess.run(['curl','-s','-m','30','-A','OoruKathe/1.0 (explainer map)','-o',f,f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'])
            t=cv2.imread(f)
            if t is not None: return j,t
        return j,None
    miss=0
    with cf.ThreadPoolExecutor(4) as ex:
        for (x,y),t in ex.map(g,[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]):
            if t is None: miss+=1
            else: im[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=t
    cx,cy=X*256-x0*256,Y*256-y0*256
    M=np.float32([[1,0,W/2-cx],[0,1,H/2-cy]])
    cv2.imwrite(f'map{z}.png',cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR)); print(z,miss)
mx,my=xy(12.87,74.85,11); ax,ay=xy(LA,LO,11); print('mlr offset z11',(mx-ax)*256,(my-ay)*256)
