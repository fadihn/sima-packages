import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={'width':900,'height':800})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
        await pg.route('**/three@0.146.0/**',route)
        await pg.goto('http://localhost:8816/index.html?embed=1'); await pg.wait_for_timeout(9000)
        await pg.screenshot(path='/home/claude/vip_closed.png')
        await pg.evaluate("""()=>{const S=window.__sima;S.ctl.target.set(0,95,0);S.cam.position.set(-200,230,300);S.ctl.update()}""")
        await pg.wait_for_timeout(1000); await pg.screenshot(path='/home/claude/vip_top.png')
        await pg.evaluate("""()=>{const S=window.__sima;S.setTime(1);S.ctl.target.set(0,60,0);S.cam.position.set(-120,330,-330+700);S.ctl.update()}""")
        await pg.wait_for_timeout(1000); await pg.screenshot(path='/home/claude/vip_open.png')
        print(errs); await b.close()
asyncio.run(main())
