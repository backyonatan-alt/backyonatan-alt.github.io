var NS='http://www.w3.org/2000/svg',INK='#1c1f24',GOOD='#2e9e5b',BAD='#d93a2b',HI=BAD;
function el(n,a,p){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e;}
function rng(seed){var s=seed>>>0;return function(){s=(s+0x6D2B79F5)>>>0;var t=Math.imul(s^s>>>15,1|s);t=(t+Math.imul(t^t>>>7,61|t))^t;return((t^t>>>14)>>>0)/4294967296;};}
function at(arc,s){var p=arc.p;for(var i=1;i<p.length;i++){var d=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);if(s<=d||i===p.length-1){var t=Math.max(0,Math.min(1,s/d)),dx=(p[i][0]-p[i-1][0])/d,dy=(p[i][1]-p[i-1][1])/d;return{x:p[i-1][0]+dx*d*t,y:p[i-1][1]+dy*d*t,dx:dx,dy:dy};}s-=d;}}
function goalOf(t){return function(a){return a===t;};}
function poly(arcs){var o=[];arcs.forEach(function(a,i){a.p.forEach(function(q,j){if(i&&!j)return;o.push(q.join(','));});});return o.join(' ');}
var WIDE={kg:16,chen:9,net:13,nev:13,masaryk:16};
// All text on the maps comes from strings.json (S.map), so the same engine draws the Hebrew and English pages.
// DIR and A() as on the settlements page: A() swaps start/end anchors in English so labels sit right in both directions.
var TX=S.map,EN=document.documentElement.dir==='ltr',DIR=EN?'ltr':'rtl',A=function(a){return EN?({start:'end',end:'start'}[a]||a):a;};
var NAMES=TX.seg,GNAMES=TX.gates;
// The English King George label is longer, so it moves up the street a little to clear the Zamenhof label.
var G={A:build('A'),B:build('B'),C:build('C')},R={},TOT=0;
INNER.forEach(function(k){TOT+=G.A.inner[k].len;});
['A','B','C'].forEach(function(s){R[s]={detour:0,single:0};INNER.forEach(function(k){var t=G[s].inner[k],n=0;GATES_IN.forEach(function(gt){if(fromGate(G[s],gt,goalOf(t)))n++;else R[s].detour+=t.len/TOT/GATES_IN.length;});R[s][k]=n;if(n===1)R[s].single++;});});
// model assumptions. ratio = cars arriving per spot that frees up. patience = seconds of cruising before giving up.
var P={ratio:5,every:5,patience:90,spotPx:20},REAL=6,NSPOTS=0;
INNER.forEach(function(k){NSPOTS+=Math.max(1,Math.round(G.A.inner[k].len/P.spotPx));});
function changed(e,s){return (e.kg&&s!=='A')||(e.flip&&s==='C');}
function special(e){return e.kg||e.flip;}
function tone(e,s){if(e.kg)return s==='A'?GOOD:BAD;if(e.flip&&s==='C')return GOOD;return null;}

function MapView(host,o){
  var svg=el('svg',{viewBox:'30 20 860 730','class':'map'},host),v=this,g,cars=[],acc=0,phase=0,march=[];
  var L={};['block','roads','hi','flow','arr','spots','lbl','route','co','cars'].forEach(function(n){L[n]=el('g',{},svg);});
  var T=o.theme||{land:'#eef0f3',block:'#fff',road:'#cfd4db',green:'#dcebd8',arrow:'#8d949e'};
  svg.style.background=T.land;
  var BLOCK=['KN','NG','NC','HC','NVC','SN','KH','KZ'].map(function(n){return NODES[n];});
  function inBlock(x,y){var c=false;for(var i=0,j=BLOCK.length-1;i<BLOCK.length;j=i++){var a=BLOCK[i],b=BLOCK[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c;}return c;}
  function ptsOf(f){var s=[];for(var i=0;i<f.length;i+=2)s.push(f[i]+','+f[i+1]);return s.join(' ');}
  if(T.block)el('polygon',{points:BLOCK.map(function(p){return p.join(',');}).join(' '),fill:T.block},L.block);
  if(T.bld&&typeof BASE!=='undefined'){
    BASE.g.forEach(function(f){el('polygon',{points:ptsOf(f),fill:T.green},L.block);});
    BASE.b.forEach(function(f){var cx=0,cy=0,n=f.length/2;for(var i=0;i<f.length;i+=2){cx+=f[i];cy+=f[i+1];}var inside=inBlock(cx/n,cy/n),op=(T.focus&&!inside)?T.focus:1;
      if(T.shadow&&(inside||!T.focus))el('polygon',{points:ptsOf(f),fill:T.shadow,transform:'translate(2.5,3.5)'},L.block);
      el('polygon',{points:ptsOf(f),fill:T.bld,stroke:T.bldStroke||'none','stroke-width':1,'stroke-linejoin':'round',opacity:op},L.block);});
  } else el('line',{x1:795,y1:60,x2:793,y2:745,stroke:T.green,'stroke-width':14},L.roads);
  var base=o.mode==='flow'?'#e3e6ea':T.road;
  function roadLine(e,col,extra){el('polyline',{points:pts(e.a,e.b).map(function(p){return p.join(',');}).join(' '),fill:'none',stroke:col,'stroke-width':(o.mode==='flow'?5:(WIDE[e.st]||11))*(o.mini?1.5:1)+extra,'stroke-linecap':'round','stroke-linejoin':'round'},L.roads);}
  var BR=(typeof BASE!=='undefined'&&BASE.r&&o.mode!=='flow')?BASE.r:[],BW=[7,10,12];
  function baseLine(r,col,extra){el('polyline',{points:ptsOf(r.slice(1)),fill:'none',stroke:col,'stroke-width':BW[r[0]]*(o.mini?1.5:1)+extra,'stroke-linecap':'round','stroke-linejoin':'round'},L.roads);}
  if(T.casing){BR.forEach(function(r){baseLine(r,T.casing,3);});EDGES.forEach(function(e){roadLine(e,T.casing,3);});}
  BR.forEach(function(r){baseLine(r,base,0);});
  EDGES.forEach(function(e){roadLine(e,base,0);});
  if(!o.mini){
    [[TX.lbl.kg,EN?412:394,EN?218:244,-55.2,0],[TX.lbl.net,680,171,9,0],[TX.lbl.nev,560,640,9.6,0],[TX.lbl.chen,797,385,90,0],[TX.lbl.zam,396,289,14,1],[TX.lbl.gid,581,270,-77,1],[TX.lbl.shim,311,549,-57,1],[TX.lbl.shof,650,497,7.8,1],[TX.lbl.masaryk,452,92,0,0]].forEach(function(l){var t=el('text',{x:l[1],y:l[2],'text-anchor':A('middle'),direction:DIR,'class':'lbl'+(l[4]?' in':''),transform:'rotate('+l[3]+' '+l[1]+' '+l[2]+')'},L.lbl);if(T.label)t.style.fill=l[4]?T.labelIn:T.label;if(T.halo){t.style.paintOrder='stroke';t.style.stroke=T.halo;t.style.strokeWidth='4px';t.style.strokeLinejoin='round';}t.textContent=l[0];});
    var n=el('g',{transform:'translate(70,100)','class':'north'},L.lbl);el('path',{d:'M0,14 L0,-12 M-6,-4 L0,-12 L6,-4',stroke:'#7b828d','stroke-width':2.5,fill:'none'},n);var nt=el('text',{x:0,y:34,'text-anchor':A('middle'),direction:DIR,'class':'lbl'},n);nt.textContent=TX.lbl.north;
  }
  function chev(q,z,col,par,wd){return el('path',{d:'M'+(-z*0.55)+','+(-z*0.8)+' L'+(z*0.45)+',0 L'+(-z*0.55)+','+(z*0.8),fill:'none',stroke:col,'stroke-width':wd||(o.mini?3.5:2.2),'stroke-linecap':'round','stroke-linejoin':'round',transform:'translate('+q.x+','+q.y+') rotate('+Math.atan2(q.dy,q.dx)*180/Math.PI+')'},par||L.arr);}
  function sign(x,y){var s=el('g',{transform:'translate('+x+','+y+')'},L.co);el('circle',{r:12,fill:BAD,stroke:'#fff','stroke-width':2.5},s);el('rect',{x:-7,y:-2.5,width:14,height:5,fill:'#fff'},s);}
  function pill(x,y,txt){var w=txt.length*(EN?7.6:8.2)+22,c=el('g',{},L.co);el('rect',{x:x-w/2,y:y-13,width:w,height:26,rx:13,fill:BAD},c);var t=el('text',{x:x,y:y+5,'text-anchor':A('middle'),direction:DIR,style:'font:700 14px Heebo,Arial,sans-serif;fill:#fff'},c);t.textContent=txt;}
  function oneway(q){var s=el('g',{transform:'translate('+q.x+','+q.y+') rotate('+Math.atan2(q.dy,q.dx)*180/Math.PI+')'},L.co);el('rect',{x:-17,y:-10,width:34,height:20,rx:3,fill:'#1f5fbf',stroke:'#fff','stroke-width':2},s);el('path',{d:'M-11,0 L4,0 M2,-6 L11,0 L2,6',stroke:'#fff','stroke-width':3.5,fill:'none','stroke-linecap':'round','stroke-linejoin':'round'},s);}
  function callout(x,y,w,title,val,col){if(EN)w=Math.max(w,Math.max(title.length,val.length)*8.4+24);var c=el('g',{'class':'co'},L.co);el('rect',{x:x-w/2,y:y-27,width:w,height:54,rx:8,stroke:col},c);var a=el('text',{x:x,y:y-6,'text-anchor':A('middle'),direction:DIR,'class':'t'},c);a.textContent=title;var b=el('text',{x:x,y:y+16,'text-anchor':A('middle'),direction:DIR,'class':'v',fill:col},c);b.textContent=val;}
  function draw(){
    ['hi','flow','arr','route','co'].forEach(function(n){L[n].innerHTML='';});march=[];var s=g.state;
    if(o.mode==='flow'){drawFlow();return;}
    g.arcs.forEach(function(arc){
      var e=arc.e,two=(e.dir===2&&!e.kg)||(e.kg&&s==='A');
      if(special(e)){
        var col=tone(e,s);
        if(col&&(arc.a===e.a||!two)) el('polyline',{points:poly([arc]),fill:'none',stroke:col,'stroke-width':(WIDE[e.st]||11)*(o.mini?1.6:1),'stroke-linecap':'round','class':'hl',opacity:o.mini?.55:.38},L.hi);
        if(o.mini){ if(arc.len>=60){var mm=arc.len>220?2:1;for(var jj=1;jj<=mm;jj++){var qq=at(arc,arc.len*jj/(mm+1));if(two){qq.x-=qq.dy*7;qq.y+=qq.dx*7;}chev(qq,two?8:11,col||'#4b5563',null,two?4:5);}} return; }
        var n=Math.max(2,Math.round(arc.len/60));for(var k=0;k<n;k++){var q0=at(arc,arc.len*(k+0.5)/n),of=two?4.5:0;chev({x:q0.x-q0.dy*of,y:q0.y+q0.dx*of,dx:q0.dx,dy:q0.dy},two?6:8,col||'#4b5563',null,two?2.6:3.2);}
        return;
      }
      if(two||arc.len<60)return;
      var m=arc.len>220?2:1;for(var j=1;j<=m;j++)chev(at(arc,arc.len*j/(m+1)),o.mini?9:6,T.arrow||'#8d949e');
    });
    var cut=o.cut||'dash';
    INNER.forEach(function(k){var one=R[s][k]===1,arc=g.inner[k];
      if(one&&cut==='dash')el('polyline',{points:poly([arc]),fill:'none',stroke:HI,'stroke-width':o.mini?17:11,'stroke-dasharray':o.mini?'20 12':'14 9'},L.hi);
      if(one&&(cut==='tint'||cut==='entry'||o.mini&&cut!=='dash'))el('polyline',{points:poly([arc]),fill:'none',stroke:BAD,'stroke-width':o.mini?18:12,'stroke-linecap':'round',opacity:o.mini?.6:.4},L.hi);
      if(cut==='badge'&&!o.mini){var q=at(arc,arc.len/2),side=(k==='z1'||k==='z2'||k==='g1'||k==='g2'||(k==='s1'&&s!=='C'))?-1:1,bx=q.x-q.dy*20*side,by=q.y+q.dx*20*side,bg=el('g',{},L.co);
        el('rect',{x:bx-27,y:by-12,width:54,height:24,rx:12,fill:one?BAD:GOOD},bg);var bt=el('text',{x:bx,y:by+5,'text-anchor':A('middle'),direction:DIR,style:'font:700 14px Heebo,Arial,sans-serif;fill:#fff'},bg);bt.textContent=TX.badge.replace('{n}',R[s][k]);}
    });
    if(!o.mini&&!o.plain&&R[s].z1===1&&(cut==='tint'||cut==='entry')){
      if(cut==='tint'){pill(352,352,TX.one_in);}
      else{var kz=NODES.KZ,v1=VIA['GW-KZ'][0],ul=Math.hypot(kz[0]-v1[0],kz[1]-v1[1]),ux=(kz[0]-v1[0])/ul,uy=(kz[1]-v1[1])/ul,nx=uy,ny=-ux,
          ax=kz[0]-ux*64+nx*20,ay=kz[1]-uy*64+ny*20,bx=kz[0]-ux*22+nx*20,by=kz[1]-uy*22+ny*20;
        el('path',{d:'M'+ax+','+ay+' L'+bx+','+by,stroke:BAD,'stroke-width':7,'stroke-linecap':'round'},L.co);
        el('path',{d:'M'+(bx+ux*15)+','+(by+uy*15)+' L'+(bx-ux*6-uy*11)+','+(by-uy*6+ux*11)+' L'+(bx-ux*6+uy*11)+','+(by-uy*6-ux*11)+' Z',fill:BAD},L.co);
        pill(ax-ux*42+nx*10,ay-uy*42+ny*10,TX.only_entrance);}
    }
    if(o.mode==='change'&&!o.plain){
      callout(118,404,132,TX.kg,s==='A'?TX.kg_two:TX.kg_south,s==='A'?GOOD:BAD);
      var sh=o.shim||'box',sa=g.inner.s1,scol=s==='C'?GOOD:INK;
      if(sh==='box')callout(322,432,176,TX.shim,s==='C'?TX.box.C:s==='B'?TX.box.B:TX.box.A,s==='C'?GOOD:s==='B'?BAD:'#6b7280');
      if(sh==='signs'){oneway(at(sa,sa.len*0.3));oneway(at(sa,sa.len*0.72));var e1=at(sa,sa.len-16);sign(e1.x,e1.y);var nm=el('text',{x:362,y:446,'text-anchor':A('middle'),direction:DIR,'class':'lbl in',style:'font-weight:700',transform:'rotate(-57 362 446)'},L.co);nm.textContent=TX.shim;}
      if(sh==='arrow'){var p0=at(sa,sa.len*0.08),p1=at(sa,sa.len*0.86),sd=s==='C'?-1:1,ox=-p0.dy*26*sd,oy=p0.dx*26*sd;
        el('path',{d:'M'+(p0.x+ox)+','+(p0.y+oy)+' L'+(p1.x+ox)+','+(p1.y+oy),stroke:scol,'stroke-width':8,'stroke-linecap':'round'},L.co);
        var hx=p1.x+ox+p0.dx*16,hy=p1.y+oy+p0.dy*16;el('path',{d:'M'+hx+','+hy+' L'+(hx-p0.dx*24-p0.dy*13)+','+(hy-p0.dy*24+p0.dx*13)+' L'+(hx-p0.dx*24+p0.dy*13)+','+(hy-p0.dy*24-p0.dx*13)+' Z',fill:scol},L.co);
        var t2=el('text',{x:322,y:412,'text-anchor':A('middle'),direction:DIR,style:'font:700 16px Heebo,Arial,sans-serif;fill:'+scol},L.co);t2.textContent=TX.shim;var t3=el('text',{x:322,y:433,'text-anchor':A('middle'),direction:DIR,style:'font:500 15px Heebo,Arial,sans-serif;fill:'+scol},L.co);t3.textContent=s==='C'?TX.arrow.C:TX.arrow.A;}
      if(sh==='box2'){callout(304,442,180,TX.shim,s==='C'?TX.box2.C:TX.box2.A,s==='C'?GOOD:'#3f4753');}
      function along(a,b,d){var A=NODES[a],B=NODES[b],l=Math.hypot(B[0]-A[0],B[1]-A[1]);return [A[0]+(B[0]-A[0])/l*d,A[1]+(B[1]-A[1])/l*d];}
      if(s!=='A'){var k1=along('KH','KZ',42);sign(k1[0],k1[1]);}
      if(s==='C'&&sh!=='signs'){var k2=along('ZS','SH',24);sign(k2[0],k2[1]);}
      [].forEach.call(L.hi.querySelectorAll('.hl'),function(x){x.setAttribute('class','hl pulse');});
    }
  }
  function drawFlow(){
    var f=flows(g.state);for(var key in f.w){var x=f.w[key];if(x.all<=0)continue;
      el('polyline',{points:poly([x.arc]),fill:'none',stroke:INK,'stroke-width':3+x.all/FMAX*30,'stroke-linecap':'round',opacity:.85},L.flow);
      if(x.forced>0.0005)el('polyline',{points:poly([x.arc]),fill:'none',stroke:HI,'stroke-width':Math.max(3,x.forced/FMAX*30),'stroke-linecap':'round'},L.flow);}
  }
  // Parking model: every inner street has curb spots in proportion to its length. All start taken.
  // A taken spot frees up at random; a cruising car takes the first free spot it drives past.
  var r1,r2,r3,spots,memo;
  function initSpots(){
    L.spots.innerHTML='';spots={};memo={};
    INNER.forEach(function(k){var arc=G.A.inner[k],n=Math.max(1,Math.round(arc.len/P.spotPx));spots[k]=[];
      for(var j=0;j<n;j++){var f=(j+0.5)/n,q=at(arc,arc.len*f),sd=j%2?1:-1,x=q.x-q.dy*11*sd,y=q.y+q.dx*11*sd;
        var w=o.mini?26:19,h=o.mini?14:11,ang=Math.atan2(q.dy,q.dx)*180/Math.PI;
        // a free space is drawn as a small parking bay along the curb, not as a dot: dots are cars
        var gs=el('g',{transform:'translate('+x+','+y+') rotate('+ang+')',display:'none'},L.spots),rc=el('rect',{x:-w/2,y:-h/2,width:w,height:h,rx:2.5,fill:GOOD,stroke:'#fff','stroke-width':o.mini?2.5:2},gs);
        rc.style.transformBox='fill-box';rc.style.transformOrigin='center';
        spots[k].push({f:f,free:false,x:x,y:y,el:gs,rc:rc});}});
  }
  function setFree(sp,free){sp.free=free;if(free){sp.el.removeAttribute('display');if(v.counting&&sp.rc.animate)sp.rc.animate([{transform:'scale(3)',opacity:0.2},{transform:'scale(1)',opacity:1}],{duration:900,easing:'ease-out'});}else sp.el.setAttribute('display','none');}
  function turnover(dt){var pr=dt/P.every/P.ratio/NSPOTS;INNER.forEach(function(k){spots[k].forEach(function(sp){if(r3()<pr&&!sp.free)setFree(sp,true);});});}
  function take(arc,from,to){var list=spots[arc.e.inner],fwd=arc.a===arc.e.a;
    for(var i=0;i<list.length;i++){var sp=list[i],pos=(fwd?sp.f:1-sp.f)*arc.len;if(sp.free&&pos>from&&pos<=to)return sp;}return null;}
  function reach(arc,k){var key=arc.id+'|'+k;if(!(key in memo))memo[key]=after(g,arc,goalOf(g.inner[k]));return memo[key];}
  function pickNext(arc){var c=[],tot=0;INNER.forEach(function(k){var p=reach(arc,k);if(p){c.push(p);tot+=g.inner[k].len;}});
    if(!c.length)return null;var x=r2()*tot;for(var i=0;i<c.length;i++){x-=c[i][c[i].length-1].len;if(x<=0)return c[i];}return c[c.length-1];}
  function spawn(){
    var gate=GATES_IN[Math.floor(r1()*GATES_IN.length)],x=r1()*TOT,key=INNER[INNER.length-1];
    for(var i=0;i<INNER.length;i++){x-=G.A.inner[INNER[i]].len;if(x<=0){key=INNER[i];break;}}
    var path=fromGate(g,gate,goalOf(g.inner[key]));
    if(!path){var c=[];INNER.forEach(function(k){var p=fromGate(g,gate,goalOf(g.inner[k]));if(p)c.push(p);});if(!c.length)return;path=c[Math.floor(r2()*c.length)];if(v.counting)v.stat.nohome++;}
    if(v.counting)v.stat.in++;
    cars.push({arcs:path,i:0,s:0,born:v.time,mode:'drive',dot:el('circle',{r:o.mini?10:6,fill:INK},L.cars)});
  }
  function stepCars(dt){
    v.time+=dt;turnover(dt);acc+=dt;while(acc>P.every){acc-=P.every;spawn();}
    cars.forEach(function(c){
      if(c.mode==='parked'){c.wait-=dt;c.dot.setAttribute('opacity',Math.max(0,Math.min(1,c.wait/2)));if(c.wait<=0)c.dead=1;return;}
      var adv=75*dt,arc;
      while(adv>0){
        arc=c.arcs[c.i];var from=c.s,to=Math.min(arc.len,c.s+adv);
        if(c.mode==='drive'&&arc.e.inner){var sp=take(arc,from,to);
          if(sp){setFree(sp,false);c.mode='parked';c.wait=5;if(v.counting)v.stat.parked++;
            c.dot.setAttribute('cx',sp.x);c.dot.setAttribute('cy',sp.y);c.dot.setAttribute('fill','#fff');c.dot.setAttribute('stroke',INK);c.dot.setAttribute('stroke-width',o.mini?4:2.5);c.dot.setAttribute('r',o.mini?7:4.5);return;}}
        adv-=to-from;c.s=to;if(to<arc.len)break;
        c.i++;c.s=0;
        if(c.i>=c.arcs.length){
          if(c.mode==='exit'){c.dead=1;return;}
          var nx=(v.time-c.born>P.patience)?null:pickNext(arc);
          if(nx){c.arcs=nx;c.i=0;}
          else{var p=after(g,arc,function(a){return GATES_OUT.indexOf(a.b)>=0;});if(!p){c.dead=1;return;}
            c.arcs=p;c.i=0;c.mode='exit';c.dot.setAttribute('fill',HI);if(v.counting)v.stat.gave++;}
        }
      }
      arc=c.arcs[c.i];var q2=at(arc,c.s);c.dot.setAttribute('cx',q2.x-q2.dy*4);c.dot.setAttribute('cy',q2.y+q2.dx*4);
    });
    cars=cars.filter(function(c){if(c.dead){c.dot.remove();return false;}return true;});
  }
  v.minutes=function(){return v.time*REAL/60-2400*0.05*REAL/60;};
  v.searching=function(){return cars.filter(function(c){return c.mode==='drive';}).length;};
  v.freeNow=function(){var n=0;INNER.forEach(function(k){spots[k].forEach(function(sp){if(sp.free)n++;});});return n;};
  var trip=null;
  v.setTrip=function(from,to){
    L.route.innerHTML='';L.cars.innerHTML='';var t=g.inner[to],p=fromGate(g,from,goalOf(t)),forced=!p;if(forced)p=fromGate(g,'GW',goalOf(t));
    el('polyline',{points:poly([t]),fill:'none',stroke:INK,'stroke-width':13,'stroke-linecap':'round',opacity:.9},L.route);
    el('polyline',{points:poly(p),fill:'none',stroke:HI,'stroke-width':7,'stroke-linecap':'round','stroke-linejoin':'round','stroke-dasharray':forced?'4 12':'none'},L.route);
    var a=NODES[from];el('circle',{cx:a[0],cy:a[1],r:13,fill:'#fff',stroke:forced?'#8d949e':HI,'stroke-width':4},L.route);
    if(forced){var w=NODES.GW;el('circle',{cx:w[0],cy:w[1],r:13,fill:'#fff',stroke:HI,'stroke-width':4},L.route);
      var tx=el('text',{x:Math.min(760,Math.max(150,a[0])),y:a[1]<100?a[1]+42:a[1]-22,'text-anchor':A('middle'),direction:DIR,'class':'lbl in'},L.route);tx.textContent=TX.no_way;}
    trip={arcs:p,len:sum(p),s:0,dot:el('circle',{r:9,fill:HI,stroke:'#fff','stroke-width':3},L.cars)};
  };
  v.reseed=function(n){o.seed=n;};v.state=function(){return g.state;};
  v.setState=function(s){v.counting=false;v.time=0;v.stat=zero();g=G[s];cars.forEach(function(c){c.dot.remove();});cars=[];acc=0;
    r1=rng(o.seed||7);r2=rng((o.seed||7)+99);r3=rng((o.seed||7)+555);draw();
    if(o.mode==='change'||o.mode==='cut'){initSpots();for(var i=0;i<2400;i++)stepCars(0.05);v.counting=true;v.stat=zero();}};
  function zero(){return {in:0,parked:0,gave:0,nohome:0};}
  v.step=function(dt){
    phase=(phase+dt*0.28)%1;march.forEach(function(m){var q=at(m.arc,((m.k+phase)%1)*m.arc.len);m.el.setAttribute('transform','translate('+(q.x-q.dy*m.off)+','+(q.y+q.dx*m.off)+') rotate('+Math.atan2(q.dy,q.dx)*180/Math.PI+')');});
    if(o.mode==='change'||o.mode==='cut')stepCars(dt);
    if(trip){trip.s=(trip.s+110*dt)%(trip.len+80);var s=Math.min(trip.s,trip.len-0.1),i=0;while(s>trip.arcs[i].len){s-=trip.arcs[i].len;i++;}var q=at(trip.arcs[i],s);trip.dot.setAttribute('cx',q.x);trip.dot.setAttribute('cy',q.y);}
  };
  v.el=svg;v.setState(o.state||'A');
}
function flows(s){var g=G[s],w={},mx=0;
  INNER.forEach(function(k){var t=g.inner[k];GATES_IN.forEach(function(gt){var p=fromGate(g,gt,goalOf(t)),forced=!p;if(forced)p=fromGate(g,'GW',goalOf(t));if(!p)return;var x=t.len/TOT/GATES_IN.length;
    p.forEach(function(a){var key=[a.a,a.b].sort().join('-');w[key]=w[key]||{arc:a,all:0,forced:0};w[key].all+=x;if(forced)w[key].forced+=x;});});});
  for(var k in w)mx=Math.max(mx,w[k].all);return{w:w,max:mx};}
var FMAX=Math.max(flows('A').max,flows('B').max,flows('C').max);

