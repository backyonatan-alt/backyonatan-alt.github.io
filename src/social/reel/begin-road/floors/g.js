// node g.js <outdir> <i/n | t1,t2..>  1080x1920; the 4:5 is the crop y=290..1640
const {chromium}=require('playwright'),fs=require('fs');const [,,O,SH]=process.argv;
const F='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-';
const f=w=>['hebrew','latin'].map(s=>`@font-face{font-family:H;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${F}${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const D=JSON.parse(fs.readFileSync('two.json')),DUR=20;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.setContent(`<!doctype html><meta charset=utf-8><style>${f(500)}${f(800)}body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:#0a0d13;font-family:H;direction:rtl;color:#fff}
#g,#gs,canvas{position:absolute;left:0;top:0;width:1080px;height:1920px}#gs{background:linear-gradient(#05070ba8 0,#05070bf2 280px,#05070bee 590px,#05070b00 760px,#05070b00 1180px,#05070bf5 1420px,#05070b 100%)}
.t{position:absolute;right:60px;left:60px;top:326px;font:800 80px/1.12 H;letter-spacing:-.01em}.t em{font-style:normal;color:#ffd24a}.t i{font-style:normal;color:#ff6a6a}.t small{display:block;font:500 34px/1.3 H;color:#b9c3ce;margin-top:16px;letter-spacing:0}
#f{position:absolute;left:0;right:0;top:1592px;text-align:center;font:500 21px H;color:#a3adb8;white-space:nowrap}
#e{position:absolute;inset:0;background:#0a0d13;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}#e b{font:800 104px/1.14 H}#e em{font-style:normal;color:#ffd24a}#e span{font:500 50px H;margin-top:52px;color:#dfe5ec}#e u{text-decoration:none;font:800 42px H;margin-top:52px;background:#fff;color:#05070b;padding:14px 32px;border-radius:99px;direction:ltr}</style>
<div style="position:absolute;inset:0;overflow:hidden;direction:ltr"><img id=g></div><div id=gs></div><canvas id=c width=1080 height=1920></canvas><div class=t id=t></div><div id=f></div>
<div id=e><b>נתיב לא מספיק,<br>אם כולם מחכים<br><em>באותו צומת</em></b><span>איפה האוטובוס שלכם נתקע?</span><u>bengurion.yonatanback.com</u></div>`);
await p.evaluate(()=>document.fonts.ready);
await p.evaluate(D=>{const $=i=>document.getElementById(i),c=$('c').getContext('2d'),cl=x=>Math.max(0,Math.min(1,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)};
const Y='#ffd24a',RD='#ff5a5a',X=s=>985-s*890,SY=1010,TY=1300;// street, tunnel
const at=(p,t)=>{if(t<p[0][0]||t>p[p.length-1][0])return null;for(let i=1;i<p.length;i++)if(t<=p[i][0]){const a=p[i-1],b=p[i];return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]||1)}};
const rr=(x,y,w,h,r,f)=>{c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()};
const tx=(s,x,y,sz,col,w=500,al='center')=>{c.font=`${w} ${sz}px H`;c.fillStyle=col;c.textAlign=al;c.direction='rtl';c.fillText(s,x,y)};
const J=[[.115,'יהודית'],[.339,'קפלן'],[.776,'שאול המלך']];

let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const glow=(x,y,r,col,a)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'transparent');const o=c.globalAlpha;c.globalAlpha=o*a;c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.globalAlpha=o};
const beam=(x,y,l,h,a)=>{const g=c.createLinearGradient(x,0,x-l,0);g.addColorStop(0,'#fff3c4');g.addColorStop(1,'transparent');const o=c.globalAlpha;c.globalAlpha=o*a;c.fillStyle=g;c.beginPath();c.moveTo(x,y-4);c.lineTo(x-l,y-h*.4);c.lineTo(x-l,y+h*.6);c.lineTo(x,y+6);c.fill();c.globalAlpha=o};
// small dim bus (other real buses): d=1 heads left
const mini=(x,y,d,a)=>{const o=c.globalAlpha;c.globalAlpha=o*a;rr(x-29,y-13,58,25,5,'#8b7a40');c.fillStyle='#1b1f27';for(let i=0;i<4;i++)c.fillRect(x-24+i*12.5,y-8,10,9);c.fillStyle=d>0?'#ff4b3d':'#ffe9a8';c.fillRect(x+26,y+3,4,5);c.fillStyle=d>0?'#ffe9a8':'#ff4b3d';c.fillRect(x-30,y+3,4,5);c.globalAlpha=o};
// hero bus, front on the left
const bus=(x,y,brk)=>{const w=196,h=80;beam(x-w/2,y+18,150,64,.5);if(brk>0)glow(x+w/2,y+18,95,'#ff2a1a',.95*brk);
 c.shadowColor='#ffd24a';c.shadowBlur=34;c.fillStyle=Y;c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,[20,12,8,10]);c.fill();c.shadowBlur=0;
 const g=c.createLinearGradient(0,y-h/2,0,y+h/2);g.addColorStop(0,'#ffffff55');g.addColorStop(.4,'#ffffff00');g.addColorStop(1,'#0000004d');c.fillStyle=g;c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,[20,12,8,10]);c.fill();
 c.fillStyle='#18222e';c.beginPath();c.roundRect(x-w/2+5,y-h/2+13,26,34,[14,4,4,6]);c.fill();
 for(let i=0;i<4;i++){const wx=x-w/2+40+i*37;c.fillStyle='#22303f';c.beginPath();c.roundRect(wx,y-h/2+13,31,28,4);c.fill();c.fillStyle='#ffe7a3';c.globalAlpha*=.35;c.beginPath();c.roundRect(wx,y-h/2+13,31,28,4);c.fill();c.globalAlpha/=.35}
 c.fillStyle='#0d1219';for(const k of[-.29,.3]){c.beginPath();c.arc(x+k*w,y+h/2,17,0,7);c.fillStyle='#0b0e14';c.fill();c.beginPath();c.arc(x+k*w,y+h/2,8,0,7);c.fillStyle='#97a2ae';c.fill()}
 c.fillStyle='#fffbe0';c.fillRect(x-w/2-1,y+12,7,12);c.fillStyle=brk>0?'#ff3b2b':'#8f1d14';c.fillRect(x+w/2-6,y+6,7,20)};
const train=(x,y,v)=>{const w=88;if(v>0){const g=c.createLinearGradient(x+100,0,x+100+520*v,0);g.addColorStop(0,'#ff5a5add');g.addColorStop(1,'transparent');c.fillStyle=g;c.fillRect(x+100,y-26,520*v,44);for(let i=0;i<4;i++){c.fillStyle='#ffd9d955';c.fillRect(x+110,y-20+i*11,(260+i*70)*v,2)}}
 beam(x-w*1.5-8,y+6,240,70,.65);glow(x,y,250,'#ff5a5a',.35);
 for(let i=0;i<3;i++){const X0=x-w*1.5-4+i*(w+4);c.fillStyle='#f4f6f8';c.beginPath();c.roundRect(X0,y-34,w,58,i==0?[30,5,5,8]:i==2?[5,30,8,5]:5);c.fill();c.fillStyle=RD;c.beginPath();c.roundRect(X0,y+4,w,20,i==0?[0,0,5,8]:i==2?[0,0,8,5]:0);c.fill();
  c.fillStyle='#202c39';c.beginPath();c.roundRect(X0+(i==0?6:8),y-24,w-(i==0?14:16)-(i==2?6:0),22,i==0?[18,4,4,4]:4);c.fill();c.fillStyle='#ffe7a3';for(let k=0;k<3;k++){c.globalAlpha*=.5;c.fillRect(X0+22+k*20,y-20,13,14);c.globalAlpha/=.5}}};
const SK=[];{let x=-60;while(x<1180){const w=46+rnd()*70,h=70+rnd()*150;SK.push([x,w,h,rnd()]);x+=w+3+rnd()*9}}
const WN=[];for(const [x,w,h] of SK)for(let i=8;i<w-10;i+=14)for(let j=12;j<h-8;j+=19)if(rnd()<.36)WN.push([x+i,j,h,rnd()]);
function base(a,sky0){const sky=1;c.globalAlpha=a;const S0=SY-66;
 let g=c.createLinearGradient(0,470,0,S0);g.addColorStop(0,'#0a0d13');g.addColorStop(.55,'#141c30');g.addColorStop(1,'#3a3350');c.fillStyle=g;c.fillRect(0,470,1080,S0-470);
 c.globalAlpha=a*sky;
 // far layer, then near layer with lit windows: an illustration
 for(const [x,w,h] of SK){c.fillStyle='#1c2338';c.fillRect(1080-x*.96,S0-h*1.45,w*.8,h*1.45)}
 // three towers by the Kaplan junction
 const tw=(x,w,h,k)=>{const q=c.createLinearGradient(x,0,x+w,0);q.addColorStop(0,'#46527a');q.addColorStop(1,'#232b45');c.fillStyle=q;c.fillRect(x,S0-h,w,h);c.fillStyle='#ffe3a0';for(let i=6;i<w-8;i+=12)for(let j=12;j<h-10;j+=15)if((i*7+j*13+k)%5<2){c.globalAlpha=a*sky*.42;c.fillRect(x+i,S0-h+j,6,7)}c.globalAlpha=a*sky};
 tw(742,62,236,1);tw(815,54,258,3);tw(880,58,212,2);
 for(const [x,w,h] of SK){const q=c.createLinearGradient(0,S0-h,0,S0);q.addColorStop(0,'#2b3450');q.addColorStop(1,'#171c2c');c.fillStyle=q;c.fillRect(x,S0-h*.72,w,h*.72)}
 c.fillStyle='#ffdf94';for(const [x,j,h,z] of WN){const y=S0-h*.72+j;if(y<S0-14){c.globalAlpha=a*sky*(.25+z*.5);c.fillRect(x,y,6,8)}}
if(sky0<1){c.globalAlpha=1-sky0;c.fillStyle=g;c.fillRect(0,470,1080,S0-470)}
 c.globalAlpha=a;
 g=c.createLinearGradient(0,SY+62,0,1560);g.addColorStop(0,'#3a2e28');g.addColorStop(.4,'#241c19');g.addColorStop(1,'#0f0c0b');c.fillStyle=g;c.fillRect(0,SY+62,1080,1560-SY-62);
 sd=99;for(let i=0;i<150;i++){c.fillStyle=rnd()<.5?'#4c3c33':'#17110f';c.globalAlpha=a*.5;c.beginPath();c.ellipse(rnd()*1080,SY+75+rnd()*450,3+rnd()*9,2+rnd()*4,0,0,7);c.fill()}c.globalAlpha=a;
 g=c.createLinearGradient(0,TY-72,0,TY+66);g.addColorStop(0,'#05070b');g.addColorStop(.7,'#121826');g.addColorStop(1,'#1d2434');c.fillStyle=g;c.fillRect(0,TY-72,1080,138);
 c.fillStyle='#6d5a4e';c.fillRect(0,TY-80,1080,9);c.fillRect(0,TY+66,1080,9);c.fillStyle='#4b576b';c.fillRect(0,TY+32,1080,4);
 for(let x=30;x<1080;x+=90){glow(x,TY-62,46,'#ffcf8a',.5);c.fillStyle='#ffe3b0';c.fillRect(x-9,TY-68,18,4)}
 g=c.createLinearGradient(0,S0,0,SY+62);g.addColorStop(0,'#2a313d');g.addColorStop(1,'#39424f');c.fillStyle=g;c.fillRect(0,S0,1080,128);c.fillStyle='#737e8d';c.fillRect(0,S0-4,1080,5);c.fillRect(0,SY+60,1080,6);
 c.strokeStyle='#ffd24a88';c.lineWidth=4;c.setLineDash([28,22]);c.beginPath();c.moveTo(0,SY-22);c.lineTo(1080,SY-22);c.stroke();c.setLineDash([]);
 for(const [s,n] of J){const x=X(s);c.fillStyle='#ffffff2e';for(let k=0;k<6;k++)c.fillRect(x-20,S0+7+k*20,40,10);const lx=x-34;c.fillStyle='#6b7685';c.fillRect(lx-2,S0-62,4,62);rr(lx-9,S0-92,18,40,6,'#0c0f15');c.fillStyle='#ff3b2b';c.beginPath();c.arc(lx,S0-81,6,0,7);c.fill();glow(lx,S0-81,34,'#ff3b2b',.8);tx(n,x,SY+112,34,'#f1e7dc',800)}
 c.globalAlpha=1}
const T=(h,a)=>{if($('t').innerHTML!==h)$('t').innerHTML=h;$('t').dataset.h=h;$('t').style.opacity=a};
window.draw=t=>{c.clearRect(0,0,1080,1920);
 const A=1-ez((t-2.75)/.95);$('c').style.opacity=t<4?1-A:1;$('g').style.transform=`scale(${1+Math.min(t,4)*.045})`;$('g').style.opacity=$('gs').style.opacity=A;$('e').style.opacity=ez((t-16.5)/.6);// the chart leaves before the end card comes, so two texts never overlap
 if(t>=16)$('c').style.opacity=1-ez((t-16)/.55);
 $('f').textContent=t<8.6?(t<3.2?'כל אור הוא אוטובוס או רכבת, 15.12. ':'שתי נסיעות אמיתיות, 15.12, 17:07 ו-17:09. הבניינים להמחשה. ')+'נתונים: משרד התחבורה, Open Bus, © OpenStreetMap':(t<12.4?'ממוצע לכיוון צפון, 15:00 עד 19:00 לעומת אחרי 21:00, כולל עצירות. ':'חציון, שני הכיוונים, כולל עצירות. ')+'נתונים: משרד התחבורה, Open Bus, 15.12';
 $('f').style.opacity=Math.min(...[3.2,8.6,12.4].map(x=>ez(Math.abs(t-x)/.3)),1-ez((t-16)/.55));
 if(t<3.25)T('לאוטובוסים בדרך בגין<br>יש <em>נתיב כפול</em>.<br>אז למה הם תקועים?',1-ez((t-2.65)/.35));
 if(t>=2.75&&t<12.5){const race=1-ez((t-8.25)/.7),a=1;base(a,race);const q=cl((t-3.45)/4.3)*480;
  if(race>0){c.globalAlpha=a*race;for(const o of D.O){const s=at(o.p,q);if(s==null||s<-.12||s>1.12)continue;mini(X(s),o.d>0?SY+22:SY-44,o.d,.75)}
   const pb=x=>at(D.bus,Math.max(0,Math.min(x,480))),pt=x=>at(D.train,Math.max(0,Math.min(x,199.3)));
   const v=(pb(q+12)-pb(q-12))/24*1480*3.6;// km/h from the real positions
   train(X(cl(pt(q)))+Math.max(0,1)*40,TY,q>4&&q<199?Math.min(1,q/40):Math.max(0,1-(q-199)/30)*(q>=199));
   bus(X(cl(pb(q)))+20,SY+18,q>10&&q<478?cl((13-v)/5):0);
   const m=Math.floor(Math.min(q,480)/60+.02),fin=q>=199.3,pop=1+.1*Math.sin(Math.PI*cl((q-190)/65)),pb2=1+.06*Math.sin(Math.PI*cl((t-7.6)/.6));
   c.globalAlpha=a*race;const big=(n,x,y,sz,col,k)=>{c.save();c.translate(x,y);c.scale(k,k);c.shadowColor='#05070b';c.shadowBlur=26;tx(n,0,0,sz,col,800);c.restore()};
   big('האוטובוס: '+(m<1?'0':m)+' דקות',540,660,112,Y,pb2);
   big('הרכבת: '+Math.floor(Math.min(q,199.3)/60+.02)+' דקות',540,1492,92,fin?'#ff7a7a':'#fff',pop);c.globalAlpha=1}
  if(t>=3.25&&t<8.7)T('אותו קילומטר וחצי,<br>5 אחר הצהריים',Math.min(ez((t-3.3)/.4),1-ez((t-8.25)/.35)));
  // where the time goes
  if(t>=8.7){const k=ez((t-8.7)/.4);T('הזמן הולך לאיבוד<br><em>ליד הצמתים</em><small>כמה שניות נוספות בכל קטע, אחר הצהריים לעומת הלילה</small>',Math.min(k,1-ez((t-11.95)/.4)));const a2=1-ez((t-11.9)/.6);if(a2<1){c.save();c.globalAlpha=1-a2;c.fillStyle='#0a0d13';c.fillRect(0,0,1080,1920);c.restore()}
   D.X.forEach((v,i)=>{const g=ez((t-8.9-i*.07)/.45),x0=X((i+1)/8)+5,w=890/8-10,hh=v*5.4*g,hot=v>22;c.globalAlpha=a2;const G=c.createLinearGradient(0,SY-72-hh,0,SY-72);G.addColorStop(0,hot?'#ff8a3d':'#6d7787');G.addColorStop(1,hot?'#ffd24a':'#434c5a');rr(x0,SY-72-hh,w,hh,8,G);if(g>.6){c.globalAlpha=a2*cl((g-.6)/.4);tx('\u2066+'+Math.round(v)+'\u2069',x0+w/2,SY-88-hh,hot?44:32,hot?'#fff':'#aab4c0',800)}c.globalAlpha=1});
   c.globalAlpha=a2*ez((t-10.3)/.4);tx('הרכבת עוברת מתחת לכולם',540,TY+150,42,'#ffb0b0',800);c.globalAlpha=1;const s=cl((t-10.1)/1.7);c.globalAlpha=a2*ez((t-10.1)/.3);train(X(-.3+s*1.6),TY,1);c.globalAlpha=1}}
 // the day 
 if(t>=12.4){const a=ez((t-12.4)/.6);T('הרכבת: <i>3 דקות, כל היום</i><br>האוטובוס: <em>תלוי מתי</em>',Math.min(a,1-ez((t-16)/.55)));c.globalAlpha=a;
  const gx=h=>110+(h-6)*(880/17),gy=m=>1470-m*92;for(const m of[2,4,6,8]){c.strokeStyle='#ffffff1c';c.lineWidth=2;c.beginPath();c.moveTo(100,gy(m));c.lineTo(1000,gy(m));c.stroke();tx(''+m,72,gy(m)+12,32,'#97a2ae')}c.strokeStyle='#ffffff55';c.beginPath();c.moveTo(100,gy(0));c.lineTo(1000,gy(0));c.stroke();
  tx('דקות לאותו קילומטר וחצי',100,664,32,'#97a2ae',500,'left');
  for(const h of[6,9,12,15,18,21])tx(h+':00',gx(h),1520,32,'#97a2ae');
  const n=ez((t-12.7)/1.7)*17;for(const [k,col] of[[2,RD],[1,Y]]){c.strokeStyle=col;c.lineWidth=11;c.lineJoin=c.lineCap='round';c.beginPath();let e;for(let i=0;i<18;i++){if(i>n+1)break;let x=gx(6+i),y=gy(D.H[i][k]);if(i>n){const z=n-(i-1);if(z<=0)break;x=gx(5+i)+(gx(6+i)-gx(5+i))*z;y=gy(D.H[i-1][k])+(gy(D.H[i][k])-gy(D.H[i-1][k]))*z}c[i?'lineTo':'moveTo'](x,y);e=[x,y]}c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(e[0],e[1],12,0,7);c.fill()}
  c.globalAlpha=a*ez((t-13.9)/.3);tx('17:00, 8 דקות',gx(17)+20,gy(8.05)-34,40,'#fff',800);tx('22:00, 4.5',gx(22)-10,gy(4.55)+66,36,'#fff',800);tx('הרכבת הקלה',gx(9),gy(3.3)+62,38,RD,800);tx('האוטובוסים',gx(9),gy(6.7)-34,38,Y,800);c.globalAlpha=1}
}},D);
fs.mkdirSync(O,{recursive:true});const N=Math.round(DUR*30);let fr;if(SH.includes('/')){const [i,n]=SH.split('/').map(Number);fr=[...Array(N).keys()].filter(x=>x%n===i)}else fr=SH.split(',').map(x=>Math.round(x*30));
for(const n of fr){const t=n/30;if(t<3.8){const k=Math.min(599,Math.round((17.1+t*.7)*30)+1),u='data:image/jpeg;base64,'+fs.readFileSync(`../glow/fb1920/${String(k).padStart(4,'0')}.jpg`).toString('base64');await p.evaluate(async u=>{const g=document.getElementById('g');g.src=u;await g.decode()},u)}
await p.evaluate(t=>draw(t),t);await p.screenshot({path:`${O}/${String(n).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}await b.close()})();
