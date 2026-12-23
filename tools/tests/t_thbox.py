import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={'width':1280,'height':900}); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        async def route(r):
            u=r.request.url
            if 'three@0.146.0/' in u: await r.fulfill(path='/home/claude/box/node_modules/three/'+u.split('three@0.146.0/')[1])
            elif 'fonts.g' in u: await r.abort()
            else: await r.continue_()
        await pg.route('**/*',route)
        await pg.goto('http://127.0.0.1:8815/index.html', wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(3000)
        await pg.locator('#bxo').scroll_into_view_if_needed(); await pg.wait_for_timeout(5000)
        await pg.screenshot(path='/home/claude/thb_closed.png')
        await pg.evaluate("""()=>{}"""); await pg.click('#bxo'); await pg.wait_for_timeout(4000)
        await pg.screenshot(path='/home/claude/thb_open.png'); print(errs)
        await b.close()
asyncio.run(main())
