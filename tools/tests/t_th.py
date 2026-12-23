import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for url,tag,w in [('http://127.0.0.1:8815/index.html','th',1280),('http://127.0.0.1:8815/index.html#en','then',390)]:
            pg=await b.new_page(viewport={'width':w,'height':900}); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.on('request', lambda r: None)
            async def route(r):
                u=r.request.url
                if 'three@0.146.0/' in u: await r.fulfill(path='/home/claude/box/node_modules/three/'+u.split('three@0.146.0/')[1])
                elif 'fonts.g' in u: await r.abort()
                else: await r.continue_()
            await pg.route('**/*',route)
            await pg.goto(url, wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(4000)
            await pg.screenshot(path=f'/home/claude/v_{tag}_hero.png')
            await pg.locator('.spec').scroll_into_view_if_needed(); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/home/claude/v_{tag}_spec.png')
            txt=await pg.evaluate("document.body.innerText")
            print(tag,errs,await pg.evaluate("document.documentElement.scrollWidth"),[k for k in ['شمواه','suede','سكّر','Colour','organisation','undefined'] if k in txt])
        await b.close()
asyncio.run(main())
