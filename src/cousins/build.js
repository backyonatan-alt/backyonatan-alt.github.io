// node src/cousins/build.js -> cousins/index.html (English) and cousins/he/index.html (Hebrew)
// One source for both: page.html holds {{key}} placeholders, app.js reads its text from L_ (strings.json),
// data.js holds the English names with the Hebrew display names next to them (name_he, bio_he, title_he, text_he, t_he).
const fs=require('fs');
const path=require('path');const here=p=>path.join(__dirname,p);
const STR=JSON.parse(fs.readFileSync(here('strings.json'),'utf8'));
const SITE='https://yonatanback.com/cousins/';
const LANG={
  en:{url:SITE,out:'../../cousins/index.html',img:SITE+'cousins-preview.png',html:'<html lang="en">',back:'../',alt:'he/',altLang:'he',altLabel:'עברית',
      T:'A Nation of Cousins',
      DESC:'An animated map of the Jewish people from 1000 BCE to today: where they lived, how many they were, and why any two Ashkenazi Jews are about fourth cousins.'},
  he:{url:SITE+'he/',out:'../../cousins/he/index.html',img:SITE+'he/preview.png',html:'<html lang="he" dir="rtl">',back:'../../he/',alt:'../',altLang:'en',altLabel:'English',locale:'he_IL',
      T:'עם של בני דודים',
      DESC:'מפה מונפשת של העם היהודי מ-1000 לפנה״ס ועד היום: איפה חיו היהודים, כמה הם היו, ולמה כל שני יהודים אשכנזים הם בערך בני דודים מדרגה רביעית.'},
};
const escA=s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
function build(lang){
  const L=LANG[lang],S=STR[lang];
  // 1) assemble the page from its parts
  let h=fs.readFileSync(here('page.html'),'utf8');
  const data=fs.readFileSync(here('data.js'),'utf8').replace(/if \(typeof module[^\n]*\n?/,'');
  h=h.replace('/*DATA*/',()=>data).replace('/*MAP*/',()=>fs.readFileSync(here('map.json'),'utf8')).replace('/*APP*/',()=>{const app=fs.readFileSync(here('app.js'),'utf8'),T={};for(const k in S)if(app.includes('L_.'+k))T[k]=S[k];return 'const L_='+JSON.stringify(T)+';\n'+app});
  h=h.replace(/\{\{(\w+)\}\}/g,(m,k)=>{if(typeof S[k]!=='string')throw new Error('missing string '+k);return S[k]});
  if(lang==='he'){const a='family=IBM+Plex+Sans:wght@400;500;600&',n=h.split(a).length-1;if(n!==1)throw new Error('font link');h=h.replace(a,a+'family=IBM+Plex+Sans+Hebrew:wght@400;500;600;700&')}
  // 2) wrap it as a standalone page for the site
  const cut=h.indexOf('<div class="night">');
  let head=h.slice(0,cut),body=h.slice(cut);
  const desc=escA(L.DESC),T=escA(L.T);
  const icon="data:image/svg+xml,"+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#0e1730"/><circle cx="12" cy="18" r="8" fill="#3987e5"/><circle cx="22" cy="12" r="5" fill="#e8b93e"/></svg>');
  const meta=`<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="canonical" href="${L.url}">
<link rel="alternate" hreflang="en" href="${SITE}">
<link rel="alternate" hreflang="he" href="${SITE}he/">
<meta property="og:url" content="${L.url}">
<meta property="og:image" content="${L.img}">
<meta name="twitter:image" content="${L.img}">
<meta name="description" content="${desc}">
<meta property="og:type" content="article">
<meta property="og:title" content="${T}">
<meta property="og:description" content="${desc}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
${L.locale?`<meta property="og:locale" content="${L.locale}">\n`:''}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${T}">
<meta name="twitter:description" content="${desc}">
<meta name="theme-color" content="#0e1730">
<link rel="icon" href="${icon}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<style>html{-webkit-text-size-adjust:100%}body{margin:0}img{max-width:100%}[hidden]{display:none!important}
.topbar{flex-basis:100%;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin-bottom:2px}.hero .topbar .kicker{flex-basis:auto}@media (max-width:520px){.hero .topbar .kicker{order:3;flex-basis:100%}}.topbar a{text-decoration:none}.sharebtn{margin-left:auto}#shared{font:600 11px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--gold-n);margin-left:auto}#shared+.sharebtn{margin-left:0}#shared[hidden]+.sharebtn{margin-left:auto}
.topbar .langbtn{text-transform:none;letter-spacing:0;font-family:var(--body)}[dir=rtl] .sharebtn,[dir=rtl] #shared,[dir=rtl] #shared[hidden]+.sharebtn{margin-left:0;margin-right:auto}[dir=rtl] #shared+.sharebtn{margin-right:0}[dir=rtl] #shared{letter-spacing:0}</style>
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>
<!-- More stories block (src/more/more.js, copied to /more.js) -->
<script src="/more.js" defer></script>
<!-- Site icon (favicon.svg, favicon.ico, apple-touch-icon.png at the site root) -->
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
`;
  // back link, language link and share button in the kicker row
  const k=`<span class="kicker">${S.kicker}</span>`;
  if(body.split(k).length!==2)throw new Error('kicker');
  body=body.replace(k,()=>`<div class="topbar"><a class="txtbtn" href="${L.back}"${lang==='he'?' dir="ltr"':''}>${S.all_stories}</a><a class="txtbtn langbtn" href="${L.alt}" lang="${L.altLang}" hreflang="${L.altLang}">${L.altLabel}</a>${k}<span id="shared" hidden>${S.copied}</span><button type="button" class="txtbtn sharebtn" id="share">${S.share}</button></div>`);
  const shareJs=`<script>
(function(){var b=document.getElementById('share'),n=document.getElementById('shared');if(!b)return;
b.addEventListener('click',function(){var u=location.href.split('#')[0],d={title:${JSON.stringify(L.T)},text:${JSON.stringify(S.share_text)},url:u};
 function done(){n.hidden=false;setTimeout(function(){n.hidden=true},2200)}
 if(navigator.share&&matchMedia('(pointer:coarse)').matches){navigator.share(d).catch(function(){});return}
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(done,function(){window.prompt(${JSON.stringify(S.copy_prompt)},u)})}else window.prompt(${JSON.stringify(S.copy_prompt)},u)})})();
</script>
<script>
(function(){var b=document.getElementById('play'),sent=false;if(!b)return;b.addEventListener('click',function(){if(sent||typeof gtag!=='function')return;sent=true;gtag('event','map_play')})})();
</script>`;
  const out='<!doctype html>\n'+L.html+'\n<head>\n'+meta+head+'</head>\n<body>\n'+body+shareJs+'\n</body>\n</html>\n';
  if(/\{\{\w+\}\}/.test(out)||out.includes('prefers-color-scheme')||out.includes('—'))throw new Error('check failed: placeholder, dark mode or em dash in '+lang);
  const f=here(L.out);fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f,out);
  console.log('wrote',path.relative(here('../..'),f),out.length);
}
build('en');build('he');
