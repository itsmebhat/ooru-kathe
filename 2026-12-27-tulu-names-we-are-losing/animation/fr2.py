import sys,subprocess
from playwright.sync_api import sync_playwright
D=80.2
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print(e)); g.goto('file:///home/claude/work/names/full.html'); g.wait_for_timeout(1500); g.evaluate('init()'); g.wait_for_timeout(300)
    if sys.argv[1]=='s':
        for i,t in enumerate(map(float,sys.argv[2:])): g.evaluate(f'draw({t})'); g.wait_for_timeout(120); g.screenshot(path=f'q{i:02}.jpg',type='jpeg',quality=85)
    else:
        a,z=int(sys.argv[2]),min(int(sys.argv[3]),int(D*30))
        f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p part_{a:05}.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(a,z): g.evaluate(f'draw({n/30})'); f.stdin.write(g.screenshot(type='jpeg',quality=93))
        f.stdin.close(); f.wait()
