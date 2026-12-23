import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={'width':900,'height':700}); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
        await pg.route('**/three@0.146.0/**',route)
        for port,tag in [(8816,'vip'),(8811,'std')]:
            await pg.goto(f'http://localhost:{port}/index.html?embed=1'); await pg.wait_for_timeout(9000)
            for k,(cp,tg) in enumerate([((-260,110,330),(0,10,80)),((-260,210,-280),(0,90,0))]):
                await pg.evaluate(f"()=>{{const S=window.__sima;S.setTime(1);S.ctl.target.set{tg};S.cam.position.set{cp};S.ctl.update()}}")
                await pg.wait_for_timeout(800); await pg.screenshot(path=f'/home/claude/gap_{tag}{k}.png')
        print(errs); await b.close()
asyncio.run(main())
