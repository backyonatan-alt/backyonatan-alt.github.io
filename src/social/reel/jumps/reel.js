// "What made the name jump?" reel (names quiz). Every baby on screen is one baby in the CBS table.
// usage: NODE_PATH=$(npm root -g) node reel.js <@fontsource dir> <outdir> [45]   SHARD=i/n, ONLY=1.5,6
// timing.json follows his voice; change it there, not here.
const {chromium}=require('playwright');const fs=require('fs');
const [,,FONTS,OUT,FMT]=process.argv;const FEED=FMT==='45',FPS=30,H=FEED?1350:1920;
const T=JSON.parse(fs.readFileSync(__dirname+'/timing.json','utf8'));
const f=(fam,w,file)=>['hebrew','latin'].map(s=>`@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${FONTS}/${file}/files/${file}-${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const HTML=`<!doctype html><meta charset=utf-8><style>${f('FR',900,'frank-ruhl-libre')+f('AS',600,'assistant')+f('AS',800,'assistant')+f('RB',900,'rubik')}body{margin:0;background:#fff}canvas{display:block}i{position:absolute;opacity:0}</style><canvas id=c width=1080 height=${H}></canvas><i style="font:900 9px FR">אa1</i><i style="font:800 9px AS">אa1</i><i style="font:600 9px AS">אa1</i><i style="font:900 9px RB">אa1</i><script>${fs.readFileSync(__dirname+'/scenes.js','utf8')}</script>`;
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:H}});
 p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.setContent(HTML);await p.evaluate(()=>document.fonts.ready);await p.evaluate(([T,F])=>init(T,F),[T,FEED]);
 const N=Math.round(T.total*FPS),[SI,SN]=(process.env.SHARD||'0/1').split('/').map(Number);
 const fr=process.env.ONLY?process.env.ONLY.split(',').map(s=>Math.round(s*FPS)):Array.from({length:N},(_,i)=>i).filter(i=>i%SN===SI);
 for(const q of fr){await p.evaluate(t=>draw(t),q/FPS);await p.screenshot({path:`${OUT}/${String(q).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}
 await b.close()})();
