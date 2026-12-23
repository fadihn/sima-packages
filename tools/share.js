// Makes share.jpg (1200x630 link preview) for each product page. Run from the repo root: NODE_PATH=$(npm root -g) node tools/share.js
const {chromium}=require('playwright'),fs=require('fs');
const uri=(f,t)=>`data:image/${t};base64,`+fs.readFileSync(f).toString('base64'),I='home/page/img/';
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1200,height:630}});
for(const [n,f,h] of [['dar','dar.webp',400],['thuluth','thuluth.webp',400],['kunooz','kunooz-case.webp',0]]){
await p.setContent(`<body style="margin:0;width:1200px;height:630px;background:radial-gradient(circle at 50% 55%,#6d8fe6,#3355ad 85%);position:relative">
<img src="${uri(I+'logo.svg','svg+xml')}" style="position:absolute;left:50%;top:42px;transform:translateX(-50%);height:76px">
<img src="${uri(I+f,'webp')}" style="position:absolute;left:50%;top:${h?160:225}px;transform:translateX(-50%);${h?`height:${h}px`:'width:960px'};filter:drop-shadow(0 18px 22px rgba(10,18,40,.45))">`);
await p.waitForTimeout(300);await p.screenshot({path:n+'/page/share.jpg',type:'jpeg',quality:86})}
await b.close()})();
