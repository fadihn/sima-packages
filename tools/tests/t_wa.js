// WhatsApp message carries the chosen finish; box hint fits; preview tags. Run from the repo root.
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch({args:['--disable-gpu']}),root=process.cwd();
await Promise.all(['dar','thuluth','kunooz'].flatMap(n=>['','#en'].map(async h=>{const p=await b.newPage({viewport:{width:360,height:700}});p.on('pageerror',e=>/THREE|WebGL/.test(e.message)||console.log(n,'ERR',e.message));
await p.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='draft.test')return r.abort();const f=root+'/'+n+'/page'+(u.pathname=='/'?'/index.html':u.pathname);fs.existsSync(f)&&!/kunooz.json|model.js|burner.js/.test(f)?r.fulfill({path:f}):r.abort()});
await p.goto('http://draft.test/'+h,{waitUntil:'domcontentloaded'});await p.waitForTimeout(800);
const wa=()=>p.evaluate(()=>[...new Set([...document.querySelectorAll('[data-wa]')].map(a=>new URL(a.href).searchParams.get('text')))].join(' || ')),out=[await wa()];
const pc=()=>p.evaluate(()=>document.querySelector('#pcode')?.textContent);out[0]+='  ['+await pc()+']';const click=s=>p.evaluate(s=>document.querySelector(s).click(),s);
for(const f of n=='kunooz'?['silver','bronze']:n=='dar'?['s']:['g']){await click(n=='kunooz'?`[data-f=${f}]`:`[data-c=${f}]`);out.push(await wa()+'  ['+await pc()+']')}
if(n=='dar'){await click('[data-bt=vip]');out.push('VIP '+await wa())}
out.push(await p.evaluate(()=>{const x=document.querySelector('#bxh');const r=x&&x.getBoundingClientRect(),c=x&&x.parentNode.getBoundingClientRect();return JSON.stringify({w:document.documentElement.scrollWidth,hint:x&&[Math.round(r.width),Math.round(c.width)],og:document.querySelector('[property="og:image"]').content})}));
console.log(n,h,'\n  '+out.join('\n  '));
if(n!='kunooz'){await p.evaluate(()=>document.querySelector('#bxh').scrollIntoView({block:'center'}));await p.screenshot({path:`/tmp/wa_${n}${h?'_en':''}.png`})}})));await b.close()})()
