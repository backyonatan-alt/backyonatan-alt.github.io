"""Builds the name types story in two languages: page.html + strings.json + data.json (names_en.py for the English page).
  python3 build.py        -> draft.html (Hebrew), draft-en.html: local previews, no analytics
  python3 build.py site   -> nametypes/index.html (Hebrew, the original) and nametypes/en/index.html"""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'../..')
from i18n import head
from names_en import NAMES
# the Nehorai page's search files: loaded from there on the site, carried inside the drafts
EMB='{'+','.join(f'"{f[:-5]}":'+open('../names/'+f,encoding='utf8').read() for f in sorted(os.listdir('../names')) if f[0].isdigit())+'}'
SITE=sys.argv[1:]==['site']; U='https://yonatanback.com/nametypes/'
STR=json.load(open('strings.json',encoding='utf8')); tpl=open('page.html',encoding='utf8').read(); data=open('data.json',encoding='utf8').read()
DESC={'he':'פגשתם קרן? אפשר לנחש בת כמה היא. פגשתם דוד? אין לכם מושג. 659 שמות נפוצים בישראל, שש צורות: בדקו איזו מהן של השם שלכם.',
 'en':'Meet an Israeli called Keren and you can guess her age. Meet a David and you have no idea. 659 common names in Israel sorted into six shapes: check yours.'}
FONTS='<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;900&amp;family=Assistant:wght@400;600;800&amp;display=swap" rel="stylesheet">'
for lang in('he','en'):
    he=lang=='he'; s=dict(STR[lang]); js=json.dumps(s,ensure_ascii=False); url=U if he else U+'en/'
    s.update(names_url='../nehorai/names/' if he else '../../nehorai/names/',lang=lang,dir='rtl' if he else 'ltr',col='166px' if he else '200px',share=url,other='en' if he else 'he',other_label='English' if he else 'עברית',
      home=('../he/' if he else '../../') if SITE else 'https://yonatanback.com/'+('he/' if he else ''),other_href=('en/' if he else '../') if SITE else ('draft-en.html' if he else 'draft.html'))
    p=tpl.replace('/*FONTS*/',FONTS); p=re.sub(r'\{\{(\w+)\}\}',lambda m:s[m[1]],p)
    p=re.sub(r'<meta name="claude:search"[^>]*>\n','',p)
    if SITE:
        p=p.replace(f'<span class="proto">{s["draft"]}</span>\n','')
        t=f'<title>{s["title"]}</title>\n'; assert t in p; p=p.replace(t,t+head(s['title'],DESC[lang],url,U,U+'en/',U+('preview.png' if he else 'card.png'),'he_IL' if he else 'en_US','#ffffff'),1)
    p=p.replace('/*EMB*/','null' if SITE else EMB,1).replace('/*DATA*/',data,1).replace('/*STR*/',js,1).replace('/*NE*/',json.dumps({} if he else NAMES,ensure_ascii=False),1)
    out=('../../../nametypes/' if he else '../../../nametypes/en/')+'index.html' if SITE else 'draft.html' if he else 'draft-en.html'
    os.makedirs(os.path.dirname(out) or '.',exist_ok=True); open(out,'w',encoding='utf8').write(p); print(out,len(p)//1024,'KB')
