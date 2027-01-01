// Opens the built /outside/ page with a hook that lets a script set the day, hour, age and view.
const fs=require('fs'),path=require('path');
const HOOK=`window.__o={set(d,T,s,h,z,x,y){day=d;t=T;sel=s;const H=h?DATA.hoods.find(q=>q.name===h):null;if(H!==selH){selH=H||null;hcurve=null}
 const nz=z||1,nx=x==null?WX0:x,ny=y==null?WY0:y;if(nz!==Z||nx!==WX||ny!==WY){Z=nz;WX=nx;WY=ny;view();base=drawBase()}render()},
 stats(d,T){const a=day,b=t;day=d;t=T;const s=stats();day=a;t=b;return s},box(h){const o=selH;selH=DATA.hoods.find(q=>q.name===h);const b=hoodBox();selH=o;return b},home(){return[WX0,WY0]},tot,NRES,names:DATA.hoods.map(h=>h.name),atus(d){tday=d;two()},resize(){resize();render()}};
playing=false;`;
module.exports=async(ctx,root,fonts)=>{
 await ctx.route('**/*',r=>{const u=new URL(r.request().url());
  if(u.hostname==='site.local'){let p=path.join(root,u.pathname);if(p.endsWith('/'))p+='index.html';if(!fs.existsSync(p))return r.fulfill({status:404,body:''});
   if(p.endsWith('.html')){let h=fs.readFileSync(p,'utf8');const k='let last=performance.now();';if(!h.includes(k))throw Error('hook point not found');
    h=h.replace(k,HOOK+k).replace('requestAnimationFrame(loop)}','}').replace('Math.min(2,window.devicePixelRatio||1)','(window.devicePixelRatio||1)').replace('const L=1000*S,x0=16','const L=1000*S,x0=-9999').replace('Math.max(1.3,S0*32','Math.max(2.9,S0*32').replace(/<script src="\/more\.js"[^>]*><\/script>/,'');return r.fulfill({body:h,contentType:'text/html; charset=utf-8'})}
   return r.fulfill({path:p})}
  if(u.hostname==='fonts.googleapis.com'){const f=(fam,dir,w,sub,rg)=>`@font-face{font-family:'${fam}';font-weight:${w};src:url(https://site.fonts/${dir}/files/${dir}-${sub}-${w}-normal.woff2)${rg?';unicode-range:'+rg:''}}`;let c='';
   for(const w of [300,400,500,700,800])c+=f('Heebo','heebo',w,'latin','U+0000-00FF')+f('Heebo','heebo',w,'hebrew','U+0590-05FF,U+20AA,U+200C-2010,U+25CC,U+FB1D-FB4F');
   for(const w of [200,300])c+=f('Inter','inter',w,'latin');for(const w of [400,500])c+=f('JetBrains Mono','jetbrains-mono',w,'latin');return r.fulfill({body:c,contentType:'text/css'})}
  if(u.hostname==='site.fonts'){const p=path.join(fonts,u.pathname);return fs.existsSync(p)?r.fulfill({path:p,headers:{'access-control-allow-origin':'*'}}):r.fulfill({status:404,body:''})}
  return r.fulfill({body:''})});
};
