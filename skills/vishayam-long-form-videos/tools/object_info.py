#!/usr/bin/env python3
"""Object infographics: a shop bill, a weighing scale, a cut note, a leaking pot, an iceberg, coin towers, phone messages, snakes and ladders.
  python tools/object_info.py stills spec.json     spec_stills.jpg: 4 moments, full screen (left) and in the box beside the presenter (right). LOOK at it
  python tools/object_info.py render spec.json     -> engine/clips/obj_<spec>/ (full screen) and obj_<spec>_box/ (used by itself when the presenter is there)
  python tools/object_info.py types                example data for every type (samples/objects/*.json)
Play it: INFO = {line: ('clip3d', 'L1', dict(name='obj_<spec>'))}. The heading comes from HD; never write it into the spec.
Totals, balances and what is left are calculated here from the items, so they always add up. "at" = the spoken second of every item, counted from the
scene start; "total_at" = the second of the total; "dur" = scene length in seconds; "example": true only when the numbers are not from the script."""
import base64, io, json, os, pathlib, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')


def main():
    if len(sys.argv) == 2 and sys.argv[1] == 'types':
        for f in sorted((ROOT / 'samples/objects').glob('*.json')): print(f.name, f.read_text(encoding='utf-8').strip())
        return
    if len(sys.argv) != 3 or sys.argv[1] not in ('stills', 'render'): raise SystemExit(__doc__)
    from playwright.sync_api import sync_playwright, Error
    path = pathlib.Path(sys.argv[2]); spec = json.loads(path.read_text(encoding='utf-8')); stem = path.stem
    html = (f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:An;src:url("{(ROOT / "kit2d/anton.ttf").as_uri()}")}}</style><canvas id="c" width="1920" height="1080"></canvas><script>'
            + (ROOT / 'kit2d/objects.js').read_text(encoding='utf-8') + "\ndocument.fonts.load('50px An').then(()=>window.ready=true)</script>")
    page = pathlib.Path(os.environ.get('TMPDIR', '/tmp')) / f'object_{os.getpid()}.html'; page.write_text(html, encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None, args=['--no-sandbox', '--allow-file-access-from-files']); pg = b.new_page()
        pg.goto(page.as_uri()); pg.wait_for_function('window.ready')
        def get(t, box):
            try: return base64.b64decode(pg.evaluate('([s,t,b])=>frame(s,t,b)', [spec, t, box]).split(',')[1])
            except Error as e: raise SystemExit('PROBLEM: ' + str(e).splitlines()[0].replace('Page.evaluate: ', ''))
        tm = pg.evaluate('s=>times(s)', spec); dur = float(spec.get('dur', tm['end'] + 3))
        if dur < tm['end'] + 1.2: print(f'WARNING: the total comes at {tm["end"]:.1f} s but the scene ends at {dur:.1f} s: give it at least 1.2 s more, or earlier "at" times')
        for box in (False, True): get(dur, box)
        bad = pg.evaluate('problems()')
        if bad: raise SystemExit('PROBLEM: ' + ' | '.join(bad))
        if sys.argv[1] == 'stills':
            S = Image.new('RGB', (1280, 4 * 366), 'white')
            for i, q in enumerate((.25, .5, .75, 1)):
                for j, box in enumerate((False, True)): S.paste(Image.open(io.BytesIO(get(dur * q, box))).resize((636, 358), Image.LANCZOS), (j * 642, i * 366))
            S.save(f'{stem}_stills.jpg', quality=92); print('->', f'{stem}_stills.jpg  (LOOK at it)')
        else:
            for box in (False, True):
                out = ROOT / 'engine/clips' / (f'obj_{stem}' + ('_box' if box else '')); out.mkdir(parents=True, exist_ok=True)
                for f in out.glob('*.jpg'): f.unlink()
                for i in range(int(dur * 24)):
                    d = get(i / 24, box)
                    if box: im = Image.open(io.BytesIO(d)).resize((1068, 601), Image.LANCZOS).crop((0, 6, 1068, 594)); im.save(out / f'{i:04d}.jpg', quality=92)
                    else: (out / f'{i:04d}.jpg').write_bytes(d)
                (out / 'meta.json').write_text(json.dumps(dict(type=spec['type'], **tm))); print('->', out)
        b.close()
    page.unlink()


if __name__ == '__main__': main()
