import sys,subprocess
from playwright.sync_api import sync_playwright
mode=sys.argv[1]; D=17.6
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    g=b.new_page(viewport={'width':1080,'height':1920}); g.goto('file:///home/claude/work/malpe/m.html'); g.wait_for_timeout(2000)
    if mode=='s':
        for i,t in enumerate([1.8,5.2,9.4,12.4,14.2,16.4]): g.evaluate(f'draw({t})'); g.screenshot(path=f'm{i}.jpg',type='jpeg',quality=85)
    else:
        f=subprocess.Popen('ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p mv.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(int(D*30)): g.evaluate(f'draw({n/30})'); f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close(); f.wait()
