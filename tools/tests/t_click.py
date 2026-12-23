import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={'width':1280,'height':900}); errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        async def route(r): await r.fulfill(path='/home/claude/box/node_modules/three/'+r.request.url.split('three@0.146.0/')[1])
        await pg.route('**/three@0.146.0/**',route)
        await pg.goto('http://localhost:8812/index.html'); await pg.wait_for_timeout(1500)
        for bt in ['std','vip']:
            await pg.locator('#bxo').scroll_into_view_if_needed(); await pg.click(f'[data-bt={bt}]'); await pg.wait_for_timeout(9000)
            bb=await pg.locator('#boxf').bounding_box()
            await pg.mouse.click(bb['x']+bb['width']/2, bb['y']+bb['height']/2); await pg.wait_for_timeout(6000)
            print(bt,'after click:',await pg.text_content('#bxo'))
            await pg.screenshot(path=f'/home/claude/clk_{bt}.png')
            await pg.mouse.click(bb['x']+bb['width']/2, bb['y']+bb['height']*0.8); await pg.wait_for_timeout(6000)
            print(bt,'after 2nd click:',await pg.text_content('#bxo'))
        print(errs); await b.close()
asyncio.run(main())
