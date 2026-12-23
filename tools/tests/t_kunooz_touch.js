const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const ty={'.html':'text/html','.js':'text/javascript','.webp':'image/webp','.json':'application/json'};
const srv=http.createServer((q,r)=>{const f=path.join(process.cwd(),q.url.split(/[?#]/)[0]);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':ty[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0,async()=>{
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:800},hasTouch:true,isMobile:true});p.on('pageerror',e=>console.log('ERR',e.message));
try{await p.goto(`http://localhost:${srv.address().port}/kunooz/page/index.html`,{waitUntil:'domcontentloaded'});
await p.waitForFunction(()=>document.querySelector('#load').classList.contains('done'),null,{timeout:60000});
await p.locator('#stage3').scrollIntoViewIfNeeded();await p.waitForTimeout(500);
const st=()=>p.evaluate(()=>document.querySelector('#tgl').textContent+' | story '+document.querySelector('#lm').classList.contains('on'));
const at=(fx,fy)=>p.evaluate(([a,c])=>{const r=document.querySelector('#gl').getBoundingClientRect();return[r.left+r.width*a,r.top+r.height*c]},[fx,fy]);
let c=await at(.5,.55);await p.touchscreen.tap(...c);console.log('tap closed box ->',await st());
await p.waitForFunction(()=>document.querySelector('#cap3').classList.contains('on'),null,{timeout:60000});await p.touchscreen.tap(...await at(.02,.02));await p.waitForTimeout(4000);console.log('tour stopped ->',await st());
await p.screenshot({path:'/tmp/t1.png'});
await p.touchscreen.tap(...await at(.5,.52));await p.waitForTimeout(800);console.log('tap middle model ->',await st());await p.screenshot({path:'/tmp/t2.png'});
await p.evaluate(()=>document.querySelector('#lmX').click());await p.waitForTimeout(3000);
for(const f of[.40,.42,.44,.62,.64,.66]){await p.touchscreen.tap(...await at(.5,f));await p.waitForTimeout(500);const s=await st();console.log('tap y',f,'->',s);if(/story true/.test(s)){await p.evaluate(()=>document.querySelector('#lmX').click());await p.waitForTimeout(2500)}if(s.startsWith('افتح'))break}
}catch(e){console.log('FAIL',e.message.slice(0,300))}
await b.close();srv.close()});
