// Checks the related cards on the burner pages. Usage, from the repo root: NODE_PATH=$(npm root -g) node tools/tests/t_relk.js <out dir>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const OUT=process.argv[2]||'/tmp';
const ty={'.html':'text/html','.js':'text/javascript','.webp':'image/webp','.jpg':'image/jpeg','.png':'image/png','.json':'application/json'};
const srv=http.createServer((q,r)=>{const f=path.join(process.cwd(),q.url.split(/[?#]/)[0]);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':ty[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,async()=>{
const b=await chromium.launch({args:['--disable-gpu']});const base='http://localhost:'+srv.address().port;
await Promise.all(['dar','thuluth'].flatMap(n=>[['',1280,'ar'],['#en',390,'en']].map(async([h,w,l])=>{const p=await b.newPage({viewport:{width:w,height:800}});
 await p.route(u=>!u.href.startsWith(base),r=>/fonts\./.test(r.request().url())?r.continue():r.abort());await p.route('**/{box,vip}/**',r=>r.abort());
 await p.goto(base+`/${n}/page/index.html${h}`,{waitUntil:'domcontentloaded'});const s=p.locator('section:has(.rel)');await s.scrollIntoViewIfNeeded();
 await p.waitForFunction(()=>[...document.querySelectorAll('.rel img')].every(i=>i.complete&&i.naturalWidth));
 await s.screenshot({path:`${OUT}/rel_${n}_${l}.png`});
 console.log(n,l,JSON.stringify(await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cards:[...document.querySelectorAll('.rc')].map(a=>[a.querySelector('b').textContent,a.href])}))))})));
await b.close();srv.close()});
