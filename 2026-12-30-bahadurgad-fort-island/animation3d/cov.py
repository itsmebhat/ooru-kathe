import sys;sys.argv=['x']
import seq2 as S
from seq2 import *
o=S.scene
def sc(t):
    s=o(6.55);s.update(tx=[],fence=1,cam=orb(.62,232,112),tg=(306,-6,506),fov=52,ex=1.35,day=.05,boats=[(402,572,2.6,2.2,COL[0]),(425,530,2.9,2.2,COL[1]),(372,604,2.4,2.2,COL[3])]);return s
S.scene=sc;cv2.imwrite('cov.jpg',S.frame(197),[1,95])
