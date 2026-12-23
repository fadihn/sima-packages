import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for url,tag,w in [('http://localhost:8812/index.html','dar',1280),('http://localhost:8812/index.html#en','daren',390),('http://localhost:8813/incense/thuluth/','th',1280),('http://localhost:8813/en/incense/thuluth/','then',390)]:
            pg=await b.new_page(viewport={'width':w,'height':800}); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
            await pg.route('**/three@0.146.0/**',route)
            await pg.goto(url); await pg.wait_for_timeout(2500)
            el=pg.locator('.rel').first; await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(500)
            sec=pg.locator('section:has(.rel)'); await sec.screenshot(path=f'/home/claude/rel_{tag}.png')
            print(tag,errs,await pg.evaluate("document.documentElement.scrollWidth"),await pg.evaluate("document.getElementById('relA').href"))
        await b.close()
asyncio.run(main())
