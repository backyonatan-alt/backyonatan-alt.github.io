# Builds the Geddes page from page.html + map_data.json + prices.json.
#   python3 src/geddes/build.py          writes src/geddes/draft.html (local preview with a draft badge, not committed)
#   python3 src/geddes/build.py site     writes geddes/index.html (GA tag, share tags, no badge)
# map_data.json is made by the scripts in scripts/ from OSM exports that are not in the repo (see README.md).
# prices.json is made by scripts/prices/model.py from data/deals.csv.
import os,sys
H=os.path.dirname(os.path.abspath(__file__))
rd=lambda f:open(os.path.join(H,f),encoding='utf-8').read()
page=rd('page.html').replace('/*DATA*/','var D='+rd('map_data.json')+';D.prices='+rd('prices.json')+';')
TITLE='חיפשתי גינה ללכת אליה עם הילדה. מצאתי כמה היא שווה'
DESC='ב-1925 הובטחה לכל בלוק בתל אביב גינה. 27 מתוך 64 קיבלו. מפה חיה של הבלוקים והגינות, ומה גינה שווה במחיר הדירה: 5.5% למי שגר ממש עליה, כלום למי שגר מטר אחרי.'
assert '<title>'+TITLE+'</title>' in page
if len(sys.argv)>1 and sys.argv[1]=='site':
    head='''<meta name="description" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:image" content="https://yonatanback.com/geddes/preview.png">
<meta property="og:url" content="https://yonatanback.com/geddes/">
<meta property="og:type" content="article">
<meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>'''%(DESC,TITLE,DESC)
    page=page.replace('<!--HEAD-->',head).replace('<!--DRAFT-->','')
    out=os.path.join(H,'..','..','geddes','index.html');os.makedirs(os.path.dirname(out),exist_ok=True)
else:
    page=page.replace('<!--HEAD-->','').replace('<!--DRAFT-->','<div class="draft">טיוטה. עוד לא באתר.</div>')
    out=os.path.join(H,'draft.html')
open(out,'w',encoding='utf-8').write(page)
print('wrote',os.path.normpath(out))
