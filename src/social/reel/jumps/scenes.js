let T,F,H,c;const W=1080,RED='#e4002b',INK='#111';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=k=>1-Math.pow(1-cl(k),3),back=k=>{k=cl(k);return 1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)},mix=(a,b,k)=>a+(b-a)*k;
const rnd=s=>{s=Math.sin(s*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const RR=(x,y,w,h,r)=>{c.beginPath();c.roundRect(x,y,w,h,r)};
const EL=(x,y,a,b,r=0)=>{c.beginPath();c.ellipse(x,y,a,b,r,0,7)};
function hx(s,x,y,font,col,al,dir){c.font=font;c.textAlign=al;c.direction=dir;c.lineJoin='round';c.lineWidth=26;c.strokeStyle='#fff';c.strokeText(s,x,y);c.fillStyle=col;c.fillText(s,x,y)}
function tx(s,x,y,font,col,al='center',dir='rtl'){c.font=font;c.fillStyle=col;c.textAlign=al;c.direction=dir;c.fillText(s,x,y)}
const NAMES={
 agam:{n:'אגם',y:[2002,2004],v:[21,824],q:'מה קרה?',o:['שחקנית בטלנובלה','זמרת בפסטיגל','מלכת יופי'],r:0},
 eliran:{n:'אלירן',y:[1983,1984],v:[169,706],q:'מי אחראי?',o:['כדורסלן במכבי תל אביב','זמר ששר על הבן שלו','גיבור של סדרת טלוויזיה'],r:1},
 noam:{n:'נועם',y:[2007,2008],v:[1273,2240],q:'מה קרה?',o:['זמר מ״כוכב נולד״','שחקן בנבחרת הכדורגל','מתמודד ב״הישרדות״'],r:2},
 maya:{n:'מאיה',y:[1970,1973],v:[154,809],q:'מי אחראי?'}};
const SKIN=['#f6d3b8','#e9b993','#c98f64','#a56c45'],HAIR=['#3b2618','#1d1512','#7a4a24','#c98a3a'];
let SP=[],HEAP=[];const PERM=Array.from({length:30},(_,r)=>Array.from({length:43},(_,i)=>i).sort((a,b)=>rnd(a+r*97)-rnd(b+r*97)));
// a swaddled baby, drawn around 0,0 in a 100 unit box
function baby(g,skin,hair,bl,bl2,mood){const e=(x,y,a,b,r=0)=>{g.beginPath();g.ellipse(x,y,a,b,r,0,7)};
 g.fillStyle='rgba(0,0,0,.16)';e(2,44,36,9);g.fill();
 g.fillStyle=bl;g.beginPath();g.moveTo(-30,2);g.bezierCurveTo(-46,34,-22,48,0,48);g.bezierCurveTo(22,48,46,34,30,2);g.closePath();g.fill();
 g.fillStyle=skin;e(-28,-15,6,8);g.fill();e(28,-15,6,8);g.fill();e(0,-17,28,28);g.fill();
 g.fillStyle=bl;g.beginPath();g.moveTo(-33,4);g.quadraticCurveTo(0,24,33,4);g.quadraticCurveTo(36,20,26,26);g.quadraticCurveTo(0,36,-26,26);g.quadraticCurveTo(-36,20,-33,4);g.fill();
 g.strokeStyle=bl2;g.lineWidth=4;g.beginPath();g.moveTo(-31,9);g.quadraticCurveTo(6,22,22,42);g.stroke();
 g.fillStyle='rgba(235,90,90,.35)';e(-16,-8,6,4);g.fill();e(16,-8,6,4);g.fill();
 g.strokeStyle=hair;g.lineWidth=4;g.lineCap='round';g.beginPath();g.moveTo(-8,-41);g.quadraticCurveTo(-2,-50,6,-42);g.moveTo(2,-42);g.quadraticCurveTo(10,-48,12,-38);g.stroke();
 g.fillStyle='rgba(235,90,90,.35)';e(-15,-6,6,4);g.fill();e(15,-6,6,4);g.fill();
 g.strokeStyle='#2a1a14';g.lineWidth=3.2;
 if(mood===0){g.fillStyle='#2a1a14';e(-10,-15,3.4,4);g.fill();e(10,-15,3.4,4);g.fill();g.beginPath();g.arc(0,-7,6,.3,2.84);g.stroke()}
 else if(mood===1){for(const x of[-10,10]){g.beginPath();g.arc(x,-16,5,.2,2.94);g.stroke()}g.fillStyle='#7ab8c9';e(0,-4,6,5);g.fill();g.strokeStyle='#fff';g.lineWidth=2;g.beginPath();g.arc(0,-4,2.4,0,7);g.stroke()}
 else{for(const x of[-10,10]){g.beginPath();g.moveTo(x-5,-17);g.lineTo(x+5,-14*1);g.stroke()}g.fillStyle='#8d2430';e(0,-4,6,6);g.fill()}
}
const sprite=(s,sk,ha,b1,b2,m)=>{const k=document.createElement('canvas');k.width=k.height=s;const g=k.getContext('2d');g.translate(s/2,s/2);g.scale(s/104,s/104);baby(g,sk,ha,b1,b2,m);return k};
function init(t,f){T=t;F=f;H=F?1350:1920;c=document.getElementById('c').getContext('2d');c.imageSmoothingQuality='high';
 // sizes 160/64/32 so small babies stay crisp. set 0 ink blankets (first year), set 1 red blankets (the jump)
 for(const [b1,b2] of [['#8fa3b8','#6d8299'],[RED,'#a8001f']]){const set=[];for(let i=0;i<12;i++)set.push([200,72,34].map(s=>sprite(s,SKIN[i%4],HAIR[(i*3+1)%4],b1,b2,[0,1,0,0,2,1][i%6])));SP.push(set)}
 // heap order: hex cells sorted from the middle of the floor outwards
 const q=[];for(let r=0;r<80;r++)for(let x=-70;x<=70;x++)q.push([x+(r%2)/2,r*.86]);
 HEAP=q.map((p,i)=>({x:p[0]+(rnd(i)-.5)*.3,y:p[1]+(rnd(i+9e3)-.5)*.22,r:(rnd(i+5e3)-.5)*.7,k:Math.floor(rnd(i+7e3)*12),d:Math.hypot(p[0],p[1]*(F?1.35:.98))+rnd(i+3e3)*.5})).sort((a,b)=>a.d-b.d).slice(0,2400)}
const L=()=>F?{top:40,name:262,ns:200,num:318,cap:590,m0:720,base:1322}:{top:150,name:500,ns:270,num:580,cap:950,m0:1120,base:1850};
function heap(n0,n,u,base,t,al=1){// n babies on the floor; the last ones are still falling
 if(n<=0)return;const l=L(),ry=(base-l.m0),ratio=F?1.35:.98,A=n+10;const cell=Math.min(F?104:138,Math.sqrt(Math.PI/2/A)*1/(1/Math.min(W*.485,ry*ratio)));
 const S=cell*1.36,li=S>74?0:S>36?1:2;c.save();c.globalAlpha=al;const m=Math.ceil(n);
 for(let i=m-1;i>=0;i--){const h=HEAP[i],age=(n-i)/Math.max(1,u);let x=W/2+h.x*cell,y=base-S*.42-h.y*cell,rot=h.r;
  if(age<1&&i>=n0){const k=age;y-=(1-k*k)*((F?620:900)*(.75+.8*rnd(i+11)));x+=(1-k)*(rnd(i+12)-.5)*160;rot+=(1-k)*3}else if(i<n0&&t<.5){const k=back((t-(i%21)*.012)/.3);if(k<=0)continue;c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);c.drawImage(SP[0][h.k][li],-S/2,-S/2,S,S);c.restore();continue}
  else rot+=Math.sin(t*3+i)*.05;
  c.save();c.translate(x,y);c.rotate(rot);c.drawImage(SP[i<n0?0:1][h.k][li],-S/2,-S/2,S,S);c.restore()}
 c.restore()}
function header(col=INK,sub='#6f6f6f'){const l=L();c.fillStyle=col;c.fillRect(64,l.top,W-128,12);tx('מה הקפיץ את השם?',W-64,l.top+56,'800 34px AS',col,'right');tx('כל תינוק בציור הוא תינוק אחד. נתונים: הלמ״ס, שמות יהודים',64,l.top+54,'600 27px AS',sub,'left')}
const num=v=>Math.round(v).toLocaleString('en-US');
function count(id,t){const N=NAMES[id],s=T[id],l=L(),u=t-s.a,g=t-s.grow,Q=t-s.q;
 c.fillStyle='#fff';c.fillRect(0,0,W,H);c.fillStyle='#f3efe9';c.fillRect(0,l.base-26,W,H-l.base+26);
 const d=Math.min(2.0,s.q-s.grow-.15),k=cl(g/d),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,n=g>0?mix(N.v[0],N.v[1],e):N.v[0];
 const dim=N.o?mix(1,.16,cl(Q/.3)):1,rate=(N.v[1]-N.v[0])/d;
 heap(N.v[0],n,g>0&&g<d+.6?Math.max(1,rate*.42*(k<1?1:cl(1-(g-d)/.6))):0.001,l.base,u,dim);
 header();
 const z=back(u/.35);c.save();c.translate(W-64,l.name);c.scale(z,z);hx(N.n,0,0,`900 ${l.ns}px FR`,INK,'right','rtl');c.restore();
 // numbers: earlier year on the right, later on the left
 const big=(F?132:176)*(N.v[1]>999?.82:1),ys=F?46:56,X1=W-64,X2=F?470:470;
 c.globalAlpha=cl((u-.15)/.25);hx(String(N.y[0]),X1,l.num+ys,`800 ${ys}px AS`,'#6f6f6f','right','ltr');hx(num(N.v[0]),X1,l.num+ys+big*.92,`900 ${big}px FR`,INK,'right','ltr');
 if(g>-.1){c.globalAlpha=cl((g+.1)/.2);const pop=1+.08*Math.sin(cl((g-d)/.3)*Math.PI);c.save();c.translate(X2,l.num+ys+big*.92);hx(String(N.y[1]),0,-big*.92,`800 ${ys}px AS`,RED,'right','ltr');c.scale(pop*1.12,pop*1.12);hx(num(n),0,0,`900 ${big}px FR`,RED,'right','ltr');c.restore()}
 c.globalAlpha=1;
 if(Q>0){const R=F?74:98,cx=64+R,cy=l.name-l.ns*.34;
  if(N.o){const end=s.ans,wait=end-s.q,rev=t>end-.45;
   N.o.forEach((o,i)=>{const kk=ease((Q-.1-i*.12)/.3);if(kk<=0)return;const h=F?112:128,gap=F?24:30,y=l.m0+(F?20:40)+i*(h+gap),x=64+(1-kk)*-W,on=rev&&i===N.r,off=rev&&i!==N.r;c.save();c.globalAlpha=off?.3:1;const s2=on?1.03:1;c.translate(W/2+x-64,y+h/2);c.scale(s2,s2);c.fillStyle=on?RED:'#fff';c.strokeStyle=on?RED:INK;c.lineWidth=6;RR(-(W-128)/2,-h/2,W-128,h,10);c.fill();c.stroke();tx(o,(W-128)/2-40,(F?20:22),`800 ${F?58:64}px AS`,on?'#fff':INK,'right');c.restore()});
   const w0=s.q+1,left=cl((end-.45-t)/(end-.45-w0));c.lineWidth=16;c.strokeStyle='#e4e4e4';EL(cx,cy,R,R);c.stroke();c.strokeStyle=RED;c.beginPath();c.arc(cx,cy,R,-Math.PI/2,-Math.PI/2+Math.PI*2*(t<w0?1:left));c.stroke();
   tx('?',cx,cy+R*.5,`900 ${R*1.5}px FR`,RED)}
  else{const p=1+.08*Math.sin(Q*7);c.save();c.translate(cx+(F?20:10),cy+R*(F?1.15:.75));c.scale(p,p);tx('?',0,0,`900 ${R*(F?2.6:3)}px FR`,RED);c.restore()}}
}
// ---------- the soap: a 2003 living room, babies watching TV
function soap(t){const s=T.agam,u=t-s.ans,g=c;const top=F?0:0;
 let gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#f2b8a0');gr.addColorStop(1,'#e58f7c');g.fillStyle=gr;g.fillRect(0,0,W,H);
 g.fillStyle='rgba(255,255,255,.13)';for(let x=0;x<W;x+=108)g.fillRect(x,0,54,H);
 const fl=F?1010:1400;g.fillStyle='#7b4a34';g.fillRect(0,fl,W,H-fl);g.fillStyle='#8d5940';for(let i=0;i<9;i++)g.fillRect(i*140-(i%2)*30,fl,130,H-fl);
 g.fillStyle='#5f3626';g.fillRect(0,fl-16,W,16);
 // picture frame and lamp
 g.fillStyle='#5b3a6b';g.beginPath();g.moveTo(870,F?250:470);g.lineTo(1010,F?250:470);g.lineTo(1050,F?390:610);g.lineTo(830,F?390:610);g.fill();g.fillStyle='#3b2618';g.fillRect(932,F?390:610,14,fl-(F?390:610));
 g.fillStyle='rgba(255,236,170,.28)';g.beginPath();g.moveTo(830,F?390:610);g.lineTo(1050,F?390:610);g.lineTo(1180,fl);g.lineTo(700,fl);g.fill();
 // rug
 g.fillStyle='#c9354f';EL(W/2,fl+(F?150:230),470,F?110:150);g.fill();g.strokeStyle='#f7d9b0';g.lineWidth=8;EL(W/2,fl+(F?150:230),430,F?92:128);g.stroke();
 // stand + tv
 const x=150,w=780,y=F?330:560,h=F?590:640;g.fillStyle='#4a2d20';RR(110,y+h-6,860,fl-y-h+30,8);g.fill();g.fillStyle='#38211a';g.fillRect(140,y+h+22,380,Math.max(10,fl-y-h-30));g.fillRect(560,y+h+22,380,Math.max(10,fl-y-h-30));
 g.fillStyle='#b9bec6';RR(x,y,w,h,40);g.fill();g.fillStyle='#8f959f';RR(x,y+h-62,w,62,[0,0,40,40]);g.fill();g.fillStyle='#2b2f36';for(let i=0;i<5;i++){EL(x+560+i*36,y+h-31,10,10);g.fill()}g.fillStyle='#e33';EL(x+60,y+h-31,8,8);g.fill();
 g.strokeStyle='#777d87';g.lineWidth=8;g.beginPath();g.moveTo(W/2-10,y);g.lineTo(W/2-150,y-120);g.moveTo(W/2+10,y);g.lineTo(W/2+150,y-140);g.stroke();
 const sx=x+44,sy=y+40,sw=w-88,sh=h-130;g.save();RR(sx,sy,sw,sh,46);g.clip();g.fillStyle='#0d0d12';g.fillRect(sx,sy,sw,sh);
 const on=ease((u-.05)/.28);if(on>0){g.save();g.translate(sx+sw/2,sy+sh/2);g.scale(1,Math.max(.012,on));g.translate(-sw/2,-sh/2);
  gr=g.createLinearGradient(0,0,0,sh);gr.addColorStop(0,'#ff9ec4');gr.addColorStop(.6,'#ffd3a6');gr.addColorStop(1,'#ff8fa8');g.fillStyle=gr;g.fillRect(0,0,sw,sh);
  // a street corner
  g.fillStyle='#fff3dd';g.fillRect(0,sh*.36,sw*.4,sh);g.fillStyle='#ffe1bd';g.beginPath();g.moveTo(sw*.4,sh*.36);g.lineTo(sw*.56,sh*.46);g.lineTo(sw*.56,sh);g.lineTo(sw*.4,sh);g.fill();
  g.fillStyle='#7fb7c9';for(let a=0;a<3;a++)for(let b=0;b<2;b++)g.fillRect(28+a*84,sh*.44+b*110,48,64);
  g.fillStyle='#6d4b62';g.fillRect(0,sh*.88,sw,sh);
  // two heads about to meet round the corner
  const st=cl((u-.3)/1.8),man=(px,hair,sh1,dir)=>{g.fillStyle=sh1;RR(px-46,sh*.68,92,140,34);g.fill();g.fillStyle='#e9b993';EL(px,sh*.58,36,42);g.fill();g.fillStyle=hair;g.beginPath();g.arc(px,sh*.56,42,Math.PI,0);g.fill();if(dir){RR(px-46,sh*.55,22,110,10);g.fill();RR(px+24,sh*.55,22,110,10);g.fill()}g.fillStyle='#2a1a14';EL(px-12,sh*.59,4,5);g.fill();EL(px+12,sh*.59,4,5);g.fill();g.strokeStyle='#2a1a14';g.lineWidth=4;g.beginPath();g.arc(px,sh*.62,11,.3,2.84);g.stroke()};
  man(mix(sw*.95,sw*.76,ease(st)),'#5a2e18','#e4336c',1);man(mix(sw*.2,sw*.5,ease(st)),'#20160f','#2b6f9c',0);
  for(let i=0;i<9;i++){const k=((u*.45+rnd(i))%1),hx=sw*(.2+.7*rnd(i+20)),hy=sh*(1-k)*.9,z=16+18*rnd(i+40);g.fillStyle=`rgba(228,0,43,${.75*(1-k)})`;g.beginPath();g.moveTo(hx,hy+z*.8);g.bezierCurveTo(hx-z*1.5,hy-z*.3,hx-z*.6,hy-z*1.2,hx,hy-z*.4);g.bezierCurveTo(hx+z*.6,hy-z*1.2,hx+z*1.5,hy-z*.3,hx,hy+z*.8);g.fill()}
  const lz=back((u-.35)/.4);g.save();g.translate(sw/2,sh*.2);g.scale(lz,lz);g.lineJoin='round';g.font='900 84px RB';g.textAlign='center';g.direction='rtl';g.lineWidth=18;g.strokeStyle='#fff';g.strokeText('אהבה מעבר לפינה',0,24);g.fillStyle='#d1125a';g.fillText('אהבה מעבר לפינה',0,24);g.restore();
  g.restore();g.fillStyle='rgba(0,0,0,.07)';for(let i=0;i<sh;i+=7)g.fillRect(sx,sy+i,sw,3);g.fillStyle='rgba(255,255,255,.14)';g.beginPath();g.moveTo(sx,sy);g.lineTo(sx+sw*.34,sy);g.lineTo(sx+sw*.1,sy+sh);g.lineTo(sx,sy+sh);g.fill()}
 g.restore();
 tx('יולי 2003',W/2,y+h-20,'800 34px AS','#2b2f36');
 // babies in front of the set, seen from behind
 const rows=F?[[7,1150,120],[6,1290,160]]:[[8,1560,118],[6,1710,160],[5,1900,210]];rows.forEach(([n,by,z],r)=>{for(let i=0;i<n;i++){const k=back((u-.5-r*.18-i*.05)/.3);if(k<=0)continue;const bx=(i+.5)*W/n+(rnd(i+r*9)-.5)*24,bob=Math.sin(u*6+i*1.7+r)*5;g.save();g.translate(bx,by+bob);g.scale(k*z/100,k*z/100);g.fillStyle=(i+r)%3?RED:'#f7f2ea';RR(-42,0,84,90,34);g.fill();const sk=SKIN[(i*3+r)%4];g.fillStyle=sk;EL(-37,-22,9,11);g.fill();EL(37,-22,9,11);g.fill();EL(0,-24,37,36);g.fill();g.fillStyle=HAIR[(i+r*2)%4];g.beginPath();g.arc(0,-30,35,Math.PI*1.02,-.06);g.quadraticCurveTo(0,-6,-34,-28);g.fill();g.restore()}});
}
// ---------- the song: record player, then a nursery full of Elirans
function song(t){const s=T.eliran,u=t-s.ans,v=t-s.all,g=c;
 if(v<0){let gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#f4a63a');gr.addColorStop(1,'#d9622b');g.fillStyle=gr;g.fillRect(0,0,W,H);
  const cx=W/2,cy=F?640:880;g.save();g.translate(cx,cy);g.rotate(u*.12);for(let i=0;i<24;i++){g.fillStyle=i%2?'rgba(255,220,130,.35)':'rgba(180,60,20,.16)';g.beginPath();g.moveTo(0,0);g.arc(0,0,1500,i*Math.PI/12,(i+1)*Math.PI/12);g.fill()}g.restore();
  const y0=F?330:520,hh=F?700:760;g.fillStyle='rgba(60,20,5,.3)';RR(84,y0+26,W-150,hh,34);g.fill();g.fillStyle='#7a3f1d';RR(70,y0,W-140,hh,34);g.fill();g.fillStyle='#8f4e27';RR(96,y0+26,W-192,hh-52,22);g.fill();
  const rx=440,ry=y0+hh/2,R=F?300:316;g.fillStyle='#c9ccd1';EL(rx,ry,R+18,R+18);g.fill();g.fillStyle='#141414';EL(rx,ry,R,R);g.fill();g.save();g.translate(rx,ry);for(let r=R-14;r>120;r-=9){g.strokeStyle='rgba(255,255,255,.075)';g.lineWidth=2;EL(0,0,r,r);g.stroke()}
  g.fillStyle='rgba(255,255,255,.12)';for(const a of[.5,.5+Math.PI]){g.beginPath();g.moveTo(0,0);g.arc(0,0,R-6,a,a+.42);g.fill()}
  g.rotate(u*2.6);g.fillStyle='#ffd45c';EL(0,0,122,122);g.fill();g.strokeStyle=RED;g.lineWidth=9;EL(0,0,108,108);g.stroke();tx('אלירן',0,-22,'900 66px FR',RED);tx('שימי תבורי',0,46,'800 30px AS',INK);tx('1984',0,82,'800 28px AS',INK);g.fillStyle='#8f4e27';EL(0,8,9,9);g.fill();g.restore();
  // arm
  const ax=905,ay=y0+120,an=mix(-.35,.0,ease(u/.5));g.fillStyle='#d9dce0';EL(ax,ay,54,54);g.fill();g.fillStyle='#8f959f';EL(ax,ay,28,28);g.fill();g.save();g.translate(ax,ay);g.rotate(an+Math.sin(u*5)*.006);g.strokeStyle='#eceef0';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(-20,hh*.42);g.lineTo(-190,hh*.58);g.stroke();g.fillStyle='#222';g.save();g.translate(-200,hh*.59);g.rotate(1);RR(-22,-26,44,70,8);g.fill();g.restore();g.restore();
  for(const [a,b] of [[880,y0+hh-150],[880,y0+hh-80]]){g.fillStyle='#d9dce0';EL(a,b,24,24);g.fill();g.fillStyle='#8f959f';g.fillRect(a-3,b-22,6,20)}
  for(let i=0;i<9;i++){const k=(u*.42+i/9)%1,nx=rx+(rnd(i)-.5)*700+Math.sin(k*8+i)*40,ny=ry-120-k*(F?620:860);g.globalAlpha=Math.sin(k*Math.PI);tx(i%2?'♪':'♫',nx,ny,`800 ${90+50*rnd(i+5)}px "DejaVu Sans"`,i%3?'#fff':RED)}g.globalAlpha=1;
  // father and baby on the rim when he sings about his son
  const k=back((t-s.song)/.4);if(k>0){const bx=250,by=y0+hh+(F?110:170);g.save();g.translate(W/2,by);g.scale(k,k);singer(g,u);g.restore()}
  {const ty=y0+hh+(F?265:440);g.fillStyle='#6b3416';g.fillRect(0,ty,W,H-ty);g.fillStyle='#8f4e27';g.fillRect(0,ty,W,22);g.strokeStyle='rgba(0,0,0,.16)';g.lineWidth=4;for(let i=1;i<5;i++){g.beginPath();g.moveTo(0,ty+22+i*70);g.lineTo(W,ty+22+i*70);g.stroke()}}
 }else{const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#bfe3ea');gr.addColorStop(1,'#8fc6d3');g.fillStyle=gr;g.fillRect(0,0,W,H);g.fillStyle='rgba(255,255,255,.4)';for(let i=0;i<60;i++){EL(rnd(i)*W,rnd(i+70)*H,7,7);g.fill()}
  const rows=F?4:5,cols=3,cw=330,ch=F?270:290,y0=F?240:470;for(let r=0;r<rows;r++)for(let q=0;q<cols;q++){const i=r*cols+q,k=back((v-.04-i*.055)/.28);if(k<=0)continue;const x=W/2+(1-q)*cw,y=y0+r*ch+(F?70:80);g.save();g.translate(x,y);g.scale(k,k);crib(g,i,t);g.restore()}
 }}
function singer(g,u){g.save();g.scale(F?1.25:1.65,F?1.25:1.65);const sw=Math.sin(u*5)*.05;g.rotate(sw);
 g.fillStyle='#fff';RR(-78,40,156,170,40);g.fill();g.fillStyle='#ece6da';g.beginPath();g.moveTo(-22,42);g.lineTo(0,120);g.lineTo(22,42);g.fill();g.fillStyle='#d9a77c';g.beginPath();g.moveTo(-18,38);g.lineTo(0,100);g.lineTo(18,38);g.fill();g.fillStyle='#e0b040';g.lineWidth=5;g.strokeStyle='#e0b040';g.beginPath();g.arc(0,48,24,.3,2.84);g.stroke();
 g.fillStyle='#d9a77c';EL(0,-6,46,52);g.fill();g.fillStyle='#17110d';EL(0,-44,60,34);g.fill();EL(-46,-20,20,36);g.fill();EL(46,-20,20,36);g.fill();g.fillStyle='#17110d';RR(-24,14,48,10,5);g.fill();EL(-16,-8,5,6);g.fill();EL(16,-8,5,6);g.fill();g.fillStyle='#7a2430';EL(0,34,12,8+4*Math.abs(Math.sin(u*9)));g.fill();
 g.strokeStyle='#d9a77c';g.lineWidth=26;g.lineCap='round';g.beginPath();g.moveTo(-66,90);g.lineTo(-96,60);g.lineTo(-48,46);g.stroke();g.fillStyle='#222';g.save();g.translate(-38,40);g.rotate(-.5);RR(-9,0,18,60,6);g.fill();g.fillStyle='#9aa';EL(0,-4,17,17);g.fill();g.restore();
 g.save();g.translate(104,96);g.rotate(-.3+sw*2);g.drawImage(SP[1][0][0],-75,-75,150,150);g.restore();g.strokeStyle='#fff';g.lineWidth=30;g.beginPath();g.moveTo(66,80);g.quadraticCurveTo(80,170,128,150);g.stroke();g.restore()}
function crib(g,i,t){g.fillStyle='rgba(20,60,70,.18)';EL(0,122,140,14);g.fill();g.fillStyle='#fff';RR(-130,-20,260,130,14);g.fill();g.save();g.beginPath();g.rect(-126,-140,252,170);g.clip();g.rotate(Math.sin(t*3+i*1.3)*.05);g.drawImage(SP[1][(i*5+2)%12][0],-88,-96,176,176);g.restore();g.fillStyle='#e9dcc6';RR(-136,8,272,20,10);g.fill();g.fillStyle='#d8c6a8';for(let k=0;k<7;k++)g.fillRect(-122+k*39,28,12,76);RR(-136,98,272,20,10);g.fill();g.fillStyle='#c9b592';g.fillRect(-140,-60,16,186);g.fillRect(124,-60,16,186);
 g.fillStyle='#fff';g.strokeStyle=RED;g.lineWidth=5;RR(-84,38,168,60,8);g.fill();g.stroke();tx('אלירן',0,84,'900 50px FR',INK)}
// ---------- the island, and the beach at home filling with Noams
function island(t){const s=T.noam,u=t-s.ans,v=t-s.land,g=c;const hz=F?520:850;
 let gr=g.createLinearGradient(0,0,0,hz);gr.addColorStop(0,'#2f9fd0');gr.addColorStop(1,'#c9eef2');g.fillStyle=gr;g.fillRect(0,0,W,hz);g.fillStyle='#fff2b0';EL(200,F?230:380,86,86);g.fill();g.fillStyle='rgba(255,242,176,.35)';EL(200,F?230:380,120+6*Math.sin(u*3),120+6*Math.sin(u*3));g.fill();
 g.fillStyle='rgba(255,255,255,.9)';for(const [x,y,z] of [[820,.42,1],[470,.3,.7]]){const X=(x+u*14)%1300-80,Y=hz*y;for(const [a,b,r] of [[-60,8,40],[0,-10,56],[62,8,42]]){EL(X+a*z,Y+b*z,r*z*1.2,r*z*.75);g.fill()}}
 gr=g.createLinearGradient(0,hz,0,H);gr.addColorStop(0,'#1c8fb5');gr.addColorStop(1,'#2bc0c4');g.fillStyle=gr;g.fillRect(0,hz,W,H);
 g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=5;g.lineCap='round';for(let i=0;i<46;i++){const y=hz+30+rnd(i)*(H-hz),x=(rnd(i+50)*1300+u*22*(1+rnd(i)))%1300-100;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+22,y-9,x+46,y);g.stroke()}
 // island
 const ix=W/2+30,iy=hz+(F?70:150);g.save();g.translate(ix,iy);g.scale(F?.92:1.42,F?.92:1.42);g.fillStyle='rgba(255,255,255,.55)';EL(0,34,340+8*Math.sin(u*3),70);g.fill();g.fillStyle='#f0cf8c';EL(0,14,310,72);g.fill();g.fillStyle='#e2b86b';EL(0,44,280,36);g.fill();g.fillStyle='#f0cf8c';EL(0,8,300,62);g.fill();
 // palm
 g.strokeStyle='#8a5a34';g.lineWidth=34;g.lineCap='round';g.beginPath();g.moveTo(130,0);g.quadraticCurveTo(170,-190,90,-350);g.stroke();g.strokeStyle='#6f4526';g.lineWidth=5;for(let i=1;i<8;i++){const k=i/8,px=(1-k)*(1-k)*130+2*k*(1-k)*170+k*k*90,py=-2*k*(1-k)*190-k*k*350;g.beginPath();g.moveTo(px-17,py);g.lineTo(px+17,py-6);g.stroke()}
 for(let i=0;i<8;i++){const a=-Math.PI+i*Math.PI/6.2+Math.sin(u*2+i)*.05-.1;g.save();g.translate(90,-352);g.rotate(a);g.fillStyle=i%2?'#2e8b4a':'#3aa65a';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(110,-60,220,30);g.quadraticCurveTo(110,-10,0,16);g.fill();g.restore()}g.fillStyle='#6b4423';EL(74,-330,20,20);g.fill();EL(108,-326,20,20);g.fill();
 // castaway
 const k=back((u-.15)/.35);g.save();g.translate(-90,-4);g.scale(k*1.2,k*1.2);
 g.strokeStyle='#c98f64';g.lineWidth=26;g.beginPath();g.moveTo(-10,-10);g.lineTo(50,-34);g.lineTo(78,6);g.stroke();g.fillStyle='#2b6f9c';RR(-42,-46,72,50,18);g.fill();g.fillStyle='#c98f64';RR(-36,-122,62,92,24);g.fill();
 g.strokeStyle='#c98f64';g.lineWidth=20;g.beginPath();g.moveTo(18,-104);g.lineTo(52,-70);g.lineTo(26,-140+4*Math.sin(u*4));g.stroke();g.beginPath();g.moveTo(-28,-104);g.lineTo(-66,-130);g.stroke();
 g.fillStyle='#d9a77c';EL(-6,-158,36,38);g.fill();g.fillStyle='#3b2618';EL(-6,-184,42,22);g.fill();EL(-40,-162,12,26);g.fill();g.beginPath();g.arc(-6,-148,32,.15,2.99);g.fill();g.fillStyle='#d9a77c';EL(-6,-150,20,14);g.fill();g.fillStyle='#2a1a14';EL(-16,-162,4,5);g.fill();EL(6,-162,4,5);g.fill();g.fillStyle='#7a2430';EL(-6,-140,8,5);g.fill();g.fillStyle=RED;RR(-46,-186,80,14,6);g.fill();
 // torch
 g.strokeStyle='#6f4526';g.lineWidth=12;g.beginPath();g.moveTo(-66,10);g.lineTo(-68,-190);g.stroke();for(const [z,co] of [[1,'#ff7a1a'],[.6,'#ffd45c']]){const fl=1+.12*Math.sin(u*17+z);g.fillStyle=co;g.beginPath();g.moveTo(-68-22*z,-190);g.quadraticCurveTo(-68-26*z,-226*fl,-68+6*Math.sin(u*9),-190-72*z*fl);g.quadraticCurveTo(-68+28*z,-222,-68+22*z,-190);g.fill()}
 g.restore();
 // sign
 const q=back((u-.35)/.35);g.save();g.translate(-215,6);g.scale(q,q);g.fillStyle='#8a5a34';g.fillRect(-7,-90,14,96);g.fillStyle='#c98f4f';RR(-92,-140,184,66,8);g.fill();g.strokeStyle='#6f4526';g.lineWidth=5;g.stroke();tx('נועם טור',0,-92,'900 42px FR','#3b2618');g.restore();g.restore();
 if(v<.2){const fx=W/2+Math.cos(u*1.3+2.6)*430,fy=(F?760:1290)+Math.sin(u*1.3+2.6)*60,d=Math.sin(u*1.3+2.6)>0?-1:1;g.save();g.translate(fx,fy);g.scale(d*(F?.9:1.3),F?.9:1.3);g.fillStyle='#4d6472';g.beginPath();g.moveTo(-46,0);g.quadraticCurveTo(-4,-20,14,-78);g.quadraticCurveTo(44,-34,40,0);g.fill();g.fillStyle='rgba(255,255,255,.7)';EL(0,3,66,9);g.fill();g.restore()}
 // home beach
 const by=F?930:1400,r=ease((v+.25)/.35);if(r>0){const dy=(1-r)*(H-by+60);g.save();g.translate(0,dy);g.fillStyle='#fff';g.beginPath();g.moveTo(0,by);for(let x=0;x<=W;x+=20)g.lineTo(x,by+Math.sin(x/90+u*2)*10-6);g.lineTo(W,H);g.lineTo(0,H);g.fill();g.fillStyle='#f3d9a4';g.beginPath();g.moveTo(0,by+20);for(let x=0;x<=W;x+=20)g.lineTo(x,by+20+Math.sin(x/90+u*2)*10);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  const n=967*ease(v/1.5),cols=43,cw=W/cols;for(let i=0;i<n;i++){const ro=Math.floor(i/cols),co=PERM[ro][i%cols],age=(n-i)/90,S=cw*1.75,yy=by+58+ro*((H-by-60)/22.6),k=age<1?age*age:1;g.drawImage(SP[1][Math.floor(rnd(i)*12)][1],(co+.5+(rnd(i+90)-.5)*.5)*cw-S/2,yy-S/2-(1-k)*(500+500*rnd(i+33)),S,S)}
  g.restore();
  if(v>.1){const n2=967*ease(v/1.5);tag('+'+num(n2),W/2,by-(F?6:30),1+.05*Math.sin(cl((v-1.5)/.3)*Math.PI))}}
}
function tag(s,x,y,k){const g=c;g.save();g.translate(x,y);g.scale(k,k);g.font=`900 ${F?120:150}px FR`;const w=g.measureText('+967').width+70,h=F?136:168;g.fillStyle=RED;RR(-w/2,-h/2,w,h,12);g.fill();tx(s,0,F?42:52,`900 ${F?120:150}px FR`,'#fff','center','ltr');g.restore()}
// ---------- captions
function cap(t){const q=T.sc.find(q=>t>=q[0]&&t<q[1]);if(!q)return;const l=L(),lines=q[2].split('<br>'),fs=F?56:64,lh=fs*1.36;const colour=t>=T.agam.ans&&t<T.agam.out||t>=T.eliran.ans&&t<T.eliran.out||t>=T.noam.ans&&t<T.noam.out;
 let y=colour?(F?70:270):l.cap-(lines.length-1)*lh/2-(F?6:0);
 for(const s of lines){c.font=`800 ${fs}px AS`;const plain=s.replace(/\*/g,''),w=c.measureText(plain).width;c.fillStyle=INK;c.fillRect(W/2-w/2-30,y-fs*.15,w+60,lh+1);let x=W/2+w/2;s.split('*').forEach((p,i)=>{if(!p)return;tx(p,x,y+fs*.86,`800 ${fs}px AS`,i%2?'#ff5c78':'#fff','right');x-=c.measureText(p).width});y+=lh}}
function end(t){const u=t-T.end,g=c;g.fillStyle='#fff';g.fillRect(0,0,W,H);const l=L();
 const y=F?430:640;const z=back(u/.35);g.save();g.translate(W/2,y);g.scale(z,z);tx('מה קרה',0,0,'900 230px FR',INK);tx('באותה שנה?',0,210,'900 190px FR',INK);g.restore();
 tx('63 שמות. כמה תנחשו?',W/2,y+350,'800 72px AS',RED);const w=720;g.fillStyle=RED;RR(W/2-w/2,y+420,w,110,10);g.fill();tx('yonatanback.com/jumps',W/2,y+492,'800 58px AS','#fff','center','ltr');
 const n=F?9:9;for(let i=0;i<n;i++){const S=170,h=Math.abs(Math.sin(u*4+i*.8))*46;g.drawImage(SP[i%2][(i*5+1)%12][0],(i+.5)*W/n-S/2,H-(F?170:480)-h,S,S)}}
window.draw=t=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
 if(t>=T.end)return end(t);
 for(const id of['agam','eliran','noam','maya']){const s=T[id];if(t<s.out){if(s.ans&&t>=s.ans)({agam:soap,eliran:song,noam:island})[id](t);else count(id,t);break}}
 cap(t)};
