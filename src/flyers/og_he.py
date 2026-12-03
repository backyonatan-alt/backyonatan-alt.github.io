# Renders flyers/he/preview.png (Hebrew share image), 1200x630, in the style of the English preview.png:
# the title over the all-flights map, taken from the built Hebrew page so the map labels are in Hebrew.
# usage: python3 src/flyers/og_he.py [fontsource dir] [d3.min.js]   (run build.py first; needs playwright)
import asyncio, base64, os, sys, http.server, threading, functools
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, '..', '..')
FD = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fonts/node_modules/@fontsource/'
D3 = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/fonts/node_modules/d3/dist/d3.min.js'
def face(fam, pkg, w, sub):
    b = base64.b64encode(open(f'{FD}{pkg}/files/{pkg}-{sub}-{w}-normal.woff2', 'rb').read()).decode()
    return '@font-face{font-family:"%s";font-weight:%s;src:url(data:font/woff2;base64,%s)}' % (fam, w, b)
FF = ''.join(face('Heebo', 'heebo', 900, s) for s in ('hebrew', 'latin')) + ''.join(face('IBM Plex Mono', 'ibm-plex-mono', 600, s) for s in ('latin',))
async def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8798), functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        m = await b.new_page(viewport={'width': 900, 'height': 900}, device_scale_factor=2)
        await m.route('**/d3.min.js', lambda r: r.fulfill(path=D3, content_type='application/javascript'))
        await m.route('**/fonts.googleapis.com/**', lambda r: r.abort()); await m.route('**/googletagmanager.com/**', lambda r: r.abort())
        await m.goto('http://127.0.0.1:8798/flyers/he/'); await m.add_style_tag(content=FF + '#allStage .legend{display:none}')
        await m.wait_for_timeout(800)
        shot = await (await m.query_selector('#map3')).screenshot(); await m.close()
        uri = 'data:image/png;base64,' + base64.b64encode(shot).decode()
        html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FF}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#0b1526;overflow:hidden;position:relative}}
img{{position:absolute;left:160px;top:104px;width:880px}}
h1{{position:absolute;right:24px;top:6px;font:900 96px/1.05 Heebo;color:#e8edf7}}
</style></head><body><img src="{uri}"><h1>נוסעים מתמידים</h1></body></html>'''
        pg = await b.new_page(viewport={'width': 1200, 'height': 630}); await pg.set_content(html)
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        out = os.path.join(ROOT, 'flyers', 'he', 'preview.png'); await pg.screenshot(path=out); await b.close()
    srv.shutdown(); print('ok', os.path.relpath(out, ROOT))
asyncio.run(main())
