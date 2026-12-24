"""clip_render.py PAGE SCENE SECONDS OUTDIR [still_t ...]
Renders a 2D (kit2d) scene page frame by frame in headless Chrome -> OUTDIR/0000.jpg ... at 24 fps.
The page must expose: async setup(name) and draw(t) -> JPEG dataURL, and set window.ready = true.
Subscribe card: clip_render.py kit2d/subscribe.html subscribe 6 ...  with CHANNEL="Name" in front, always (the channel picked for this video)"""
import sys, base64, os
from playwright.sync_api import sync_playwright
page, name, dur, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]; only = [float(x) for x in sys.argv[5:]]
if os.path.basename(page) == 'subscribe.html' and not os.environ.get('CHANNEL', '').strip(): raise SystemExit('put CHANNEL="Name" in front: the channel picked for this video')
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1100, 'height': 640}); pg.goto('file://' + os.path.abspath(page)); pg.wait_for_function('window.ready===true')
    pg.evaluate('n => window.CHANNEL = n', os.environ.get('CHANNEL', ''))   # kit2d/subscribe.html
    pg.evaluate(f"setup('{name}')")
    ts = only or [i / 24 for i in range(int(dur * 24) + 1)]
    for i, t in enumerate(ts):
        d = pg.evaluate(f'draw({t})'); open(f'{out}/{t}.jpg' if only else f'{out}/{i:04d}.jpg', 'wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
