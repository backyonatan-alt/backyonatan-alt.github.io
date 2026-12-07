/* More stories: an end-of-story block with three cards and a "next story" bar on phones.
   Reads /stories.json (src/more/build.py). Picks stories that share a topic first, then the newest.
   Every page build adds <script src="/more.js" defer></script> next to the GA tag (src/i18n.py head() and the
   older builders). Source: src/more/more.js; src/home/build.py copies it to /more.js and writes /stories.json.
   GA events (params from_story, to_story, placement, page_lang):
     more_stories_view   the end block came into view (once per page view)
     next_bar_view       the phone "next story" bar slid up (once per page view)
     more_stories_click  a card or the All stories link was clicked; placement = end | bar | all
     next_bar_close      the bar was closed with the x */
(function(){
var L=(document.documentElement.lang||'en').slice(0,2)==='he'?'he':'en',HE=L==='he';
var T={en:{h:'More stories',next:'Next story',all:'All stories',close:'Close'},he:{h:'עוד סיפורים',next:'הסיפור הבא',all:'כל הסיפורים',close:'סגירה'}}[L];
var here=location.pathname.split('/').filter(Boolean)[0]||'';
var sent={};
function ga(ev,p,once){if(once){if(sent[ev])return;sent[ev]=1}p=p||{};p.from_story=here||'home';p.page_lang=L;if(ev==='more_stories_click')p.transport_type='beacon';if(window.gtag)gtag('event',ev,p);}
function css(){var s=document.createElement('style');s.textContent=
'.ms{max-width:980px;margin:56px auto 0;padding:28px 20px 40px;border-top:1px solid #d9d9d9;font-family:inherit;color:#1c1c1c;background:#fff}'+
'.ms h2{font-size:22px;margin:0 0 16px;font-weight:700;font-style:normal;text-transform:none;letter-spacing:normal;line-height:1.2;color:#1c1c1c}'+
'.ms-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}'+
'.ms a{color:inherit;text-decoration:none;display:flex;flex-direction:column;gap:8px;min-width:0}'+
'.ms img{width:100%;aspect-ratio:1200/630;object-fit:cover;display:block;border-radius:4px;background:#eee}'+
'.ms i{font-style:normal;font-size:12px;letter-spacing:.04em;color:#8a5a00;font-weight:600}'+
'.ms a>span{display:flex;flex-direction:column;gap:4px;min-width:0}.ms b{font-size:17px;line-height:1.3}'+
'.ms a:hover b,.ms a:focus-visible b{text-decoration:underline}'+
'.ms-all{display:inline-block;margin-top:20px;font-size:15px;color:#1c1c1c}'+
'@media(max-width:640px){.ms-g{grid-template-columns:1fr;gap:14px}.ms a{flex-direction:row;align-items:center;gap:12px}.ms img{width:42%;flex:none}.ms b{font-size:15.5px}}'+
'.mb{position:fixed;inset-inline:10px;bottom:10px;z-index:50;display:flex;align-items:center;gap:10px;padding:8px;background:#fff;color:#1c1c1c;border:1px solid #d9d9d9;border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.18);transform:translateY(140%);transition:transform .35s ease;font-family:inherit}'+
'.mb.on{transform:none}.mb a{display:flex;align-items:center;gap:10px;color:inherit;text-decoration:none;flex:1;min-width:0}'+
'.mb img{width:84px;aspect-ratio:1200/630;object-fit:cover;border-radius:5px;flex:none}'+
'.mb span{display:flex;flex-direction:column;min-width:0}.mb i{font-style:normal;font-size:11.5px;color:#8a5a00;font-weight:600}'+
'.mb b{font-size:14.5px;line-height:1.25;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}'+
'.mb button{flex:none;border:0;background:none;font-size:22px;line-height:1;padding:6px 8px;color:#6b6b6b;cursor:pointer}'+
'@media(min-width:641px){.mb{display:none}}';document.head.appendChild(s);}
function pick(D){var me=D.stories.filter(function(s){return s.slug===here})[0],my=me?me.topics:[],rest=D.stories.filter(function(s){return s.slug!==here&&s.href[L]});
 var rel=rest.filter(function(s){return s.topics.some(function(t){return my.indexOf(t)>=0})}),out=rel.slice(0,3);
 rest.forEach(function(s){if(out.length<3&&out.indexOf(s)<0)out.push(s)});
 return out.map(function(s){var t=s.topics.filter(function(t){return my.indexOf(t)>=0})[0]||s.topics[0];return {s:s,tag:t?D.topics[t][L]:''}});}
function card(p,where){return '<a href="'+p.s.href[L]+'" data-s="'+p.s.slug+'" data-w="'+where+'"><img src="'+p.s.img[L]+'" alt="" loading="lazy"><span>'+(p.tag?'<i>'+p.tag+'</i>':'')+'<b>'+p.s.t[L]+'</b></span></a>';}
function place(el){var a=document.querySelectorAll('article'),t=document.querySelector('main')||a[a.length-1];
 while(t&&t.parentNode&&t.parentNode!==document.body)t=t.parentNode;
 if(t&&t.parentNode)t.parentNode.insertBefore(el,t.nextSibling);else document.body.appendChild(el);}
fetch('/stories.json').then(function(r){return r.json()}).then(function(D){
 var P=pick(D);if(!P.length)return;css();
 var box=document.createElement('section');box.className='ms';box.dir=HE?'rtl':'ltr';
 box.innerHTML='<h2>'+T.h+'</h2><div class="ms-g">'+P.map(function(p){return card(p,'end')}).join('')+'</div><a class="ms-all" href="'+(HE?'/he/':'/')+'">'+(HE?'← ':'← ')+T.all+'</a>';
 place(box);
 var bar=document.createElement('div');bar.className='mb';bar.dir=HE?'rtl':'ltr';
 bar.innerHTML=card({s:P[0].s,tag:T.next},'bar')+'<button type="button" aria-label="'+T.close+'">×</button>';document.body.appendChild(bar);
 var shut=false;bar.querySelector('button').onclick=function(){shut=true;bar.classList.remove('on');ga('next_bar_close',{to_story:P[0].s.slug},1)};
 function chk(){var h=document.documentElement,f=(scrollY+innerHeight)/h.scrollHeight,r=box.getBoundingClientRect();
  var on=!shut&&scrollY>innerHeight&&f>0.7&&r.top>innerHeight;bar.classList.toggle('on',on);
  if(on)ga('next_bar_view',{to_story:P[0].s.slug},1);
  if(r.top<innerHeight*0.8&&r.bottom>0)ga('more_stories_view',{to_story:P.map(function(p){return p.s.slug}).join(',')},1);}
 addEventListener('scroll',chk,{passive:true});chk();
 document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-s]');if(a)ga('more_stories_click',{to_story:a.getAttribute('data-s'),placement:a.getAttribute('data-w')})});
}).catch(function(){});
})();
