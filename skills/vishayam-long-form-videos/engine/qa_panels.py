"""Automatic panel QA (added 2026-12-20). Renders every infographic / 2D-scene PANEL of a plan at several times and checks:
  CLIP     text cut off by the edge of the box / panel it is drawn on
  EDGE     text closer than a safe margin to the panel border (or to the screen edge)
  OVERLAP  two different texts drawn over each other
  CORNER   a fill poking out past the panel's rounded corners (square corner over a curve)
  NUMBER   amounts written wrongly: dot used as separator (₹6.32.000); lakh/crore words in an infographic;
           a 6+ digit rupee amount in a 2D animation scene (those must be named: ₹6.32 lakh)
It also writes a contact sheet (qa_out/contact.png) with every problem boxed in red, so a human can look in one glance.
This is a help for the VISUAL RECHECK rule, not a replacement: still LOOK at real stills before every render.

Usage (from the engine folder):
    python qa_panels.py                              # runs samples/petrol_plan_data.py (worked example)
    python qa_panels.py my_plan_data.py              # a plan data file that defines INFO = {line: (kind, layout, kwargs)}
    python qa_panels.py my_plan_data.py --kinds teashop,ledger --out qa_out
Exit code 1 if any problem is found. Needs no character sprites and no audio (it stubs the presenter rig and makes a
silent 3 s /home/claude/work/engine/full.wav only if that file is missing)."""
import sys, os, re, types, wave, json, importlib.util, argparse, math

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# ---- environment stubs so the painters import without sprites/audio ----
os.environ['CHAR'] = 'H1'        # the stub below stands for the presenter
_h = types.ModuleType('host'); _h.prep = lambda *a, **k: ({}, {}, {}); _h.compose = lambda *a, **k: None
sys.modules.setdefault('host', _h)
AUD_DIR = '/home/claude/work/engine'
if not os.path.exists(AUD_DIR + '/full.wav'):
    os.makedirs(AUD_DIR, exist_ok=True)
    w = wave.open(AUD_DIR + '/full.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
    w.writeframes(b'\x00\x00' * 24000 * 3); w.close()

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import info, tnmap, forest2d, anim2d, info2   # noqa  (they register their painters on info, same order as in a plan; the money graphics are in anim2d)

PW, PH = info.PW, info.PH
TWOD = {'station', 'evap', 'moneyflow', 'teashop', 'lease', 'income', 'tiger', 'forest', 'noshot', 'bushrun', 'fog', 'quiet', 'forward'}
SKIP = {'clip3d', 'fullclip', 'globe', 'globe_land', 'usmap', 'tn_zoom'}
LOG = []          # text records for the painter being run
PANELS = []       # captured panels
_orig_text = ImageDraw.ImageDraw.text


def _rec_text(self, xy, text, fill=None, font=None, anchor=None, *a, **k):
    try:
        bb = self.textbbox(xy, str(text), font=font, anchor=anchor)
        LOG.append((self._image, self._image.size, str(text), bb))   # keep the image alive: python reuses id() of freed images
    except Exception:
        pass
    return _orig_text(self, xy, text, fill, font, anchor, *a, **k)


ImageDraw.ImageDraw.text = _rec_text


def _cap_show(cv, p, cx, cy, t, T0, delay=0.15, out_t=None):
    PANELS.append(p.copy()); PANELS_IDS.append(id(p))


def _cap_place(cv, im, cx, cy, **kw):
    if im.size == (PW, PH): PANELS.append(im.copy()); PANELS_IDS.append(id(im))
    return im.size


PANELS_IDS = []
for mod in (info, info2):
    mod.show = _cap_show
    mod.place = _cap_place


def corner_bad(p):
    """pixels fully opaque outside the panel's rounded outer shape (radius 36, inset 6): a fill poking out of a curve"""
    a = np.array(p.split()[3])
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle((5, 5, PW - 5, PH - 5), 38, fill=255)
    out = (np.array(m) == 0) & (a >= 200)
    # only look at the four corner squares
    cm = np.zeros_like(out); R = 60
    for ys, xs in ((slice(0, R), slice(0, R)), (slice(0, R), slice(PW - R, PW)), (slice(PH - R, PH), slice(0, R)), (slice(PH - R, PH), slice(PW - R, PW))):
        cm[ys, xs] = True
    return int((out & cm).sum())


def check_texts(kind, recs, panel_size_only=False):
    probs = []
    by_img = {}
    imgs = {}
    for im, size, txt, bb in recs:
        imgs.setdefault(id(im), im); by_img.setdefault((id(im), size), []).append((txt, bb))
    for (iid, size), items in by_img.items():
        w, h = size
        is_panel = size == (PW, PH)
        if w < 150 or h < 60: continue                      # tiny icons / badges: skip
        mx = 30 if is_panel else 8
        for txt, bb in items:
            x0, y0, x1, y1 = bb
            if x0 < 0 or y0 < 0 or x1 > w or y1 > h:
                probs.append(('CLIP', txt, bb, size))
            elif x0 < mx or y0 < mx or x1 > w - mx or y1 > h - mx:
                probs.append(('EDGE', txt, bb, size))
        seen = []
        for txt, bb in items:
            for t2, b2 in seen:
                if txt == t2: continue
                ix = min(bb[2], b2[2]) - max(bb[0], b2[0]); iy = min(bb[3], b2[3]) - max(bb[1], b2[1])
                if ix > 4 and iy > 4:
                    sm = min((bb[2] - bb[0]) * (bb[3] - bb[1]), (b2[2] - b2[0]) * (b2[3] - b2[1])) or 1
                    if ix * iy / sm > 0.2: probs.append(('OVERLAP', f'{txt!r} over {t2!r}', bb, size))
            seen.append((txt, bb))
    # numbers
    allt = [r[2] for r in recs]
    for s in allt:
        if re.search(r'₹\s*\d+\.\d+\.\d{3}', s): probs.append(('NUMBER', f'dot used as separator: {s!r}', None, None))
        if kind not in TWOD and re.search(r'\b(lakh|crore)\b', s, re.I) and re.search(r'₹\s*\d+(\.\d+)?\s*(lakh|crore)', s, re.I):
            probs.append(('NUMBER', f'infographic must show the full number, not lakh/crore: {s!r}', None, None))
        if kind in TWOD:
            for m in re.finditer(r'₹\s*([\d,]+)(?!\.\d)', s):
                digits = m.group(1).replace(',', '')
                if len(digits) >= 6 and not re.search(r'lakh|crore', s, re.I):
                    probs.append(('NUMBER', f'2D scene must name amounts from 1 lakh up (₹x lakh / crore): {s!r}', None, None))
    return probs


def load_plan(path):
    spec = importlib.util.spec_from_file_location('qa_plan', path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod


def run(plan_path, kinds=None, out='qa_out', ts=(0.7, 2.5, 5.0, 8.5, 13.0), T1=16.0):
    os.makedirs(out, exist_ok=True)
    mod = load_plan(plan_path)
    cv = Image.new('RGBA', (1920, 1080), (0, 0, 0, 255))
    results, tiles = [], []
    for line, ent in sorted(mod.INFO.items()):
        kind, layout = ent[0], ent[1]; kw = ent[2] if len(ent) > 2 else {}
        if kind in SKIP or (kinds and kind not in kinds): continue
        fn = getattr(info, kind, None)
        if fn is None: results.append((line, kind, [('SKIP', 'painter not found', None, None)])); continue
        probs = []; shot = None
        for t in ts:
            LOG.clear(); PANELS.clear(); PANELS_IDS.clear()
            try:
                fn(cv, t, 0.0, T1, 960, 540, **kw)
            except Exception as e:
                probs.append(('ERROR', f't={t}: {type(e).__name__}: {e}', None, None)); continue
            if not PANELS: probs.append(('SKIP', 'painter draws straight to the canvas (no panel captured)', None, None)); break
            p = PANELS[-1]
            if corner_bad(p) > 30: probs.append(('CORNER', f't={t}: fill pokes out of the rounded corners ({corner_bad(p)} px)', None, None))
            pr = check_texts(kind, list(LOG))
            for x in pr: probs.append((x[0], f't={t}: {x[1]}', x[2], x[3]))
            if t == ts[-2] or shot is None: shot = (p.copy(), [x for x in pr if x[2] and x[3] == (PW, PH)])
        # dedupe
        uniq, seen = [], set()
        for x in probs:
            k = (x[0], re.sub(r't=[\d.]+: ', '', x[1]))
            if k not in seen: seen.add(k); uniq.append(x)
        results.append((line, kind, uniq))
        if shot: tiles.append((line, kind, shot[0], shot[1], bool([u for u in uniq if u[0] not in ('SKIP',)])))
    # contact sheet
    if tiles:
        cols = 3; tw, th = 520, 294; rows = math.ceil(len(tiles) / cols)
        sheet = Image.new('RGB', (cols * tw, rows * (th + 26)), (20, 20, 28)); sd = ImageDraw.Draw(sheet)
        for i, (line, kind, p, bbs, bad) in enumerate(tiles):
            bg = Image.new('RGBA', (PW, PH), (10, 12, 30, 255)); bg.alpha_composite(p)
            d = ImageDraw.Draw(bg)
            for x in bbs: d.rectangle(x[2], outline=(255, 0, 0, 255), width=4)
            im = bg.convert('RGB').resize((tw, th)); x0 = (i % cols) * tw; y0 = (i // cols) * (th + 26)
            sheet.paste(im, (x0, y0 + 26))
            sd.text((x0 + 6, y0 + 4), f'line {line}  {kind}  ' + ('PROBLEM' if bad else 'ok'), fill=(255, 90, 90) if bad else (120, 230, 140), font=ImageFont.load_default())
        sheet.save(out + '/contact.png')
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('plan', nargs='?', default=os.path.join(HERE, '..', 'samples', 'petrol_plan_data.py'))
    ap.add_argument('--kinds', default=''); ap.add_argument('--out', default='qa_out')
    a = ap.parse_args()
    kinds = set(k for k in a.kinds.split(',') if k) or None
    res = run(a.plan, kinds, a.out)
    bad = 0
    for line, kind, probs in res:
        real = [p for p in probs if p[0] != 'SKIP']
        if real:
            bad += 1
            print(f'line {line:>4} {kind}:')
            for p in real[:8]: print('    ', p[0], p[1])
    skipped = [r for r in res if r[2] and all(p[0] == 'SKIP' for p in r[2])]
    print(f'\npanels checked: {len(res) - len(skipped)}  with problems: {bad}  skipped: {len(skipped)}  contact sheet: {a.out}/contact.png')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
