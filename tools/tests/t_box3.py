import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={'width':900,'height':800})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
        await pg.route('**/three@0.146.0/**',route)
        await pg.goto('http://localhost:8811/index.html?embed=1'); await pg.wait_for_timeout(9000)
        await pg.screenshot(path='/home/claude/bx3_closed.png')
        await pg.evaluate("""()=>{const S=window.__sima;S.ctl.target.set(0,95,0);S.cam.position.set(-150,140,230);S.ctl.update()}""")
        await pg.wait_for_timeout(1000); await pg.screenshot(path='/home/claude/bx3_top.png')
        await pg.evaluate("""()=>{const S=window.__sima;S.setTime(1);S.ctl.target.set(0,90,0);S.cam.position.set(-260,300,380);S.ctl.update()}""")
        await pg.wait_for_timeout(1000); await pg.screenshot(path='/home/claude/bx3_open.png')
        print(errs); await b.close()
asyncio.run(main())
