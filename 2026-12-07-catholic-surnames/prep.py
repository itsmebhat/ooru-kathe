import sys
sys.path.insert(0, '/home/claude/ooru-kathe/video-tools/reel-pipeline')
from images import vertical, card
from PIL import Image
R = '/home/claude/ooru-kathe/2026-12-07-catholic-surnames/photos/'; P = 'photos/'
a = lambda n: R + 'ai_%s.png' % n
r = lambda n: R + 'real_%02d.jpg' % n
for k in ['family','ship','baptism','ledger','wolf','rabbit','pear']: vertical(a(k), P + k + '.jpg')
Image.open(a('ledger')).convert('RGB').crop((300, 650, 941, 1500)).save('tmp.jpg', quality=95); vertical('tmp.jpg', P + 'ledger_c.jpg')
card(a('sheet'), P + 'table.jpg', box=(288, 770, 572, 1024), maxw=1000, maxh=700)
card(a('sheet'), P + 'table_c.jpg', box=(330, 800, 572, 1000), maxw=1000, maxh=700)
card(r(10), P + 'r10.jpg', maxw=900, maxh=900)
card(r(12), P + 'r12.jpg', maxw=1040)
card(r(7), P + 'r07.jpg', maxw=1000, maxh=760)
card(r(14), P + 'r14.jpg', maxw=800, maxh=640)
card(r(5), P + 'r05.jpg', maxw=620, maxh=700)
card(r(9), P + 'r09.jpg', maxw=1040)
card(r(17), P + 'r17.jpg', maxw=1040)
card(r(15), P + 'r15.jpg', maxw=800, maxh=680)
card(r(16), P + 'r16.jpg', maxw=1040)
card(r(18), P + 'r18.jpg', maxw=1040)
card(r(2), P + 'r02.jpg', maxw=1040)
card(r(3), P + 'r03.jpg', maxw=800, maxh=760)
card(r(3), P + 'r03c.jpg', box=(35, 420, 520, 525), maxw=1040, maxh=300)
card(r(4), P + 'r04.jpg', maxw=620, maxh=760)
card(r(1), P + 'r01.jpg', maxw=860, maxh=760)
card(r(6), P + 'r06.jpg', box=(0, 100, 387, 375), maxw=800, maxh=700)
card(r(8), P + 'r08.jpg', maxw=700, maxh=600)
card(r(11), P + 'r11.jpg', maxw=1040)
card(r(13), P + 'r13.jpg', maxw=700, maxh=500)
card(r(19), P + 'r19.jpg', maxw=500, maxh=640)
