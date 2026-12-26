from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    g=b.new_page(viewport={'width':1080,'height':1920}); g.goto('file:///home/claude/work/malpe/s.html'); g.wait_for_timeout(1500)
    for i in range(1,5): g.locator(f'#f{i}').screenshot(path=f'f{i}.png')
