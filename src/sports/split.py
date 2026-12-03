# Builds the three sports articles in English and Hebrew from one combined source.
#   /moneyball/, /moreyball/, /expected-goals/        English
#   /moneyball/he/, /moreyball/he/, /expected-goals/he/  Hebrew (RTL, metric units)
# Run: python3 src/sports/split.py
# sports-analytics-by-the-numbers.html is the template: {{key}} placeholders in the HTML, L_.key lookups in the JS.
# strings.json holds the text: <lang>.shared (JS text for all three), <lang>.<sport>.meta (title, share text),
# .page (the {{key}} text of the HTML) and .js (chart labels, tooltips, tiles, table headers, buttons).
# Data in the JS stays as it is; the Hebrew page converts feet to metres with L_.uf.
import re, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from i18n import fill, head
src = open(os.path.join(HERE, 'sports-analytics-by-the-numbers.html'), encoding='utf8').read()
STR = json.load(open(os.path.join(HERE, 'strings.json'), encoding='utf8'))
REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
BASE = 'https://yonatanback.com/'
si = src.find('<style>'); se = src.find('</style>'); sc = src.find('<script>'); sce = src.rfind('</script>')
fonts = re.search(r'<link rel="stylesheet" href="https://fonts[^>]+>', src).group(0)
style = src[si:se] + '\n.nextup a{font-family:var(--display);font-weight:800;font-size:22px;text-transform:uppercase;padding:12px 18px;background:var(--ink);color:var(--bg);text-decoration:none}\n.nextup a.home{background:transparent;color:var(--ink);border:2px solid var(--ink);padding:10px 16px}\n[hidden]{display:none!important}\n@media (max-width:520px){.hero{padding-block:22px 26px}.hero .lede{font-size:17px}.board table{min-width:0}.board th,.board td{padding:8px 7px}.board td{font-size:15px}.board th{font-size:9.5px;letter-spacing:.05em}.series{margin-bottom:18px}.innings{font-size:12px}}\n</style>'
# Hebrew only: Heebo for Hebrew letters, mirrored borders and alignments, no chapter numbers,
# charts, sliders, formulas and the game strip stay left to right.
RTL_CSS = '''<style>
html[dir=rtl]{--body:"Heebo","IBM Plex Sans",system-ui,sans-serif;--mono:"IBM Plex Mono","Heebo",ui-monospace,monospace;--display:"Big Shoulders Display","Heebo","Arial Narrow",sans-serif}
[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] h3{font-weight:900;letter-spacing:0;line-height:1.08}
[dir=rtl] .hero h1{line-height:1}
[dir=rtl] .kicker,[dir=rtl] .inn-tag,[dir=rtl] .axl,[dir=rtl] .series,[dir=rtl] .board th,[dir=rtl] table.data th,[dir=rtl] .readout small,[dir=rtl] .swap h4,[dir=rtl] .tagp,[dir=rtl] .brief .meta{letter-spacing:0}
[dir=rtl] .inn-no,[dir=rtl] .innings b,[dir=rtl] .inn-tag:empty{display:none}
[dir=rtl] .board th,[dir=rtl] .board td,[dir=rtl] table.data th,[dir=rtl] table.data td,[dir=rtl] .barrow .v,[dir=rtl] .kv b{text-align:left}
[dir=rtl] .board td:first-child,[dir=rtl] .board th:first-child,[dir=rtl] table.data th:first-child,[dir=rtl] table.data td:first-child,[dir=rtl] [id$="t-table"] th:nth-child(2),[dir=rtl] [id$="t-table"] td:nth-child(2){text-align:right}
[dir=rtl] .formula{border-left:0;border-right:4px solid var(--gold);direction:ltr;text-align:left}
[dir=rtl] .brief{border-left:1px solid var(--line);border-right:5px solid var(--gold)}
[dir=rtl] .legend i{margin-right:0;margin-left:6px}
[dir=rtl] .tagp{margin-left:0;margin-right:6px}
[dir=rtl] .ul{padding-left:0;padding-right:20px}
[dir=rtl] .chart,[dir=rtl] svg,[dir=rtl] input[type=range],[dir=rtl] .strip{direction:ltr}
[dir=rtl] .strip .g{direction:rtl;text-align:right}
[dir=rtl] .readout .big,[dir=rtl] .stat b,[dir=rtl] .barrow .v,[dir=rtl] .kv b,[dir=rtl] td,[dir=rtl] th,[dir=rtl] .sliders label b,[dir=rtl] .g b{unicode-bidi:plaintext}
[dir=rtl] .board td{white-space:nowrap}
[dir=rtl] svg text{unicode-bidi:plaintext}
[dir=rtl] .kicker,[dir=rtl] .inn-tag,[dir=rtl] .innings,[dir=rtl] .series,[dir=rtl] .fig-note,[dir=rtl] .readout small,[dir=rtl] .sliders label,[dir=rtl] .row label,[dir=rtl] .swap h4,[dir=rtl] .tagp,[dir=rtl] .brief .meta,[dir=rtl] .board th,[dir=rtl] table.data th,[dir=rtl] .controls button,[dir=rtl] .axl,[dir=rtl] #tip,[dir=rtl] .g,[dir=rtl] .pbtn,[dir=rtl] select{font-family:"Heebo",var(--mono)}
@media (max-width:520px){[dir=rtl] .board td{font-size:14px}}
</style>'''
HE_FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600;700;900&display=swap">'
body = src[se+8:sc]; js = src[sc+8:sce]; L = js.split('\n')
STARTS = [i for i, l in enumerate(L) if l.startswith('(function(){const root=document.getElementById("sport-')]
END = next(i for i, l in enumerate(L) if l.startswith('const SP='))
shared = '\n'.join(L[:STARTS[0]])
def block(key):
    a = next(i for i in STARTS if 'sport-%s"' % key in L[i]); j = STARTS.index(a)
    b = STARTS[j+1] if j+1 < len(STARTS) else END
    return '\n'.join(L[a:b]).rstrip()
SLUG = {'mlb': 'moneyball', 'nba': 'moreyball', 'soc': 'expected-goals'}
icon = "data:image/svg+xml," + __import__('urllib.parse').parse.quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#0b4a35"/><circle cx="16" cy="16" r="8" fill="#efb21e"/></svg>')
for key, slug in SLUG.items():
    a = body.find('<div class="sport" data-sport="%s"' % key)
    nxt = body.find('<div class="sport"', a+10)
    seg0 = body[a:nxt if nxt > 0 else len(body)].rstrip()
    seg0 = seg0.replace(' id="sport-%s" hidden>' % key, ' id="sport-%s">' % key)
    for lang in ('en', 'he'):
        S = STR[lang]; M = S[key]['meta']
        url = BASE + slug + '/' + ('he/' if lang == 'he' else '')
        if lang == 'en':
            back, alt = '../', ('he/', 'he', 'עברית')
        else:
            back, alt = '../../he/', ('../', 'en', 'English')
        nav = '<nav class="series" aria-label="Site"><a href="%s">&larr; All stories</a><a href="{{alt_href}}" lang="{{alt_lang}}" hreflang="{{alt_lang}}">{{alt_label}}</a></nav>' % back
        seg, n1 = re.subn(r'<nav class="series"[^>]*>.*?</nav>', nav, seg0, count=1, flags=re.S)
        i = seg.rfind('<div class="wrap" style="padding-bottom:50px">'); assert n1 == 1 and i > 0
        seg = seg[:i] + '<div class="wrap" style="padding-bottom:50px"><div class="nextup"><a class="home" href="%s">&larr; All stories</a></div></div></div>' % back
        assert 'data-go' not in seg, key
        top = f'''<!doctype html>
<html lang="{lang}"{' dir="rtl"' if lang == 'he' else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{M['title']}</title>
''' + head(M['title'], M['desc'], url, BASE + slug + '/he/', BASE + slug + '/', url + 'preview.png',
           'he_IL' if lang == 'he' else 'en_US', '#0b4a35') + f'''<link rel="icon" href="{icon}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
''' + (HE_FONT + '\n' if lang == 'he' else '') + style + '\n' + (RTL_CSS + '\n' if lang == 'he' else '') + '''</head>
<body style="margin:0">
<div id="tip" hidden></div>
'''
        jsS = dict(S['shared']); jsS.update(S[key]['js'])
        script = (shared + '\n' + block(key)).replace('/*JS*/null', json.dumps(jsS, ensure_ascii=False).replace('</', '<\\/'))
        out = top + seg + '\n<script>' + script + '\n</script>\n</body>\n</html>\n'
        out = fill(out, S[key]['page'], lang, 'rtl' if lang == 'he' else 'ltr', *alt)
        assert '—' not in re.sub(r'<script>.*?</script>', '', out, flags=re.S) or lang == 'en', (slug, lang)
        d = f'{REPO}/{slug}' + ('/he' if lang == 'he' else '')
        os.makedirs(d, exist_ok=True)
        open(f'{d}/index.html', 'w', encoding='utf8').write(out)
        print(slug, lang, len(out))
