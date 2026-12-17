// engine.js: the people model. Real inputs come from DATA (see README); every schedule here is hand-set.
function mul(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const R0=mul(20261213);
const N=(r,m,s)=>{const u=1-r(),v=r();return m+s*Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
const pick=(r,a)=>a[Math.floor(r()*a.length)];
const PER=250;
const G=[{n:'0-14'},{n:'15-24'},{n:'25-34'},{n:'35-44'},{n:'45-64'},{n:'65+'}];
// ---- geometry ----
const inPoly=(p,r)=>{let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){const a=r[i],b=r[j];if((a[1]>p[1])!==(b[1]>p[1])&&p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
const bbox=r=>{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;r.forEach(p=>{x0=Math.min(x0,p[0]);y0=Math.min(y0,p[1]);x1=Math.max(x1,p[0]);y1=Math.max(y1,p[1])});return[x0,y0,x1,y1]};
function randIn(r,rings,w){let k=0,u=r(),acc=0;for(;k<w.length-1;k++){acc+=w[k];if(u<acc)break}const ring=rings[k],b=bbox(ring);for(let t=0;t<200;t++){const p=[b[0]+r()*(b[2]-b[0]),b[1]+r()*(b[3]-b[1])];if(inPoly(p,ring))return p}return ring[0]}
const cen=r=>{const b=bbox(r);return[(b[0]+b[2])/2,(b[1]+b[3])/2]};
const d2=(a,b)=>(a[0]-b[0])**2+(a[1]-b[1])**2;
const nearest=(p,list)=>{let best=list[0],d=1e18;for(const q of list){const e=d2(p,q);if(e<d){d=e;best=q}}return best};
const all=[];DATA.hoods.forEach(h=>h.rings.forEach(r=>r.forEach(p=>all.push(p))));DATA.other.forEach(o=>o.ring.forEach(p=>all.push(p)));
const BB=bbox(all);const X0=BB[0]-350,X1=BB[2]+120,Y0=BB[1]-60,Y1=BB[3]+60;
// shore x at a given y: the most landward coast point in a 120 m band, so breakwaters and marinas don't pull it out to sea
const coastX=y=>{const c=DATA.coast;let m=-1e9,best=c[0];for(const q of c){if(Math.abs(q[1]-y)<=60&&q[0]>m)m=q[0];if(Math.abs(q[1]-y)<Math.abs(best[1]-y))best=q}return m>-1e9?m:best[0]};
const beach=r=>{const y=BB[1]+600+r()*(BB[3]-BB[1]-1400);return[coastX(y)+60+r()*90,y]};
const byName=n=>DATA.other.find(o=>o.name===n);
const parks=[cen(byName('פארק הירקון').ring),cen(byName('פארק דרום').ring),cen(byName('פארק החורשות').ring)];
const uni=cen(DATA.hoods.find(h=>h.name.indexOf('אוניברסיטת')>=0).rings[1]);
const night=DATA.night.map(n=>({p:[n[0],n[1]],c:n[2]}));
const nightLate=night.filter(n=>n.c>=2);
const empTot=DATA.emp.reduce((s,e)=>s+e[2],0);
const job=r=>{let u=r()*empTot;for(const e of DATA.emp){u-=e[2];if(u<=0)return[e[0]+(r()-.5)*240,e[1]+(r()-.5)*240]}return[DATA.emp[0][0],DATA.emp[0][1]]};
// edge entry points for commuters and residents working outside: east, north-east, south
const edge=r=>{const u=r();if(u<.55)return[BB[2]+400,BB[1]+r()*(BB[3]-BB[1])];if(u<.75)return[BB[0]+3000+r()*6000,BB[3]+400];return[BB[0]+2500+r()*6000,BB[1]-400]};
const schools=DATA.schools,highs=DATA.high,gans=DATA.gans;

// ---- people ----
const P=[],HH=[];
DATA.hoods.forEach(h=>{
  const n=Math.round(h.pop/PER);
  const sh=[h.age[0],h.age[1],h.age[2],h.age[3],h.age[4],h.age[5]+h.age[6]];const tot=sh.reduce((a,b)=>a+b,0);
  const want=sh.map(v=>v/tot*n);const cnt=want.map(Math.floor);let left=n-cnt.reduce((a,b)=>a+b,0);
  want.map((v,i)=>[v-Math.floor(v),i]).sort((a,b)=>b[0]-a[0]).slice(0,left).forEach(x=>cnt[x[1]]++);
  const r=mul(h.pop);
  cnt.forEach((c,gi)=>{for(let k=0;k<c;k++){const home=randIn(r,h.rings,h.w);const a={g:gi,home,hood:h,seed:Math.floor(r()*1e9)};P.push(a);HH.push(a)}});
});
// employment: CBS 2025 says 282,000 employed residents. How they split by age is a model guess.
const EMPP=[0,.42,.86,.86,.76,.14];
let empSum=P.reduce((s,a)=>s+EMPP[a.g],0);const empScale=(282000/PER)/empSum;
const outShare=DATA.facts.out_commuters/282000;
P.forEach(a=>{const r=mul(a.seed+3);a.emp=r()<EMPP[a.g]*empScale;a.out=a.emp&&r()<outShare;
  a.work=a.out?edge(r):job(r);if(a.out)a.work.edge=1;
  if(a.g===0){const age=Math.floor(r()*15);a.age=age;a.place=age<3?(r()<.5?nearest(a.home,gans):null):age<6?nearest(a.home,gans):age<12?nearest(a.home,schools):nearest(a.home,highs);
    if(age>=3&&age<6){const g=nearest(a.home,gans);a.late=r()<g[3]/g[2]}else a.late=r()<(age<9?.4:.15)}
  if(a.g===1){a.age=15+Math.floor(r()*10);a.place=a.age<18?nearest(a.home,highs):null;a.student=a.age>=18&&r()<.35}
});
const NRES=P.length;
// commuters from outside: 279,600 / 250
const NIN=Math.round(DATA.facts.in_commuters/PER);
for(let k=0;k<NIN;k++){const r=mul(9000+k*7);P.push({g:-1,home:edge(r),work:job(r),seed:Math.floor(r()*1e9),emp:true,vis:true})}
// pair Friday dinner hosts: 65+ homes
const hosts=P.filter(a=>a.g===5);

// ---- schedules (all hand-set, model) ----
const SPD=330; // metres per minute, about 20 km/h door to door
function build(a,d){
  const r=mul(a.seed*7+d*1013),S=[];const g=a.g;
  const add=(p,s,e)=>{if(p&&e-s>.15)S.push({p,a:s,b:Math.min(e,27.95)})};
  const nightOut=late=>{const z=pick(r,late?nightLate:night);return[z.p[0]+(r()-.5)*120,z.p[1]+(r()-.5)*120]};
  let sl=[23,6.5];
  if(g===-1){ // lives outside
    if(d===0)add(a.work,N(r,8.4,.5),N(r,17.6,.8));
    if(d===1&&r()<.18)add(a.work,N(r,8.8,.5),N(r,13.8,.6));
    if(d===2&&r()<.06)add(a.work,N(r,9,.5),N(r,18,.8));
  } else if(g===0){
    const ag=a.age;
    if(d===0&&a.place){if(ag<3)add(a.place,N(r,7.6,.2),N(r,16.2,.3));else if(ag<6)add(a.place,N(r,7.8,.15),N(r,16.05,.2));else add(a.place,N(r,7.95,.08),ag<9?N(r,16.05,.2):N(r,14.05,.15));
      if(r()<.35){const s=N(r,17,.5);add(pick(r,parks),s,s+N(r,1.2,.3))}}
    if(d===0)sl=[N(r,ag<6?19.9:20.8,.4),6.7];
    if(d===1){if(ag>=6&&r()<.5)add(a.place,N(r,7.95,.1),N(r,12.2,.2));if(ag>=3&&ag<6&&r()<.4)add(a.place,7.7,N(r,12.4,.2));if(r()<.45)add(pick(r,hosts).home,N(r,19,.3),N(r,21.8,.4));sl=[N(r,21.5,.5),7]}
    if(d===2){if(r()<.45){const s=N(r,9.8,.5);add(r()<.5?beach(r):pick(r,parks),s,s+N(r,2.2,.5))}if(r()<.3){const s=N(r,16,.5);add(pick(r,HH).home,s,s+2)}sl=[N(r,20.8,.5),7.3]}
  } else if(g===1){
    if(a.place){ // 15-17 high school
      if(d===0){add(a.place,N(r,7.95,.08),N(r,14.1,.2));if(r()<.45){const s=N(r,17.5,.8);add(r()<.5?pick(r,parks):pick(r,HH).home,s,s+N(r,2,.5))}sl=[N(r,23.4,.5),6.8]}
      if(d===1){if(r()<.5)add(a.place,7.95,N(r,12.4,.3));if(r()<.45)add(r()<.4?pick(r,hosts).home:pick(r,HH).home,N(r,19.2,.3),N(r,21.5,.4));if(r()<.4)add(nightOut(false),N(r,22.2,.4),N(r,24.8,.6));sl=[25.3,9.5]}
      if(d===2){if(r()<.35){const s=N(r,12,.6);add(beach(r),s,s+2.5)}if(r()<.45)add(r()<.5?nightOut(false):pick(r,HH).home,N(r,20.6,.5),N(r,23.9,.5));sl=[24.4,9.5]}
    } else {
      if(d===0){if(a.emp)add(a.work,N(r,9,.6),N(r,18,.8));else if(a.student)add(uni,N(r,9.5,.6),N(r,15.5,1));if(r()<.22)add(nightOut(r()<.4),N(r,21,.6),N(r,24,.7));sl=[N(r,24.4,.6),7.5]}
      if(d===1){if(a.emp&&r()<.25)add(a.work,9,N(r,14.5,.6));if(r()<.35)add(pick(r,hosts).home,N(r,19.3,.3),N(r,21.6,.4));if(r()<.5)add(nightOut(true),N(r,23.2,.5),N(r,27,.7));sl=[27.3,10]}
      if(d===2){if(r()<.35){const s=N(r,12,.8);add(beach(r),s,s+N(r,3,.8))}if(r()<.42)add(nightOut(r()<.5),N(r,21.5,.6),N(r,25.5,.8));sl=[26,10.2]}
    }
  } else if(g<=3){ // 25-44
    const yg=g===2;
    if(d===0){if(a.emp)add(a.work,N(r,yg?9.1:8.4,.45),N(r,yg?18.4:17.6,.8));if(r()<(yg?.24:.12))add(nightOut(yg&&r()<.4),N(r,21,.5),N(r,yg?24:23.3,.6));sl=[N(r,yg?24.1:23.4,.5),6.7]}
    if(d===1){if(a.emp&&r()<.2)add(a.work,9,N(r,14,.6));else if(r()<.45){const s=N(r,10,.7);add(r()<.6?pick(r,HH).home:beach(r),s,s+N(r,2.2,.5))}if(r()<(yg?.3:.45))add(pick(r,hosts).home,N(r,19.2,.3),N(r,22.3,.5));if(r()<(yg?.42:.12))add(nightOut(yg),N(r,23.2,.5),N(r,yg?26.5:24.8,.7));sl=[yg?26.8:24.6,8.5]}
    if(d===2){if(a.emp&&r()<.07)add(a.work,9,18);if(r()<.45){const s=N(r,10,.6);add(r()<.6?beach(r):pick(r,parks),s,s+N(r,2.5,.5))}if(r()<.25){const s=N(r,16.3,.5);add(pick(r,HH).home,s,s+2.3)}if(r()<(yg?.35:.15))add(nightOut(yg&&r()<.5),N(r,21.4,.5),N(r,yg?25.2:23.8,.6));sl=[yg?25.5:24,8]}
  } else if(g===4){
    if(d===0){if(a.emp)add(a.work,N(r,8.2,.4),N(r,17.2,.7));if(r()<.25){const s=N(r,18.4,.4);add(pick(r,HH).home,s,s+1.4)}if(r()<.07)add(nightOut(false),N(r,20.6,.4),N(r,22.8,.4));sl=[23.3,6.2]}
    if(d===1){if(r()<.5){const s=N(r,9,.5);add(pick(r,HH).home,s,s+2.4)}sl=[23.6,6.6]}
    if(d===2){if(r()<.38){const s=N(r,7,.4);add(beach(r),s,s+1.6)}if(r()<.28){const s=N(r,17,.5);add(pick(r,HH).home,s,s+2.5)}if(r()<.1)add(nightOut(false),N(r,21,.4),N(r,23.3,.4));sl=[23.6,6.4]}
  } else {
    if(d===0){if(a.emp)add(a.work,8.4,N(r,14,.6));if(r()<.5){const s=N(r,9.4,.6);add(r()<.5?pick(r,HH).home:pick(r,parks),s,s+N(r,1.8,.4))}if(r()<.22){const s=N(r,16.4,.4);add(pick(r,HH).home,s,s+1.6)}sl=[22.4,5.9]}
    if(d===1){if(r()<.45){const s=N(r,8.6,.4);add(pick(r,HH).home,s,s+2.2)}sl=[22.8,5.9]}
    if(d===2){if(r()<.4){const s=N(r,6.9,.4);add(r()<.6?beach(r):pick(r,parks),s,s+1.6)}if(r()<.22){const s=N(r,16.4,.4);add(pick(r,HH).home,s,s+2)}sl=[22.6,5.9]}
  }
  S.forEach(s=>{s.p=[s.p[0]+(r()-.5)*60,s.p[1]+(r()-.5)*60];s.tt=Math.max(.08,Math.sqrt(d2(a.home,s.p))/SPD/60+.05)});
  S.sort((x,y)=>x.a-y.a);
  const out=[];for(const s of S){const pv=out[out.length-1];if(pv){const e=pv.b+pv.tt+s.tt+.05;if(s.a<e)s.a=e}if(s.b-s.a>=.3)out.push(s)}
  return{s:out,sl};
}
P.forEach(a=>{a.d=[0,1,2].map(d=>build(a,d))});

function where(a,day,t){
  for(const s of a.d[day].s){
    if(t<s.a-s.tt)return null;
    if(t<s.a){const f=(t-(s.a-s.tt))/s.tt;return{m:1,x:a.home[0]+(s.p[0]-a.home[0])*f,y:a.home[1]+(s.p[1]-a.home[1])*f}}
    if(t<=s.b)return{m:2,x:s.p[0],y:s.p[1],ia:t-s.a,ib:s.b-t};
    if(t<s.b+s.tt){const f=1-(t-s.b)/s.tt;return{m:1,x:a.home[0]+(s.p[0]-a.home[0])*f,y:a.home[1]+(s.p[1]-a.home[1])*f}}
  }
  return null;
}
const awake=(a,day,t)=>{const[s,w]=a.d[day].sl;return t>=w&&t<s};

// ---- timeline series ----
const STEPS=288,tot=G.map(()=>0);P.forEach(a=>{if(a.g>=0)tot[a.g]++});
const series=[0,1,2].map(d=>{const arr=[];for(let k=0;k<STEPS;k++){const t=4+k/12,c=G.map(()=>0);let o=0;for(const a of P){if(where(a,d,t)){if(a.g<0)o++;else c[a.g]++}}c.push(o);arr.push(c)}return arr});

