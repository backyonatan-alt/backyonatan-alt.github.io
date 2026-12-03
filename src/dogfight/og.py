# Renders the share image from the built page's hero (live 3D) at 1200x630.
# Run after build.py:  python3 src/dogfight/og.py he   -> dogfight/he/preview.png
#                      python3 src/dogfight/og.py en   -> dogfight/preview.png (only if you want to redo the English one)
# Needs: pip install playwright && playwright install chromium. Serves the repo on a local port.
import os, sys, asyncio, threading, functools, http.server
from playwright.async_api import async_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
PORT = 8799
HIDE = '.topnav,.hero nav{display:none!important}.hero-stage{height:630px!important}'

def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    h.log_message = lambda *a: None
    http.server.ThreadingHTTPServer(('127.0.0.1', PORT), h).serve_forever()

async def render(lang, route=None):
    path, out = ('/dogfight/he/', 'dogfight/he/preview.png') if lang == 'he' else ('/dogfight/', 'dogfight/preview.png')
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=swiftshader'])
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        if route:
            await pg.route('**/*', route)
        await pg.goto(f'http://localhost:{PORT}{path}', wait_until='load')
        await pg.add_style_tag(content=HIDE)
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(3500)
        await pg.screenshot(path=os.path.join(ROOT, out), clip={'x': 0, 'y': 0, 'width': 1200, 'height': 630})
        await b.close()
    print('wrote', out)

def main(route=None):
    threading.Thread(target=serve, daemon=True).start()
    for lang in sys.argv[1:] or ['he']:
        asyncio.run(render(lang, route))

if __name__ == '__main__':
    main()
