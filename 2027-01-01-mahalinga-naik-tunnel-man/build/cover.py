import importlib.util,sys,cv2,numpy as np
sys.argv=['x']; sp=importlib.util.spec_from_file_location('b','build.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
f=b.view(b.load('gp01'),.55,.5,1.0); f=(f*b.VG).astype(np.uint8)
b.put(f,b.spr('THEY CALLED HIM',140,b.CR),540,345); b.put(f,b.spr('MAD',260,b.RED),540,535)
c=b.view(b.load('r06'),.42,.5,1.0,760,470); c=cv2.copyMakeBorder(c,12,12,12,12,cv2.BORDER_CONSTANT,value=(240,248,252))
M=cv2.getRotationMatrix2D((c.shape[1]/2,c.shape[0]/2),2,1); M[0,2]+=540-c.shape[1]/2; M[1,2]+=1290-c.shape[0]/2
o=cv2.warpAffine(c,M,(1080,1920)); m=cv2.warpAffine(np.full(c.shape[:2],255,np.uint8),M,(1080,1920)); f=np.where(m[...,None]>127,o,f)
b.put(f,b.spr('THEN... PADMA SHRI',140,b.YEL),540,1545); b.put(f,b.chip('AI image + Photo: Rashtrapati Bhavan'),540,1680,1,.9)
cv2.imwrite('Tunnel_Man_cover.jpg',f,[cv2.IMWRITE_JPEG_QUALITY,94])
