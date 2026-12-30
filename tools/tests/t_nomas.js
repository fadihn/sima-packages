// Nomas links on the four pages: address, language, layout. Usage, from the repo root: NODE_PATH=$(npm root -g) node tools/tests/t_nomas.js <out dir>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),OUT=process.argv[2]||'/tmp',root=process.cwd();
const P={home:'/',dar:'/incense/dar/',thuluth:'/incense/thuluth/',kunooz:'/kunooz/'};
(async()=>{const b=await chromium.launch({args:['--disable-gpu']});let bad=0;
await Promise.all(Object.entries(P).map(async([n,u])=>{for(const live of[true,false])for(const w of live?[1280,768,390,360,320]:[390])for(const l of['ar','en']){
 const o=live?'https://products.sima.sa':'https://draft.test',p=await b.newPage({viewport:{width:w,height:850}}),err=[];
 p.on('pageerror',e=>/THREE|WebGL/.test(e.message)||err.push(e.message));
 await p.route('**/*',r=>{const x=new URL(r.request().url());if(/fonts\./.test(x.host))return r.continue();if(x.origin!==o||!x.pathname.startsWith(u))return r.abort();
  const f=path.join(root,n,'page',x.pathname.slice(u.length)||'index.html');/kunooz\.json|model\.js|burner\.js|\/(box|vip)\/index/.test(f)||!fs.existsSync(f)?r.abort():r.fulfill({path:f})});
 await p.goto(o+u,{waitUntil:'domcontentloaded'});if(l==='en')await p.evaluate(()=>{location.hash='en'});await p.waitForTimeout(700);
 await p.locator('.nm').scrollIntoViewIfNeeded();await p.waitForFunction(()=>[...document.querySelectorAll('.nm img')].every(i=>i.complete&&i.naturalWidth));
 const d=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,clip:[...document.querySelectorAll('header .btn')].some(e=>e.scrollWidth>e.clientWidth+1),links:[...document.querySelectorAll('[data-nomas]')].map(a=>[a.href,a.textContent,a.target,a.offsetWidth>0]),
  head:(()=>{const r=[...document.querySelectorAll('header .logo,header .btn')].filter(e=>e.offsetWidth).map(e=>e.getBoundingClientRect());return r.every((a,i)=>a.left>=0&&a.right<=innerWidth&&r.every((c,j)=>i===j||a.right<=c.left+1||c.right<=a.left+1||a.bottom<=c.top||c.bottom<=a.top))})(),
  text:document.querySelector('.nm').innerText.replace(/\n+/g,' | ')}));
 const ok=!err.length&&d.sw<=w&&!d.clip&&d.links[0][3]===!(n==='kunooz'&&w<=700)&&d.head&&d.links.length===2&&d.links.every(x=>x[0]===`https://products.sima.sa/nomas/?lang=${l}`&&x[2]===(live?'':'_blank'))&&d.links[1][3]&&/[؀-ۿ]/.test(d.text)===(l==='ar');
 if(!ok)bad++;console.log(ok?'ok ':'BAD',n,live?'live':'draft',w,l,'header link',d.links[0][3],ok?'':JSON.stringify([err,d]));
 if(live&&[1280,390,320].includes(w)){await p.locator('.nm').screenshot({path:`${OUT}/nm_${n}_${w}_${l}.png`});await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:`${OUT}/hd_${n}_${w}_${l}.png`,clip:{x:0,y:0,width:w,height:110}})}
 await p.close()}}));
await b.close();console.log(bad?bad+' BAD':'all ok');process.exit(bad?1:0)})()
