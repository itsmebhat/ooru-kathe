import math,subprocess,concurrent.futures as cf,os,sys
from PIL import Image
def mk(src,z,la1,la0,lo0,lo1,out):
    X=lambda lo:(lo+180)/360*2**z; Y=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*2**z
    x0,x1,y0,y1=int(X(lo0)),int(X(lo1)),int(Y(la1)),int(Y(la0))
    J=[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]; print(out,len(J))
    def g(j):
        x,y=j;f=f't_{out}_{x}_{y}';u=src.format(z=z,x=x,y=y)
        for _ in range(3):
            subprocess.run(['curl','-s','-m','30','-A','OoruKathe/1.0 (instagram.com/oorukathe; news explainer map)','-o',f,u])
            try: return j,Image.open(f).convert('RGB')
            except Exception: pass
        return j,None
    im=Image.new('RGB',((x1-x0+1)*256,(y1-y0+1)*256))
    with cf.ThreadPoolExecutor(2) as ex:
        for (x,y),t in ex.map(g,J):
            if t: im.paste(t,((x-x0)*256,(y-y0)*256))
    im.save(out+'.jpg',quality=92); print(im.size,'origin',x0,y0,z)
    for f in os.listdir('.'):
        if f.startswith('t_'+out): os.remove(f)
mk('https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',15,13.41,13.31,74.655,74.725,'sat')
mk('https://tile.openstreetmap.org/{z}/{x}/{y}.png',15,13.38,13.325,74.665,74.71,'osm')
