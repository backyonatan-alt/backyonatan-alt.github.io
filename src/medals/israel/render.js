// node render.js <fontsdir> <outdir>: renders f1..f4 at 640 and 390 wide
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [fd,out]=process.argv.slice(2),H=__dirname;
const F=(fam,pkg,w,sub)=>`@font-face{font-family:"${fam}";font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(fd,'fontsource-'+pkg+'-5.3.1/files/'+pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')})}`;
let ff='';for(const w of [400,500,700])for(const sub of ['hebrew','latin'])ff+=F('Heebo','heebo',w,sub);
for(const sub of ['hebrew','latin'])ff+=F('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',700,sub);
const h=fs.readFileSync(H+'/charts.html','utf8').replace('/*FONTS*/',ff).replace('/*DATA*/',fs.readFileSync(H+'/chart_data.json','utf8'));
const t=path.join(out,'_r.html');fs.writeFileSync(t,h);
(async()=>{const b=await chromium.launch();
for(const [w,tag] of [[640,''],[390,'-390']]){const p=await b.newPage({viewport:{width:w,height:1000},deviceScaleFactor:2});await p.goto('file://'+t);await p.waitForTimeout(300);
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);console.log(w,'overflow',ov);
 for(const id of ['f1','f2','f3','f4'])await (await p.$('#'+id)).screenshot({path:path.join(out,id+tag+'.png')});await p.close()}
await b.close()})();
