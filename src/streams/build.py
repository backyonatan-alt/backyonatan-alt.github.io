# python3 src/streams/build.py        -> src/streams/draft.html (local preview with a draft badge, data inlined)
# python3 src/streams/build.py site   -> streams/index.html (GA tag, share tags, no badge)
import os, sys
h = os.path.dirname(os.path.abspath(__file__))
r = lambda p: open(os.path.join(h, p), encoding='utf-8').read()
page = r('page.html').replace('/*DATA*/null', r('data.json')).replace('/*MAP*/null', r('../settlements/map.json'))
TITLE = 'לאן הולך הגשם שלכם?'
DESC = 'געו בכל נקודה במפה וראו לאן המים זורמים ממנה. כמעט חצי משטח הארץ לא מתנקז לים התיכון אלא פנימה, אל ים המלח.'
if len(sys.argv) > 1 and sys.argv[1] == 'site':
    head = '''<meta name="description" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:image" content="https://yonatanback.com/streams/preview.png">
<meta property="og:url" content="https://yonatanback.com/streams/">
<meta property="og:type" content="article">
<meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>''' % (DESC, TITLE, DESC)
    page = page.replace('<!--HEAD-->', head).replace('<!--DRAFT-->', '')
    out = os.path.join(h, '..', '..', 'streams', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
else:
    page = page.replace('<!--HEAD-->', '').replace('<!--DRAFT-->', '<span class="proto">טיוטה. לא פורסם.</span>')
    out = os.path.join(h, 'draft.html')
open(out, 'w', encoding='utf-8').write(page)
print('wrote', os.path.normpath(out), len(page) // 1024, 'KB')
