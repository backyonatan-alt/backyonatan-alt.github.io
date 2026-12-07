# Shared helper for the two-language builds (winter, windsurf, geddes, flyers, sports).
# fill(): puts one language's strings into a page template: {{key}} placeholders, /*STR*/null for the JS strings object.
# head(): the share tags, hreflang pair and GA tag for one language version.
import json, html as E

def fill(page, S, lang, dir_, alt_href, alt_lang, alt_label):
    page = page.replace('/*STR*/null', json.dumps(S, ensure_ascii=False))
    for k, v in S.items():
        if isinstance(v, str):
            page = page.replace('{{' + k + '}}', v)
    page = page.replace('{{lang}}', lang).replace('{{dir}}', dir_)
    page = page.replace('{{alt_href}}', alt_href).replace('{{alt_lang}}', alt_lang).replace('{{alt_label}}', alt_label)
    left = [l for l in page.split('\n') if '{{' in l and '}}' in l]
    assert not left, left[:3]
    return page

def head(title, desc, url, url_he, url_en, img, locale, theme=None):
    t, d = E.escape(title), E.escape(desc)
    return f'''<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="he" href="{url_he}">
<link rel="alternate" hreflang="en" href="{url_en}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{locale}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{img}">
''' + (f'<meta name="theme-color" content="{theme}">\n' if theme else '') + '''<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>
<!-- More stories block (src/more/more.js, copied to /more.js) -->
<script src="/more.js" defer></script>
<!-- Site icon (favicon.svg, favicon.ico, apple-touch-icon.png at the site root) -->
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
'''
