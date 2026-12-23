// Opens both Al Dar boxes and photographs the gift card. Usage, from the repo root: NODE_PATH=$(npm root -g) node tools/tests/t_card.js <out dir> <folder of three@0.146.0>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const [,,OUT='/tmp',THREE_DIR]=process.argv;
const ty={'.html':'text/html','.js':'text/javascript','.webp':'image/webp','.jpg':'image/jpeg','.json':'application/json'};
const srv=http.createServer((q,r)=>{const f=path.join(process.cwd(),q.url.split(/[?#]/)[0]);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':ty[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,async()=>{
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
await Promise.all([['box',760,570],['vip',760,570],['vip',354,354],['vip',761,571,0],['vip',762,572,885]].map(async([n,w,h,at=1000])=>{const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>console.log(n,'ERR',e.message));p.on('response',r=>r.status()>=400&&console.log(n,r.status(),r.url()));
 await p.route('**/three@0.146.0/**',r=>r.fulfill({path:THREE_DIR+r.request().url().split('three@0.146.0')[1]}));
 await p.addInitScript(()=>{const q=window.requestAnimationFrame;window.__n=0;window.requestAnimationFrame=f=>q(t=>setTimeout(()=>f(t),window.__slow||0))});
 await p.goto(`http://localhost:${srv.address().port}/dar/page/${n}/index.html?embed=1&lang=ar`,{waitUntil:'domcontentloaded'});
 await p.waitForFunction(()=>!document.getElementById('load'),null,{timeout:60000});
 await p.evaluate(v=>{const t=document.getElementById('t');t.value=v;t.oninput()},at);await p.waitForTimeout(3500);
 await p.screenshot({path:`${OUT}/card_${n}_${w}.png`,timeout:60000});console.log(n,w,'ok');await p.close()}));
await b.close();srv.close()});
