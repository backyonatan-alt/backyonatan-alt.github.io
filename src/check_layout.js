// Full-page layout check for story pages, in both widths.
// Usage: node src/check_layout.js <file-or-url> [more...]
// Fails if the page scrolls sideways, has a page error, or any visible element
// (chart, list, figure, text) sits partly outside the screen, at 390 and 1280 px.
// Elements inside a horizontal scroller, and fixed bars, are skipped.
const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch();let bad=0;
for(const arg of process.argv.slice(2)){const u=/^https?:/.test(arg)?arg:'file://'+path.resolve(arg);
 for(const w of [390,1280]){const p=await b.newPage({viewport:{width:w,height:900}});const err=[];p.on('pageerror',e=>err.push(e.message));
  await p.goto(u,{waitUntil:'networkidle'});await p.waitForTimeout(800);
  const r=await p.evaluate(()=>{const W=innerWidth,out=[];
   const skip=el=>{for(let e=el;e&&e!==document.body;e=e.parentElement){const cs=getComputedStyle(e);if(cs.position==='fixed'||cs.position==='sticky'||((cs.overflowX==='auto'||cs.overflowX==='scroll')&&e!==el))return true;if(cs.display==='none'||cs.visibility==='hidden')return true}return false};
   for(const el of document.querySelectorAll('body *')){const q=el.getBoundingClientRect();if(q.width<2||q.height<2)continue;
    if(q.left<-1||q.right>W+1){if(skip(el))continue;out.push(`${el.tagName.toLowerCase()}${el.id?'#'+el.id:''}${el.className&&typeof el.className==='string'?'.'+el.className.split(' ')[0]:''} ${Math.round(q.left)}..${Math.round(q.right)}`)}}
   const top=out.filter((s,i)=>i<12);return {ov:document.documentElement.scrollWidth-W,n:out.length,top}});
  const ok=!r.ov&&!r.n&&!err.length;if(!ok)bad++;
  console.log(ok?'OK  ':'FAIL',w,arg,ok?'':JSON.stringify({sideways:r.ov,outside:r.n,first:r.top,errors:err}));await p.close()}}
 await b.close();process.exit(bad?1:0)})();
