// Usage: (cd kunooz/page && python3 -m http.server 8820) then: NODE_PATH=$(npm root -g) node tools/tests/t_kunooz.js <out dir>
const OUT=process.argv[2]||'/tmp';
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const [h,w,tag] of [['',1280,'ar'],['#en',1280,'en'],['',390,'arm'],['#en',390,'enm']]){
 const p=await b.newPage({viewport:{width:w,height:800}});p.on('pageerror',e=>console.log(tag,'ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(tag,m.text()));p.on('response',r=>r.status()>=400&&console.log(tag,r.status(),r.url()));
 await p.goto('http://localhost:8820/index.html'+h,{waitUntil:'domcontentloaded'});
 await p.waitForFunction(()=>document.querySelector('#load').classList.contains('done'),{timeout:60000});
 console.log(tag,await p.evaluate(()=>[document.documentElement.scrollWidth,document.title,document.dir,document.querySelector('#gl').style.display,[...document.querySelectorAll('[data-k]')].filter(x=>!x.textContent||x.textContent=='undefined').length, document.dir=='ltr'?document.body.innerText.match(/[\u0600-\u06ff][^\n]*/g):null]));
 await p.evaluate(()=>document.querySelectorAll('.rv').forEach(e=>e.classList.add('in')));await p.waitForTimeout(1500);
 await p.screenshot({path:`${OUT}/s_${tag}.jpg`,type:'jpeg',quality:70,fullPage:true});
 if(tag=='ar'||tag=='enm'){
  await p.click('#gnext');await p.waitForTimeout(600);console.log(tag,'gallery next ->',await p.textContent('#gcount'));
  await p.click('#gprev');await p.waitForTimeout(600);console.log(tag,'prev ->',await p.textContent('#gcount'));
  await p.click('#fin3 [data-f=silver]');await p.waitForTimeout(500);console.log(await p.getAttribute('#gimg','src'));
  await p.evaluate(()=>document.querySelector('#tgl').click());console.log(await p.textContent('#tgl'));
  await p.locator('#stage3').scrollIntoViewIfNeeded();
  await p.waitForFunction(()=>document.querySelector('#cap3').classList.contains('on'),{timeout:100000}).catch(e=>console.log('no tour'));
  await p.screenshot({path:`${OUT}/o_${tag}.jpg`,type:'jpeg',quality:70});
  await p.evaluate(()=>{location.hash=location.hash=='#en'?'':'#en'});await p.waitForTimeout(500);console.log('switched',await p.evaluate(()=>[document.dir,document.querySelector('#tgl').textContent,document.querySelector('#cap3 b').textContent]));
  await p.evaluate(()=>document.querySelector('#chips button:nth-child(2)').click());await p.waitForTimeout(1800);await p.screenshot({path:`${OUT}/l_${tag}.jpg`,type:'jpeg',quality:70});
 }
 await p.close()}
await b.close()})()
