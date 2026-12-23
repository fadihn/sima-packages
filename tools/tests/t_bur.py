import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={'width':700,'height':640})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
        await pg.route('**/three@0.146.0/**',route)
        for fin in 'gs':
            await pg.goto(f'http://localhost:8811/index.html?embed=1&fin={fin}'); await pg.wait_for_timeout(9000)
            await pg.evaluate("""()=>{const S=window.__sima;S.setTime(1);const box=new THREE.Box3();
              S.ctl.target.set(0,170,0);S.cam.position.set(0,190,260);S.ctl.update();}""")
            await pg.wait_for_timeout(1200); await pg.screenshot(path=f'/home/claude/bur_{fin}.png')
        print(errs)
        await b.close()
asyncio.run(main())
