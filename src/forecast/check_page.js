// Page check for both drafts at phone and desktop width: no sideways overflow, no script errors, no empty title or number,
// chart A has its 2 lines, chart D its 15 bars, the map its 2 canvases, no leftover {{tokens}}.
// usage: python3 src/forecast/build.py && NODE_PATH=$(npm root -g) node src/forecast/check_page.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const f of ['draft.html','draft-en.html']) for(const w of [390,1100]){
const p=await b.newPage({viewport:{width:w,height:844},deviceScaleFactor:w==390?2:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('**fonts.g**',r=>r.abort());
await p.goto('file://'+require('path').join(__dirname,f));await p.waitForTimeout(4200);
console.log(f,w,'scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth),'errors',errs,'empty',await p.evaluate(()=>[...document.querySelectorAll('[id^=t-],#tm,#when,#s-ai,#s-ifs,#pl')].filter(e=>!e.textContent).map(e=>e.id)),'lines in chart A',await p.evaluate(()=>document.querySelectorAll('#c1 svg path').length),'bars in chart D',await p.evaluate(()=>document.querySelectorAll('#c4 .bar').length),'map canvases',await p.evaluate(()=>document.querySelectorAll('#fm canvas').length),'leftover tokens',await p.evaluate(()=>(document.body.innerHTML.match(/\{\{\w+\}\}/g)||[]).length),'hebrew chars',await p.evaluate(()=>(document.body.innerText.match(/[֐-׿]/g)||[]).length));
if(w==390&&f=='draft-en.html'){await p.evaluate(()=>{stop();pos=0;showFrame()});await p.screenshot({path:'/tmp/forecast-en-top.png'});
 for(const id of ['f1','f4']){const e=await p.$('#'+id);await e.scrollIntoViewIfNeeded();await p.waitForTimeout(200);await e.screenshot({path:'/tmp/forecast-en-'+id+'.png'})}
 await p.screenshot({path:'/tmp/forecast-en-full.png',fullPage:true})}
await p.close()}
await b.close()})();
