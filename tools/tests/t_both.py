import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for url,tag,w in [('http://localhost:8812/index.html','dar',1280),('http://localhost:8812/index.html#en','daren',1280),('http://localhost:8812/index.html','darm',390)]:
            pg=await b.new_page(viewport={'width':w,'height':900}); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
            await pg.route('**/three@0.146.0/**',route)
            await pg.goto(url, wait_until='domcontentloaded'); await pg.wait_for_timeout(4000)
            await pg.screenshot(path=f'/home/claude/v_{tag}_hero.png')
            if tag.startswith('dar'):
                await pg.click('[data-c=s]'); await pg.wait_for_timeout(300)
                print('code',await pg.text_content('#pcode'))
                await pg.locator('#bxo').scroll_into_view_if_needed(); await pg.wait_for_timeout(9000)
                await pg.click('#bxo'); await pg.wait_for_timeout(5000)
                await pg.locator('#boxf').scroll_into_view_if_needed()
                await pg.screenshot(path=f'/home/claude/v_{tag}_box.png')
            await pg.locator('.spec').scroll_into_view_if_needed(); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/home/claude/v_{tag}_spec.png')
            txt=await pg.evaluate("document.body.innerText")
            print(tag,errs,await pg.evaluate("document.documentElement.scrollWidth"),[k for k in ['شمواه','suede','سكّر','Colour','organisation','الأكواد','undefined'] if k in txt])
        await b.close()
asyncio.run(main())
