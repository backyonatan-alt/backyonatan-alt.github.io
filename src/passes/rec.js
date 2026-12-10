// Records the step-through tour as frames. NODE_PATH=$(npm root -g) node rec.js <work> <outdir> [fps] [dur] [only=ids]
// env FROM / TO (seconds) record a part; env SHOTS="t1,t2" saves single frames instead.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [work,out,fps="10",dur="1.6",only=""]=process.argv.slice(2);
(async()=>{fs.mkdirSync(out,{recursive:true});const s=http.createServer((q,r)=>{fs.readFile(path.join(work,q.url.split('?')[0]),(e,d)=>{if(e){r.writeHead(404);r.end()}else r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:1});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${s.address().port}/options.html?style=${process.env.STYLE||'f'}&view=ara&road=5&dpr=1&step=1&rec=1&dur=${dur}${only?'&only='+only:''}${process.env.LANG_?'&lang='+process.env.LANG_:''}`);await p.waitForFunction(()=>document.title=='ready',null,{timeout:180000});
const total=await p.evaluate(()=>window.TOTAL);console.log('total',total);
if(process.env.SHOTS){for(const t of process.env.SHOTS.split(',')){await p.evaluate(t=>window.frame(t),+t);await p.screenshot({path:`${out}/t${t}.png`})}}
else{const a=Math.round(+(process.env.FROM||0)*fps),z=Math.round(Math.min(total,+(process.env.TO||1e9))*fps);
 for(let f=a;f<z;f++){await p.evaluate(t=>window.frame(t),f/fps);await p.screenshot({path:`${out}/f${String(f).padStart(5,'0')}.jpg`,quality:92,type:'jpeg'})}}
await b.close();s.close()})()
