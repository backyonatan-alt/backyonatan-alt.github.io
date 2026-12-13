// usage: node gen_map.js <ne_50m_lakes.geojson>
// lakes file: https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_lakes.geojson
const topo=require('topojson-client'),fs=require('fs');
const P=20; // 0.05 deg precision
function dp(pts,tol){ // Douglas-Peucker
  if(pts.length<3)return pts;
  const keep=new Uint8Array(pts.length);keep[0]=keep[pts.length-1]=1;
  const st=[[0,pts.length-1]];
  while(st.length){const [a,b]=st.pop();let md=0,mi=-1;const [x1,y1]=pts[a],[x2,y2]=pts[b];const dx=x2-x1,dy=y2-y1,L=dx*dx+dy*dy;
    for(let i=a+1;i<b;i++){const [x,y]=pts[i];let d;if(L===0)d=Math.hypot(x-x1,y-y1);else{let t=((x-x1)*dx+(y-y1)*dy)/L;t=Math.max(0,Math.min(1,t));d=Math.hypot(x-x1-t*dx,y-y1-t*dy)}
      if(d>md){md=d;mi=i}}
    if(md>tol){keep[mi]=1;st.push([a,mi],[mi,b])}}
  return pts.filter((_,i)=>keep[i]);
}
function area(r){let s=0;for(let i=0;i<r.length-1;i++)s+=r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1];return Math.abs(s/2)}
function enc(r){const o=[];let px=0,py=0;for(const [x,y] of r){const X=Math.round(x*P),Y=Math.round(y*P);if(o.length&&X===px&&Y===py)continue;o.push(X-px,Y-py);px=X;py=Y}return o}
const land=require('world-atlas/land-50m.json');
const f=topo.feature(land,land.objects.land);
const polys=[];for(const ft of (f.features||[f])){const g=ft.geometry;if(g.type==='MultiPolygon')polys.push(...g.coordinates);else polys.push(g.coordinates)}
const rings=[],lakes=[];
const LP=100; // lakes at 0.01 deg, so the Kinneret and the Dead Sea keep their shape
function encL(r){const o=[];let px=0,py=0;for(const [x,y] of r){const X=Math.round(x*LP),Y=Math.round(y*LP);if(o.length&&X===px&&Y===py)continue;o.push(X-px,Y-py);px=X;py=Y}return o}
// inland seas are holes in the land polygons (the Caspian is the only big one): keep them as lakes
for(const poly of polys)for(const h of poly.slice(1)){if(area(h)<0.25)continue;const r=dp(h,0.03);if(r.length>=4)lakes.push(encL(r))}
// lakes from Natural Earth 50m: the big ones, plus the Kinneret and the Dead Sea
const KEEP=/^(Dead Sea|Sea of Galilee)$/;
for(const ft of JSON.parse(fs.readFileSync(process.argv[2],'utf8')).features){
  const g=ft.geometry,ps=g.type==='Polygon'?[g.coordinates]:g.coordinates,name=ft.properties.name||'';
  for(const p of ps){const a=area(p[0]);if(a<0.3&&!(KEEP.test(name)&&a>0.005))continue;
    const r=dp(p[0],a<0.3?0.004:0.03);if(r.length>=4)lakes.push(encL(r))}}
for(const poly of polys){const outer=poly[0];if(area(outer)<0.25)continue;
  if(outer.every(p=>p[1]<-60))continue;
  let r=dp(outer,0.06);if(r.length<4)continue;rings.push(enc(r));}
const c=require('world-atlas/countries-50m.json');
const mesh=topo.mesh(c,c.objects.countries,(a,b)=>a!==b);
const lines=[];
for(const l of mesh.coordinates){if(l.every(p=>p[1]<-60))continue;const r=dp(l,0.06);if(r.length<2)continue;lines.push(enc(r))}
const out={p:P,land:rings,borders:lines,lp:LP,lakes};
const s=JSON.stringify(out);fs.writeFileSync('map.json',s);
console.log('rings',rings.length,'lakes',lakes.length,'lines',lines.length,'bytes',s.length);
