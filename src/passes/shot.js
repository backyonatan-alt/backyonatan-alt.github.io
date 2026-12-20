// NODE_PATH=$(npm root -g) node shot.js <folder with draft3d.html and data> <out dir>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const dir=process.argv[2],out=process.argv[3];
const srv=http.createServer((q,s)=>{const f=path.join(dir,q.url.split('?')[0]);fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);s.end()}else s.end(d)})}).listen(0,async()=>{
 const port=srv.address().port,b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 for(const [v,w,h] of [['all',1600,1000],['carmel',1600,1000],['jez',1600,1000],['yarkon',1600,1000],['latrun',1600,1000]]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});p.on('console',m=>m.type()=='error'&&console.log(m.text()));
  await p.goto(`http://localhost:${port}/draft3d.html?view=${v}`);await p.waitForFunction(()=>document.title=='ready',null,{timeout:120000});
  await p.screenshot({path:`${out}/passes-${v}.png`});await p.close();console.log(v)}
 await b.close();srv.close()});
