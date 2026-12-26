import sys,subprocess
from playwright.sync_api import sync_playwright
CUT0,CUT1,PAD=28.65,30.32,.2;SH=CUT1-CUT0-PAD;D=89.1-SH
old=lambda n: n if n<CUT0 else max(CUT0,n+SH) if n>CUT0+PAD else CUT0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    g=b.new_page(viewport={'width':1080,'height':1920}); g.goto('file:///home/claude/work/malpe/full/f.html'); g.wait_for_timeout(3500)
    if sys.argv[1]=='s':
        for i,t in enumerate(map(float,sys.argv[2:])): g.evaluate(f'draw({t})'); g.wait_for_timeout(60); g.screenshot(path=f'q{i:02}.jpg',type='jpeg',quality=80)
    else:
        a,z=int(sys.argv[2]),min(int(sys.argv[3]),int(D*30))
        f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p part_{a:05}.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(a,z): g.evaluate(f'draw({old(n/30)})'); f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close(); f.wait()
