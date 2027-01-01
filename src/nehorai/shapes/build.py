"""Draft builder: page.html + strings.json + data.json -> draft.html (Hebrew only for now, Yonatan 1 Jan 2027).
No site mode yet: it needs English text, head() from ../../i18n.py and his go. python3 build.py"""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open('strings.json',encoding='utf8')); lang='he'
s=dict(S[lang]); js=json.dumps(s,ensure_ascii=False)
s.update(lang=lang,dir='rtl',home='https://yonatanback.com/he/',share='https://yonatanback.com/shapes/')
p=open('page.html',encoding='utf8').read()
p=p.replace('/*FONTS*/','<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;900&amp;family=Assistant:wght@400;600;800&amp;display=swap" rel="stylesheet">')
p=re.sub(r'\{\{(\w+)\}\}',lambda m:s[m[1]],p)
p=p.replace('/*DATA*/',open('data.json',encoding='utf8').read(),1).replace('/*STR*/',js,1)
open('draft.html','w',encoding='utf8').write(p); print('draft.html',len(p)//1024,'KB')
