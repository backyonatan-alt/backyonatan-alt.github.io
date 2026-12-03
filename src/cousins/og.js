// Renders cousins/he/preview.png, the Hebrew share image (1200x630), in the style of cousins/cousins-preview.png (the English one, kept as is).
// The map is the page's own map at 1922: the built cousins/he/index.html is loaded with the fonts inlined, the map stage fills the frame and the title sits on top.
// usage: node src/cousins/build.js && NODE_PATH=$(npm root -g) node src/cousins/og.js [fontsource dir] [out file]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/';
const OUT=process.argv[3]||path.join(__dirname,'../../cousins/he/preview.png');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const w of [800,900])FF+=ff('Sofia Sans Extra Condensed','sofia-sans-extra-condensed','latin',w);
for(const sub of ['hebrew','latin'])for(const w of [400,500,600,700])FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',sub,w);
const page=fs.readFileSync(path.join(__dirname,'../../cousins/he/index.html'),'utf8').replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'').replace('</head>','<style>'+FF+'</style></head>');
const CSS=`.mapbox{position:fixed!important;inset:0!important;width:1200px!important;height:630px!important;min-height:0!important;border:0!important;z-index:50}
.mapbox::before{display:none!important}.clock,.zoom,#tip,#lost{display:none!important}
#og{position:fixed;inset:0;z-index:60;pointer-events:none;direction:rtl;color:#e9edf7}
#og .fade{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(to top,rgba(14,23,48,.92),rgba(14,23,48,0))}
#og .yr{position:absolute;left:46px;top:28px;font:900 96px/.85 "Sofia Sans Extra Condensed";letter-spacing:.01em}
#og .yr span{display:block;font:600 17px/1 "IBM Plex Sans Hebrew";color:#98a5c2;margin-top:10px}
#og h1{position:absolute;right:46px;bottom:96px;font:700 112px/1 "IBM Plex Sans Hebrew";margin:0}
#og h1 b{color:#e8b93e;font-weight:700}
#og p{position:absolute;right:48px;bottom:44px;font:400 30px/1.2 "IBM Plex Sans Hebrew";margin:0}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
await p.route(/^https?:/,r=>r.abort());
await p.setContent(page,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
// move the timeline to 1922, the same year as the English image
const y=await p.evaluate(()=>{const W=ATLAS.WARP,y=1922;for(let i=1;i<W.length;i++)if(y<=W[i][0])return W[i-1][1]+(W[i][1]-W[i-1][1])*(y-W[i-1][0])/(W[i][0]-W[i-1][0])});
const tl=await p.$('#tlwrap');await tl.scrollIntoViewIfNeeded();const bb=await tl.boundingBox();await p.mouse.click(bb.x+bb.width*y,bb.y+bb.height/2);
await p.addStyleTag({content:CSS});await p.evaluate(()=>{scrollTo(0,0);const d=document.createElement('div');d.id='og';
 d.innerHTML='<div class="fade"></div><div class="yr">1922<span>חציית האוקיינוס</span></div><h1>עם של <b>בני דודים</b></h1><p>3,000 שנה של העם היהודי על מפה אחת</p>';document.body.appendChild(d)});
await p.waitForTimeout(3500);
fs.mkdirSync(path.dirname(OUT),{recursive:true});await p.screenshot({path:OUT});await b.close();console.log('wrote',OUT)})();
