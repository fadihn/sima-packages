"""Check the products home page. Run: python3 t_home.py <out dir> [width ...], from any folder."""
import functools,http.server,pathlib,sys,threading
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[2]/'home/page';out=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(root)))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    exe="/opt/pw-browsers/chromium"
    b=p.chromium.launch(executable_path=exe if pathlib.Path(exe).exists() else None)
    for w in map(int,sys.argv[2:] or(1280,720,390,360)):
        for v in('','en','heritage','heritage-en'):
            pg=b.new_page(viewport={'width':w,'height':850});errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto(f'http://127.0.0.1:{s.server_port}/#{v}');pg.wait_for_selector('.pc:visible');pg.wait_for_timeout(500)
            broken=pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).length")
            print(w,v or 'ar',pg.title(),'cards',pg.locator('.pc:visible').count(),'errors',errs,'broken',broken,'width',pg.evaluate('document.documentElement.scrollWidth'))
            assert not errs and not broken and pg.evaluate('document.documentElement.scrollWidth')<=w
            assert pg.evaluate("[...document.querySelectorAll('.im img')].every(i=>{const a=i.getBoundingClientRect(),b=i.closest('.im').getBoundingClientRect();return a.bottom<=b.bottom+1&&a.right<=b.right+1&&a.left>=b.left-1})"),'image leaves its frame'
            pg.screenshot(path=f'{out}/home_{w}_{v or "ar"}.png',full_page=True)
            if v=='' :
                pg.evaluate("location.hash='heritage'");pg.wait_for_selector('#col:visible');assert pg.locator('.pc:visible').count()==3
                pg.click('#lng');pg.wait_for_selector('html[lang=en]');assert pg.url.endswith('#heritage-en')
                pg.click('#back');pg.wait_for_selector('#home:visible')
            pg.close()
