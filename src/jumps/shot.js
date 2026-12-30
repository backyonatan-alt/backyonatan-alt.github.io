// node src/jumps/shot.js <outdir>: plays the whole game in both languages, saves screens, checks clicks, score and errors
const {chromium}=require('playwright'),path=require('path'),out=process.argv[2];
(async()=>{const b=await chromium.launch();for(const [f,l] of [['draft.html','he'],['draft-en.html','en']])for(const w of [390,1280]){
 const p=await b.newPage({viewport:{width:w,height:w<500?844:900}}),er=[];p.on('pageerror',e=>er.push(e.message));
 await p.goto('file://'+path.join(__dirname,f),{waitUntil:'networkidle'});await p.waitForTimeout(1200);const s=n=>p.screenshot({path:`${out}/${l}-${w}-${n}.png`});await s('0q');
 let ok=0;for(let i=0;i<8;i++){const k=i%4;await p.click(`.o button[data-k="${k}"]`);if(await p.$('.o button.ok[data-k="'+k+'"]'))ok++;await p.waitForTimeout(1000);await s(i+'a');
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(ov>0)er.push('overflow '+i);await p.click('.go');await p.waitForTimeout(150);if(i==2)await s('3q')}
 await s('end');console.log(l,w,'right',ok,'|',await p.innerText('.big'),er);await p.screenshot({path:`${out}/${l}-${w}-full.png`,fullPage:true});await p.close()}await b.close()})();
