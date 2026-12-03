# Renders windsurf/card.png (English share image and English home row), 1200x630, from the built English page.
# The Hebrew preview.png is unchanged (made earlier from og.html in the working folder).
# usage: python3 src/windsurf/og_en.py [fontsource dir]   (run build.py first; needs playwright)
import asyncio, base64, os, sys, http.server, threading, functools
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, '..', '..')
FD = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fonts/node_modules/@fontsource/'
def face(fam, pkg, w, sub='latin'):
    b = base64.b64encode(open(f'{FD}{pkg}/files/{pkg}-{sub}-{w}-normal.woff2', 'rb').read()).decode()
    return '@font-face{font-family:"%s";font-weight:%s;src:url(data:font/woff2;base64,%s)}' % (fam, w, b)
FF = face('Secular One', 'secular-one', 400) + ''.join(face('Heebo', 'heebo', w) for w in (400, 500, 700, 900)) + ''.join(face('IBM Plex Mono', 'ibm-plex-mono', w) for w in (500, 600))
CSS = FF + '''
.top .back,.lede,.ctl,.thesis,.key,figcaption,main,.tip{display:none!important}
.hero{padding:40px 48px 0!important;border:0!important}.hero-in{max-width:none!important;gap:10px!important}
.top{justify-content:flex-start!important}.hero .eyebrow{font-size:18px!important;text-transform:uppercase;letter-spacing:.1em}
.hero h1{font:900 82px/1 Heebo!important;color:#fff}
.stage{margin:4px -30px 0 -12px;border:0!important;padding:10px 0 0!important}'''
async def main():
    os.chdir(ROOT)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8799), functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        await pg.route('**/fonts.googleapis.com/**', lambda r: r.abort()); await pg.route('**/googletagmanager.com/**', lambda r: r.abort())
        await pg.goto('http://127.0.0.1:8799/windsurf/en/'); await pg.add_style_tag(content=CSS)
        await pg.evaluate("document.querySelector('.hero .eyebrow').textContent='Israeli Olympic windsurfing · 1992-2026 · a data story';document.querySelector('.hero h1').innerHTML='The Best Team Ever?<br>Half of It.';dispatchEvent(new Event('resize'))")
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.screenshot(path=os.path.join(ROOT, 'windsurf', 'card.png')); await b.close()
    srv.shutdown(); print('ok windsurf/card.png')
asyncio.run(main())
