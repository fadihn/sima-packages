import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for url,tag,w in [('http://localhost:8812/index.html','ar',1280),('http://localhost:8812/index.html#en','en',390)]:
            pg=await b.new_page(viewport={'width':w,'height':900}); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
            await pg.route('**/three@0.146.0/**',route)
            await pg.goto(url); await pg.wait_for_timeout(2000)
            await pg.click('[data-c=s]')
            await pg.locator('#bxo').scroll_into_view_if_needed(); await pg.click('[data-bt=vip]'); await pg.wait_for_timeout(9000)
            print(tag,'code',await pg.text_content('#pcode'),'vip hidden',await pg.get_attribute('#vipb','hidden'))
            await pg.click('#bxo'); await pg.wait_for_timeout(6500)
            await pg.locator('#boxf').scroll_into_view_if_needed(); await pg.screenshot(path=f'/home/claude/vp_{tag}_box.png')
            await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(300); await pg.screenshot(path=f'/home/claude/vp_{tag}_hero.png')
            await pg.locator('.spec').scroll_into_view_if_needed(); await pg.screenshot(path=f'/home/claude/vp_{tag}_spec.png')
            wa=await pg.get_attribute('[data-wa]','href')
            await pg.click('[data-bt=std]'); await pg.wait_for_timeout(500)
            print(tag,errs,await pg.evaluate("document.documentElement.scrollWidth"),wa[-60:],'back:',await pg.text_content('#pcode'))
        await b.close()
asyncio.run(main())
