import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for w,h,tag in [(1280,900,'d'),(390,844,'m')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            async def route(r):
                await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
            await pg.route('**/three@0.146.0/**',route)
            await pg.goto('http://localhost:8812/index.html'); await pg.wait_for_timeout(1500)
            await pg.evaluate("document.getElementById('boxf').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(10000)
            await pg.screenshot(path=f'/home/claude/dp_{tag}_1.png')
            await pg.click('[data-c=s]'); await pg.evaluate("boxMsg({open:1})"); await pg.wait_for_timeout(6000)
            await pg.evaluate("document.getElementById('boxf').scrollIntoView({block:'center'})")
            await pg.screenshot(path=f'/home/claude/dp_{tag}_2.png')
            if tag=='d':
                await pg.goto('http://localhost:8812/index.html#en'); await pg.wait_for_timeout(1000)
                await pg.evaluate("document.getElementById('boxf').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(9000)
                await pg.evaluate("boxMsg({open:1})"); await pg.wait_for_timeout(6000)
                await pg.screenshot(path='/home/claude/dp_en.png')
            fr=pg.frame_locator('#boxf')
            print(tag,errs,await pg.evaluate("document.documentElement.scrollWidth"))
        await b.close()
asyncio.run(main())
