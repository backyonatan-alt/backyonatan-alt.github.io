// Run in the browser console on https://www.bls.gov/tus/data/datafiles-2024.htm (the cloud shell cannot reach bls.gov).
// Reads ATUS 2022-2024 summary + activity files, writes the share of each group away from home per 15 min,
// then averages to hours. Output went into atus_hourly_2022_2024.json (see its "source" note).
const ff = await import('https://cdn.jsdelivr.net/npm/fflate@0.8.2/esm/browser.js');
async function getCsv(name){const b=new Uint8Array(await (await fetch('/tus/datafiles/'+name)).arrayBuffer());const z=ff.unzipSync(b);const k=Object.keys(z).find(k=>/\.dat$/i.test(k));return ff.strFromU8(z[k])}
function rows(txt){const L=txt.split(/\r?\n/).filter(Boolean);return{h:L[0].split(','),L:L.slice(1)}}
const NS=96,P={},acc={};const A=k=>acc[k]||(acc[k]={away:new Float64Array(NS*3),bar:new Float64Array(NS*3),out:new Float64Array(NS*3),wd:[0,0,0]});
for(const y of [2022,2023,2024]){
 const S=rows(await getCsv('atussum-'+y+'.zip'));const ix=n=>S.h.indexOf(n);
 for(const l of S.L){const c=l.split(',');const age=+c[ix('TEAGE')],k=+c[ix('TRYHHCHILD')],d=+c[ix('TUDIARYDAY')];if(+c[ix('TRHOLIDAY')]===1)continue;
  const dt=d>=2&&d<=5?0:d===6?1:d===7?2:-1;if(dt<0)continue;let g=null;
  if(age>=15&&age<=19)g='teen15_19';else if(age>=20&&age<=34&&k<0)g='young20_34_nokids';else if(age>=25&&age<=49&&k>=0&&k<=5)g='parents_young_kid';else if(age>=35&&age<=64&&k<0)g='mid35_64_nokids';else if(age>=65)g='old65';
  if(!g)continue;const w=+c[ix('TUFINLWGT')];P[c[ix('TUCASEID')]]={g,dt,w};A(g).wd[dt]+=w}
 const T=rows(await getCsv('atusact-'+y+'.zip'));const jx=n=>T.h.indexOf(n);let prev=null,st=0;
 for(const l of T.L){const c=l.split(',');const id=c[jx('TUCASEID')];if(id!==prev){prev=id;st=0}const en=Math.min(1440,+c[jx('TUCUMDUR24')]);const p=P[id];const wh=+c[jx('TEWHERE')];
  if(p){const a=A(p.g);for(let s=Math.ceil(st/15);s*15<en&&s<NS;s++){const o=p.dt*NS+s;if(wh>=2)a.away[o]+=p.w;if(wh===4)a.bar[o]+=p.w;if(wh===9)a.out[o]+=p.w}}st=en}
}
const hr=arr=>Array.from({length:24},(_,h)=>Math.round(arr.slice(h*4,h*4+4).reduce((a,b)=>a+b,0)/4*1000)/10);
const out={};for(const g in acc){const a=acc[g];const f=k=>[0,1,2].map(dt=>hr(Array.from({length:NS},(_,s)=>a[k][dt*NS+s]/a.wd[dt])));out[g]={away:f('away'),bar:f('bar'),outd:f('out')}}
JSON.stringify(out);
