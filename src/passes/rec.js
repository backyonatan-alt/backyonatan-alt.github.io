// Records the step-through as frames. NODE_PATH=$(npm root -g) node rec.js <work> <outdir> [view] [fps] [dur]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [work,out,view='ara',fps='12',dur='2.4']=process.argv.slice(2);
(async()=>{fs.mkdirSync(out,{recursive:true});const s=http.createServer((q,r)=>{fs.readFile(path.join(work,q.url.split('?')[0]),(e,d)=>{if(e){r.writeHead(404);r.end()}else r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:1});
await p.goto(`http://localhost:${s.address().port}/options.html?style=d&view=${view}&road=5&dpr=1&step=1&rec=1&dur=${dur}`);await p.waitForFunction(()=>document.title=='ready',null,{timeout:180000});
const only=process.env.ONLY;const N=Math.round(13*dur*fps);
for(let f=0;f<N;f++){if(only&&!only.split(',').includes(''+f))continue;await p.evaluate(t=>window.frame(t),f/fps);await p.screenshot({path:`${out}/f${String(f).padStart(4,'0')}.png`})}
await b.close();s.close()})()
