// Opens the built drafts and saves screenshots. NODE_PATH=$(npm root -g) node check_page.js <out dir>
// three.js comes from cdnjs on the page; the cloud workspace cannot reach it, so the request is served from a local copy (THREE=path).
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const D=__dirname,out=process.argv[2]||'/tmp/passes/page',THREE_=process.env.THREE||'/tmp/passes/three.min.js';
(async()=>{fs.mkdirSync(out,{recursive:true});const s=http.createServer((q,r)=>{fs.readFile(path.join(D,decodeURIComponent(q.url.split('?')[0])),(e,d)=>{if(e){r.writeHead(404);r.end()}else r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const [name,file,w,h,mobile] of [['he-desktop','draft.html',1440,900,0],['en-desktop','draft-en.html',1440,900,0],['he-phone','draft.html',390,780,1],['en-phone','draft-en.html',390,780,1]]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1,isMobile:!!mobile,hasTouch:!!mobile});
 p.on('pageerror',e=>console.log(name,'ERR',e.message));p.on('console',m=>{if(m.type()==='error'&&!/fonts|favicon|more\.js/.test(m.text()))console.log(name,'console',m.text())});
 await p.route('**/three.min.js',r=>r.fulfill({path:THREE_,contentType:'application/javascript'}));
 await p.goto(`http://localhost:${s.address().port}/${file}?still${process.env.LOOK?'#'+process.env.LOOK:''}`);await p.waitForSelector('html[data-ready]',{timeout:120000});
 for(const [i,u] of (process.env.SHOTS||'0:4,3:7,7:1').split(',').map(x=>x.split(':').map(Number))){await p.evaluate(([i,u])=>window.passesGo(i,u),[i,u]);await p.waitForTimeout(300);await p.screenshot({path:`${out}/${process.env.LOOK||'base'}-${name}-${i}.png`})}
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);console.log(name,'sideways overflow px:',ov);
 await p.screenshot({path:`${out}/${process.env.LOOK||'base'}-${name}-full.png`,fullPage:true});await p.close()}
await b.close();s.close()})()
