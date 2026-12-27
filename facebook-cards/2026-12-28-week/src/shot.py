from playwright.sync_api import sync_playwright
import os
H=os.path.dirname(os.path.abspath(__file__));N=['1-karkala-karla','2-guwel-uggel','3-six-names','4-prabhu','5-odipu-udupi','6-1872-book','7-your-names']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1350});g.goto('file://'+H+'/cards.html');g.wait_for_timeout(1200)
    for i,n in enumerate(N,1):g.locator(f'#c{i}').screenshot(path=f'{H}/../{n}.jpg',type='jpeg',quality=93)
