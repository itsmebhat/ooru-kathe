import pathops
# Baloo Tamma 2 outlines -> glyphs.js (unit = 1 em, y down)
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import json
f=TTFont('fonts/baloo-tamma-2-latin-800-normal.woff2'); gs=f.getGlyphSet(); cm=f.getBestCmap(); u=f['head'].unitsPerEm; s=1000/u
from fontTools.pens.boundsPen import BoundsPen
out={}
for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789?!=.-@'":
    if ord(ch) not in cm: continue
    g=gs[cm[ord(ch)]]; p=SVGPathPen(gs,lambda v:str(round(v))); q=pathops.Path(); g.draw(q.getPen(glyphSet=gs)); q.simplify(fix_winding=True); q.draw(TransformPen(p,(s,0,0,-s,0,0)))  # merge overlapping strokes
    b=BoundsPen(gs); g.draw(b); out[ch]=dict(d=p.getCommands(),w=round(g.width*s),b=[round(v*s) for v in b.bounds])
open('glyphs.js','w').write('(typeof window!=="undefined"?window:globalThis).GLYPHS='+json.dumps(out)+';\n'); print(out['P']['b'],out['P']['w'],out['H']['b'])
adv={chr(c):round(gs[n].width*s) for c,n in cm.items() if 32<=c<127}
open('glyphs.js','a').write('(typeof window!=="undefined"?window:globalThis).ADV='+json.dumps(adv)+';\n')
