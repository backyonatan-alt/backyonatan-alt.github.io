# Builds the bus line story in two languages from one template. Data comes from prep.py (../../busline/data).
# python3 src/busline/build.py       -> draft/index.html (Hebrew) and draft/en/index.html, no analytics. Open through a local server.
# python3 src/busline/build.py site  -> busline/index.html and busline/en/index.html. Going live needs Yonatan's go.
import json,os,sys,shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from i18n import fill,head
SITE=sys.argv[1:]==['site']; U='https://yonatanback.com/busline/'
STR=json.load(open('strings.json',encoding='utf8')); tpl=open('page.html',encoding='utf8').read()
assert set(STR['he'])==set(STR['en']),set(STR['he'])^set(STR['en'])
DESC={'he':'הקלידו מספר קו וגלו כמה פעמים שני אוטובוסים שלו מגיעים יחד, איפה במסלול זה קורה, וכמה הנסיעה מתארכת ב-5 אחר הצהריים.',
      'en':'Type your bus line and see how often two of its buses come together, where on the route it happens, and how much longer the ride takes at 5 PM.'}
OUT='../../busline' if SITE else 'draft'
for lang in ('he','en'):
    he=lang=='he'; s=STR[lang]
    meta=head(s['title'],DESC[lang],U if he else U+'en/',U,U+'en/',U+('preview.png' if he else 'card.png'),'he_IL' if he else 'en_US','#ffd200') if SITE else '<meta name="claude:search" content="A page where a reader types a bus line number and sees how often its buses arrive in pairs, where on the route, one real morning, and the trip time at 5 PM.">'
    p=tpl.replace('{{meta}}',meta).replace('{{home}}',('/he/' if he else '/')).replace('{{data}}','data/' if he else '../data/').replace('{{proto}}','' if SITE else f'<span>{s["draft"]}</span>')
    p=fill(p,s,lang,'rtl' if he else 'ltr',('en/' if he else '../')+('' if SITE else 'index.html'),'en' if he else 'he','English' if he else 'עברית')
    f=f'{OUT}/index.html' if he else f'{OUT}/en/index.html'
    os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'w',encoding='utf8').write(p); print(f,len(p))
if not SITE: shutil.rmtree('draft/data',ignore_errors=True); shutil.copytree('../../busline/data','draft/data')
# python3 src/busline/build.py preview -> also draft/preview.html and draft/preview-en.html with the data inside, for a review link
if sys.argv[1:]==['preview']:
    import glob
    D={os.path.basename(f):json.load(open(f,encoding='utf8')) for f in glob.glob('draft/data/*.json')}
    shim='<script>const PREVIEW='+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';window.fetch=u=>Promise.resolve({ok:true,json:async()=>PREVIEW[u.split("/").pop()]||{}});</script>\n<script>\nconst L_='
    for a,b,x,y in (('index.html','preview.html','en/index.html','preview-en.html'),('en/index.html','preview-en.html','../index.html','preview.html')):
        p=open('draft/'+a,encoding='utf8').read(); assert p.count('<script>\nconst L_=')==1
        p=p.replace('<script>\nconst L_=',shim).replace(f'href="{x}"',f'href="{y if y!="preview.html" else "index.html"}"'); open('draft/'+b,'w',encoding='utf8').write(p)
