// NODE_PATH=$(npm root -g) node shot_options.js <work folder> <out dir> [styles] [views]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const dir=process.argv[2],out=process.argv[3],styles=(process.argv[4]||'a,b,c').split(','),views=(process.argv[5]||'carmel,all').split(','),roads=(process.argv[6]||'0').split(',');
const srv=http.createServer((q,s)=>{const f=path.join(dir,q.url.split('?')[0]);fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);s.end()}else s.end(d)})}).listen(0,async()=>{
 const port=srv.address().port,b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 for(const st of styles)for(const v of views)for(const rd of roads){
  const p=await b.newPage({viewport:v==='top'?{width:1100,height:1450}:{width:1600,height:1000},deviceScaleFactor:1});p.on('console',m=>m.type()=='error'&&console.log(m.text()));p.on('pageerror',e=>console.log(String(e)));
  await p.goto(`http://localhost:${port}/options.html?style=${st}&view=${v}&road=${rd}&dpr=2`);await p.waitForFunction(()=>document.title=='ready',null,{timeout:180000});
  await p.screenshot({path:`${out}/option-${st}-${v}${+rd?'-road'+rd:''}.png`});await p.close();console.log(st,v,rd)}
 await b.close();srv.close()});
