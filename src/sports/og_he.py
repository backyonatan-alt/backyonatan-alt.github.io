# Renders the Hebrew share images <slug>/he/preview.png (1200x630) for the three sports articles:
# the top of the built Hebrew page, same framing as the English preview.png (nav hidden).
# usage: python3 src/sports/og_he.py [fontsource dir]   (run split.py first; needs playwright)
# Fonts come from local @fontsource packages (npm i @fontsource/heebo @fontsource/big-shoulders-display
# @fontsource/ibm-plex-sans @fontsource/ibm-plex-mono), because Google Fonts may be unreachable.
import asyncio, os, sys, http.server, threading, functools
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(H, '..', '..'))
FD = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fonts/node_modules/@fontsource/'
FAM = {'Heebo': ('heebo', [400, 500, 600, 700, 900], ['hebrew', 'latin']), 'Big Shoulders Display': ('big-shoulders-display', [600, 800, 900], ['latin']),
       'IBM Plex Sans': ('ibm-plex-sans', [400, 500, 600], ['latin']), 'IBM Plex Mono': ('ibm-plex-mono', [400, 500, 600], ['latin'])}
def css():
    out = []
    for fam, (pkg, ws, subs) in FAM.items():
        for w in ws:
            for s in subs:
                f = f'{pkg}/files/{pkg}-{s}-{w}-normal.woff2'
                rng = 'unicode-range:U+0590-05FF,U+200C-2010,U+2066-2069,U+20AA,U+FB1D-FB4F;' if s == 'hebrew' else ''
                out.append('@font-face{font-family:"%s";font-weight:%d;src:url(https://fonts.local/%s) format("woff2");%s}' % (fam, w, f, rng))
    return '\n'.join(out)
async def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8797), functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    C = css()
    async def route(r):
        u = r.request.url
        if 'fonts.googleapis.com' in u: await r.fulfill(body=C, content_type='text/css')
        elif 'fonts.local/' in u: await r.fulfill(path=FD + u.split('fonts.local/')[1], content_type='font/woff2')
        elif 'gstatic' in u or 'googletagmanager' in u: await r.abort()
        else: await r.continue_()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for slug in ('moneyball', 'moreyball', 'expected-goals'):
            pg = await b.new_page(viewport={'width': 1200, 'height': 630})
            await pg.route('**/*', route)
            await pg.goto(f'http://127.0.0.1:8797/{slug}/he/')
            await pg.add_style_tag(content='nav.series{display:none!important}.hero{padding-top:44px!important}')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            out = os.path.join(ROOT, slug, 'he', 'preview.png'); await pg.screenshot(path=out); await pg.close()
            print('ok', os.path.relpath(out, ROOT))
        await b.close()
    srv.shutdown()
asyncio.run(main())
