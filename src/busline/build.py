# python3 build.py -> draft.html (Hebrew). First look only: not a site page yet, no site mode, no English, no share tags.
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from i18n import fill
S=json.load(open('strings.json',encoding='utf8'))['he']; d=open('data.json',encoding='utf8').read()
p=fill(open('page.html',encoding='utf8').read(),S,'he','rtl','','','').replace('/*DATA*/null',d)
open('draft.html','w',encoding='utf8').write(p); print('draft.html',len(p))
