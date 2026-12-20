const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const s=http.createServer((q,r)=>{const f=path.join('/tmp/passes',q.url.split('?')[0]);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:2});
await p.goto(`http://localhost:${s.address().port}/options.html?style=d&view=carmel&road=5&dpr=2`);await p.waitForFunction(()=>document.title=='ready',null,{timeout:180000});
await p.evaluate(()=>{document.getElementById('t').style.display='none'});await p.screenshot({path:'/tmp/passes/mock/bg.png'});await b.close();s.close()})()
