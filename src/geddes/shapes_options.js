// Options for the "all blocks at one scale" figure, for Yonatan to pick from. Writes /tmp/shapes/opt-*.png (phone width). Not part of the build.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD='/home/claude/fonts/node_modules/@fontsource/';const D=fs.readFileSync(path.join(__dirname,'map_data.json'),'utf8');
const ff=(sub,w)=>'@font-face{font-family:"Heebo";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,'heebo/files/heebo-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
const FF=['hebrew','latin'].map(s=>[400,500,700].map(w=>ff(s,w)).join('')).join('');
const html=opt=>`<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>${FF}body{margin:0;background:#fff;font-family:Heebo;width:390px}canvas{display:block}</style></head><body><canvas id="c"></canvas><script>
var D=${D},OPT='${opt}',W=390,DPR=2,COLS=OPT=='C'?3:4,PAD=14;
var B=D.blocks.filter(function(b){return b.intable}).map(function(b,i){var r=b.p,x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;r.forEach(function(q){for(var k=0;k<q.length;k+=2){x0=Math.min(x0,q[k]);x1=Math.max(x1,q[k]);y0=Math.min(y0,q[k+1]);y1=Math.max(y1,q[k+1])}});
 b.bb=[x0,y0,x1,y1];b.kind=b.g.length?'g':b.pub?'p':'n';b.idx=D.blocks.indexOf(b);return b});
var G={};D.gardens.forEach(function(g){(G[g.b]=G[g.b]||[]).push(g)});var H={};D.bld.forEach(function(h){if(h[0]>=0)(H[h[0]]=H[h[0]]||[]).push(h)});
var maxd=Math.max.apply(null,B.map(function(b){return Math.max(b.bb[2]-b.bb[0],b.bb[3]-b.bb[1])})),cw=(W-PAD*2)/COLS,s=(cw-10)/maxd,LBL=OPT=='A'?30:34;
var FILL={g:'#e9a380',p:'#f3c9ad',n:'#f7e3d6'};
var groups=OPT=='B'?[['27 בלוקים קיבלו גינה',B.filter(function(b){return b.kind=='g'})],['13 קיבלו מבנה ציבור במקום',B.filter(function(b){return b.kind=='p'})],['24 לא קיבלו כלום',B.filter(function(b){return b.kind=='n'})]]:[[null,B.slice()]];
groups.forEach(function(g){g[1].sort(function(a,b){return a.area-b.area})});
// layout
var y=PAD,cells=[],heads=[];groups.forEach(function(g){if(g[0]){heads.push([g[0],y+22]);y+=40}
 for(var i=0;i<g[1].length;i+=COLS){var row=g[1].slice(i,i+COLS),rh=Math.max.apply(null,row.map(function(b){return (b.bb[3]-b.bb[1])*s}));
  row.forEach(function(b,k){cells.push([b,W-PAD-cw*(k+.5),y+rh/2,rh])});y+=rh+LBL+12}y+=g[0]?10:0});
var c=document.getElementById('c');c.width=W*DPR;c.height=y*DPR;c.style.width=W+'px';c.style.height=y+'px';var x=c.getContext('2d');x.scale(DPR,DPR);
heads.forEach(function(h){x.font='700 17px Heebo';x.fillStyle='#1c1f24';x.textAlign='right';x.direction='rtl';x.fillText(h[0],W-PAD,h[1]);x.fillStyle='#e5e7eb';x.fillRect(PAD,h[1]+8,W-PAD*2,1)});
function ring(q,cx,cy,b){x.beginPath();var mx=(b.bb[0]+b.bb[2])/2,my=(b.bb[1]+b.bb[3])/2;for(var k=0;k<q.length;k+=2){var px=cx+(q[k]-mx)*s,py=cy-(q[k+1]-my)*s;k?x.lineTo(px,py):x.moveTo(px,py)}x.closePath()}
cells.forEach(function(cl){var b=cl[0],cx=cl[1],cy=cl[2],rh=cl[3];
 b.p.forEach(function(q){ring(q,cx,cy,b);x.fillStyle=OPT=='C'?'#f4f5f8':OPT=='0'?'#d0d3dc':FILL[b.kind];x.fill();if(OPT=='C'){x.strokeStyle='#d5d9e2';x.lineWidth=1;x.stroke()}});
 if(OPT=='C')(H[b.idx]||[]).forEach(function(h){ring(h.slice(2),cx,cy,b);x.fillStyle=h[1]<=50?'#d9652a':'#c9cdd6';x.fill()});
 (G[b.c]||[]).forEach(function(g){g.p.forEach(function(q){ring(q,cx,cy,b);x.fillStyle='#5fc24e';x.fill();x.strokeStyle='#3f9e38';x.lineWidth=.8;x.stroke()})});
 x.textAlign='center';x.direction='rtl';var ty=cy+rh/2+15;
 var nm=(G[b.c]||[]).map(function(g){return g.n}).join(', ');
 if(OPT=='A'){x.font='700 12px Heebo';x.fillStyle='#1c1f24';x.fillText(b.area+' דונם',cx,ty);}
 else{x.font='700 12px Heebo';x.fillStyle=nm?'#1f7a36':'#6b7280';var t=nm||(b.pub?b.pub:'בלי גינה');if(t.length>16)t=t.slice(0,15)+'…';x.fillText(t,cx,ty);x.font='400 11px Heebo';x.fillStyle='#6b7280';x.fillText(b.area+' דונם'+(OPT=='C'&&nm?' · '+(H[b.idx]||[]).filter(function(h){return h[1]<=50}).length+' בתים על הגינה':''),cx,ty+14)}});
</script></body></html>`;
(async()=>{fs.mkdirSync('/tmp/shapes',{recursive:true});const b=await chromium.launch();
for(const o of ['A','B','C']){const p=await b.newPage({viewport:{width:390,height:800},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.setContent(html(o));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await (await p.$('#c')).screenshot({path:'/tmp/shapes/opt-'+o+'.png'});console.log(o,errs,await p.evaluate(()=>document.getElementById('c').style.height));await p.close()}
await b.close()})();
