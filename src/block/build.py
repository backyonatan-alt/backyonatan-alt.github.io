# python3 src/block/build.py        -> src/block/draft.html (local preview with a draft badge)
# python3 src/block/build.py site   -> block/index.html (GA tag, share tags, no badge)
import sys, os, re
here = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(here, 'page.html'), encoding='utf-8').read()
core = open(os.path.join(here, 'core.js'), encoding='utf-8').read()
core = re.sub(r"if\(typeof module.*\n", "", core)
page = page.replace('/*CORE*/', core + open(os.path.join(here, 'basemap.js'), encoding='utf-8').read()).replace('/*ENGINE*/', open(os.path.join(here, 'engine.js'), encoding='utf-8').read())
DESC = 'קינג ג\'ורג\' בתל אביב נהיה חד-סטרי, וחצי מרחוב שמשון הגיבור התהפך. סימולציה של בלוק תל אביבי אחד, לפני ואחרי.'
if len(sys.argv) > 1 and sys.argv[1] == 'site':
    head = '''<meta name="description" content="%s">
<meta property="og:title" content="הפכו כיוון של חצי רחוב. זה עזר?">
<meta property="og:description" content="%s">
<meta property="og:image" content="https://yonatanback.com/block/preview.png">
<meta property="og:url" content="https://yonatanback.com/block/">
<meta property="og:type" content="article">
<meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>''' % (DESC, DESC)
    page = page.replace('<!--HEAD-->', head).replace('<!--DRAFT-->', '')
    out = os.path.join(here, '..', '..', 'block', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
else:
    page = page.replace('<!--HEAD-->', '').replace('<!--DRAFT-->', '<div class="draft">טיוטה. לא פורסם.</div>')
    out = os.path.join(here, 'draft.html')
open(out, 'w', encoding='utf-8').write(page)
print('wrote', os.path.normpath(out))
