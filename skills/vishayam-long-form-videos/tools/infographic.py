#!/usr/bin/env python3
"""Infographics: real things and places that show the script line (vault, bus road, race, dosa, speedometer, bill, iceberg ...). All designs are in ONE file.
  python tools/infographic.py list [words]         the collection: what each design is for and its data; with words only the ones that fit ("loan years")
  python tools/infographic.py example TYPE         example data of one design
  python tools/infographic.py stills spec.json     spec_stills.jpg: 4 moments, full screen (left) and in the box beside the presenter (right). LOOK at it
  python tools/infographic.py render spec.json     -> engine/clips/obj_<spec>/ (full screen) and obj_<spec>_box/ (used by itself when the presenter is there)
  TEXT=mix in front of stills, render, example and test: Tamil + English words (only when he chose it)
  python tools/infographic.py test                 draws every design of the collection once, full screen and box
Fresh design: write it as <spec>.js beside <spec>.json (Object.assign(S,{newtype:{cam:[x,y,w,h],beat:[first,step],draw(t){...}}});), it is loaded by itself.
Then save it to the collection: tools/collection.py. The GitHub copy of the collection is used when it is here (tools/github_repo.py get), else the one in kit2d/.
Play it: INFO = {line: ('clip3d', 'L1', dict(name='obj_<spec>'))}. The heading comes from HD; never write it into the spec.
Totals, balances and what is left are calculated here from the items, so they always add up. "at" = the spoken second of every item, counted from the
scene start; "total_at" = the second of the total; "dur" = scene length in seconds; "example": true only when the numbers are not from the script."""
import base64, io, json, os, pathlib, re, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import mixtext as MT
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')



def store():
    """the folder with infographics.js and infographics.json: the GitHub copy if it is here, else kit2d/"""
    import github_repo as gh
    d = pathlib.Path(gh.folder()) / 'infographics'
    return d if (d / 'infographics.json').exists() and (d / 'infographics.js').exists() else ROOT / 'kit2d'


def book(): return json.loads((store() / 'infographics.json').read_text(encoding='utf-8'))


def main():
    a = sys.argv[1:]
    if a[:1] == ['list']:
        w = {q for q in re.findall(r'[a-z]+', ' '.join(a[1:]).lower()) if len(q) > 2}
        for k, v in book().items():
            if not w or any(q in (k + ' ' + v['use'] + ' ' + v.get('data', '')).lower() for q in w): print(f"{k}: {v['use']} | data: {v.get('data', '')}")
        return
    if a[:1] == ['example'] and len(a) == 2: v = book()[a[1]]; print(json.dumps(v['tamil'] if MT.MIX and 'tamil' in v else v['example'], ensure_ascii=False)); return
    if a != ['test'] and (len(a) != 2 or a[0] not in ('stills', 'render')): raise SystemExit(__doc__)
    from playwright.sync_api import sync_playwright, Error
    test = a == ['test']; path = None if test else pathlib.Path(a[1]); spec = {} if test else json.loads(path.read_text(encoding='utf-8')); stem = '' if test else path.stem
    fresh = path.with_suffix('.js') if path else None; MT.check(json.dumps(spec, ensure_ascii=False), str(path))
    html = (f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:An;src:url("{(ROOT / "kit2d/anton.ttf").as_uri()}")}}{MT.css()}</style><canvas id="c" width="1920" height="1080"></canvas><script>'
            + MT.js() + (store() / 'infographics.js').read_text(encoding='utf-8') + ('\n' + fresh.read_text(encoding='utf-8') if fresh and fresh.exists() else '') + "\n" + MT.ready() + ".then(()=>window.ready=true)</script>")
    page = pathlib.Path(os.environ.get('TMPDIR', '/tmp')) / f'infographic_{os.getpid()}.html'; page.write_text(html, encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None, args=['--no-sandbox', '--allow-file-access-from-files']); pg = b.new_page()
        pg.goto(page.as_uri()); pg.wait_for_function('window.ready')
        def get(t, box):
            try: return base64.b64decode(pg.evaluate('([s,t,b])=>frame(s,t,b)', [spec, t, box]).split(',')[1])
            except Error as e: raise SystemExit('PROBLEM: ' + str(e).splitlines()[0].replace('Page.evaluate: ', ''))
        if test:
            for k, v in book().items():
                spec = v['tamil'] if MT.MIX and 'tamil' in v else v['example']; d = pg.evaluate('s=>times(s)', spec)['end'] + 1.5
                for box in (False, True):
                    for q in (.3, .7, 1, 1.5): get(d * q, box)
                bad = pg.evaluate('problems()'); print(k, 'PROBLEM ' + ' | '.join(bad) if bad else 'ok')
            b.close(); page.unlink(); return
        tm = pg.evaluate('s=>times(s)', spec); dur = float(spec.get('dur', tm['end'] + 3))
        if dur < tm['end'] + 1.2: print(f'WARNING: the total comes at {tm["end"]:.1f} s but the scene ends at {dur:.1f} s: give it at least 1.2 s more, or earlier "at" times')
        for box in (False, True): get(dur, box)
        bad = pg.evaluate('problems()')
        if bad: raise SystemExit('PROBLEM: ' + ' | '.join(bad))
        if a[0] == 'stills':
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
                MT.mark(out); (out / 'meta.json').write_text(json.dumps(dict(type=spec['type'], text=MT.MODE, **tm))); print('->', out)
        b.close()
    page.unlink()


if __name__ == '__main__': main()
