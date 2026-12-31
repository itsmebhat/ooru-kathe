# Shots: picture, start (voice seconds), crop (centre x, centre y, zoom on the 16:9 picture), move (dx, dy, zoom), effects
# f flames flicker, m mist, d dust in light, w leaves sway, r river flows, p poured water flows
# Order keeps the bee hidden until the voice says "ದುಂಬಿ!" (6.73). The bee swarm (36) is kept for the ending, not shown here.
SHOTS=[
('02',0.00,(.50,.47,1.00),(10,0,.07),'fd'),
('31',2.70,(.50,.50,1.00),(-26,0,.05),'mwd'),
('31',4.90,(.22,.46,2.25),(18,0,.04),'wd'),
('01',6.68,(.50,.45,1.00),(26,0,.06),'d'),
('01',8.28,(.55,.62,1.90),(-20,0,.05),'d'),   # legs on the flower: "ಕೂತ್ಕೊಳ್ತದಲ್ಲ"
('28',10.40,(.50,.50,1.00),(0,0,.05),'m'),
('01',11.75,(.62,.40,1.75),(-22,0,.04),'d'),
('25',14.70,(.50,.385,1.00),(20,0,.04),'f'),
('25',16.64,(.24,.54,2.00),(-16,0,.04),'f'),
('05',18.28,(.50,.50,1.00),(-24,0,.06),'rm'),
('04',21.27,(.50,.50,1.00),(26,0,.05),'d'),
('37',23.64,(.50,.50,1.00),(-18,0,.05),'pf'),
('37',26.42,(.50,.345,1.70),(14,0,.04),'pf'),
('05',27.70,(.50,.27,1.45),(22,0,.04),'rm'),
('05',29.52,(.55,.56,1.55),(-22,0,.05),'r'),
]
MAX=3.0            # Praveen's golden rule: the screen changes at least every 3 seconds
END=31.375          # just before "ಅಲ್ಲಿ" (31.42)
LINES=[.02,2.76,3.99,6.73,7.67,10.44,11.79,14.75,18.35,19.45,21.59,23.71,26.51,27.75] # voice time of the first word of each subtitle
assert max(b[1]-a[1] for a,b in zip(SHOTS,SHOTS[1:]+[(0,END)]))<=MAX+.02, 'a shot is longer than 3 s'
