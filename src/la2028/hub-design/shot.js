const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const H={};
for(const [k,f] of [['A','Main'],['B','Podium'],['C','Radar']]){const p=await b.newPage({viewport:{width:390,height:900}});
await p.goto('file:///home/user/canvas/prev_'+f+'.html');await p.waitForTimeout(1500);
// natural content height: temporarily unset fixed height
H[k]=await p.evaluate(()=>{const r=document.querySelector('body>div');const old=r.style.height;r.style.height='auto';const h=Math.ceil(r.getBoundingClientRect().height);r.style.height=old;return h});
console.log(k,H[k],await p.evaluate(()=>document.documentElement.scrollWidth),await p.evaluate(()=>document.fonts.size));
await p.screenshot({path:'/tmp/d'+k+'.png',fullPage:true});await p.close()}
require('fs').writeFileSync('/home/user/canvas/h.json',JSON.stringify(H));await b.close()})()
