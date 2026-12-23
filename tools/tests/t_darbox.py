import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for w,h,tag in [(1280,800,'d'),(390,800,'m')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            async def route(r):
                u=r.request.url; f=u.split('three@0.146.0/')[1]
                await r.fulfill(path='/home/claude/box/node_modules/three/'+f)
            await pg.route('**/three@0.146.0/**',route)
            await pg.goto('http://localhost:8811/index.html'); await pg.wait_for_timeout(9000)
            await pg.screenshot(path=f'/home/claude/dar_box_{tag}_closed.png')
            await pg.evaluate("document.getElementById('t').value=1000;document.getElementById('t').dispatchEvent(new Event('input'))")
            await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'/home/claude/dar_box_{tag}_open.png')
            if tag=='d':
                await pg.click('#lang'); await pg.wait_for_timeout(800); await pg.screenshot(path='/home/claude/dar_box_en.png')
            txt=await pg.evaluate("document.body.innerText")
            print(tag,errs,'BX-' in txt,'ROW' in txt, await pg.evaluate("document.documentElement.scrollWidth"))
        await b.close()
asyncio.run(main())
