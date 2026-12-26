"""M3's clothes and eyelids (user rule 2026-12-26). The drawing stays the same: only cloth pixels are recoloured, so the cut is always
an open jacket, a tee and long pants. Another dress shape (kurta, veshti, formal shirt) needs new pose pictures.
LOOKS: name -> [jacket, tee, pants], each None (keep) or ('plain', rgb) / ('stripe', rgb, stripe rgb) / ('check', rgb, dark rgb, thin line rgb).
A video can add its own: LOOKS['green'] = [...] in the plan data."""
import math
import cv2, numpy as np

LOOKS = {
    'olive': None,                                                                                     # the original clothes
    'navy':  [('plain', (36, 66, 128)), ('plain', (236, 236, 232)), ('plain', (176, 146, 104))],       # navy jacket, white tee, khaki pants
    'check': [('check', (178, 40, 44), (40, 34, 52), (240, 214, 160)), ('plain', (38, 40, 48)), None], # red checked shirt, black tee
    'teal':  [('plain', (20, 122, 120)), ('stripe', (240, 236, 224), (34, 58, 92)), ('plain', (62, 66, 76))],
    'black': [('plain', (52, 54, 64)), ('plain', (238, 176, 44)), ('plain', (58, 92, 148))],           # black jacket, yellow tee, blue jeans
}
ORDER = ['navy', 'check', 'teal', 'black', 'olive']



def plan(given, topics, shown, total):
    """which outfit from which line on. given = OUTFIT of the plan: with entries after line 0 it is used as it is. Otherwise up to 4 changes, only at topic
    changes [(line, start)], 60 s or more apart, chosen so that the longest-worn outfit takes the smallest share of his time `shown` [(t0, t1)] (goal: 30% or less)."""
    from itertools import combinations
    if any(k > 0 for k in given): return {0: ORDER[0], **given}
    first = given.get(0, ORDER[0]); order = [first] + [o for o in ORDER if o != first]
    on = lambda a, b: sum(max(0, min(b, y) - max(a, x)) for x, y in shown); best = None
    for n in range(0, min(4, len(topics)) + 1):
        for c in combinations(topics, n):
            cut = [0.0] + [t for _, t in c] + [total]
            if any(b - a < 60 for a, b in zip(cut, cut[1:])) and n: continue
            worst = max(on(a, b) for a, b in zip(cut, cut[1:]))
            if best is None or worst < best[0] - .02 * total: best = (worst, c)
    return {0: first, **{l: order[i + 1] for i, (l, _) in enumerate(best[1])}}


def _masks(rgb):
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV_FULL).astype(int); h, s, v = hsv[..., 0] * 360 / 255, hsv[..., 1], hsv[..., 2]
    r, g = rgb[..., 0].astype(int), rgb[..., 1].astype(int)
    return ((h > 34) & (h < 100) & (s > 34) & (v < 185) & (v > 22),
            ((h < 13) | (h > 345)) & (s > 135) & (v > 40) & (v < 200) & (r - g > 28),
            (h > 195) & (h < 260) & (s > 28) & (v > 28) & (v < 150))


def _soft(m, least):
    n, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    keep = np.isin(l, [i for i in range(1, n) if st[i, 4] >= least]).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(1 - keep, 8)                      # fill pin holes
    keep = np.maximum(keep, np.isin(l, [i for i in range(1, n) if st[i, 4] < 500]).astype(np.uint8))
    return cv2.GaussianBlur(cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), .8)


def _cloth(spec, h, w):
    kind, *p = spec; p = [np.array(c, np.float32) for c in p]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); base = np.ones((h, w, 3), np.float32) * p[0]
    if kind == 'check':
        g = 78; a = (.5 * ((x % g) < g * .42) + .5 * ((y % g) < g * .42))[..., None]; base = base * (1 - a) + p[1] * a
        for q in (x, y):
            t = (abs((q % g) - g * .71) < 2.2)[..., None] * .75; base = base * (1 - t) + p[2] * t
        base = cv2.GaussianBlur(base.astype(np.float32), (0, 0), .8)
    elif kind == 'stripe':
        t = cv2.GaussianBlur(((y % 46) < 15).astype(np.float32), (0, 0), .8)[..., None]; base = base * (1 - t) + p[1] * t
    return base


def recolor(rgb, alpha, look, top=0, ref=None, face=False):
    """rgb uint8 HxWx3 -> (recoloured copy, brightness of each cloth). Nothing above row `top` changes."""
    specs = LOOKS[look]; lum = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32); out = rgb.astype(np.float32); refs = []
    for i, m in enumerate(_masks(rgb)):
        m = m & (alpha > 10); m[:top] = False
        r = ref[i] if ref else float(np.median(lum[m])) if m.sum() > 50 else 60.0; refs.append(r)
        spec = specs[i] if specs else None
        if spec is None: continue
        mm = _soft(m, 60 if face else 15000 if i == 2 else 400)                      # pants are one big area: keeps the watch and phone as they are
        if i == 2: mm[:int(rgb.shape[0] * .40)] = 0
        k = lum / r; k = np.where(k < 1, k ** (1.0 if sum(spec[1]) < 450 else .75), 1 + (k - 1) * .7)[..., None]
        out = out * (1 - mm[..., None]) + np.clip(_cloth(spec, *lum.shape) * k, 0, 255) * mm[..., None]
    return np.clip(out, 0, 255).astype(np.uint8), refs


# ---- eyelids, drawn on the 624x576 M3 face (points in a 6x zoom of the eye area, origin 185,195)
EYES = [((262, 300), (436, 196), (602, 326), (440, 346)), ((948, 328), (1112, 196), (1288, 300), (1106, 346))]


def _curve(a, mid, b, n=60):
    a, mid, b = (np.array(v, float) for v in (a, mid, b)); c = 2 * mid - (a + b) / 2; t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * c + t * t * b


def lid(face, p):
    """face BGR float; p = how far the lid is down, 0 open .. 1 closed"""
    if p <= 0: return face
    x0, y0, w, h, z = 185, 195, 255, 105, 6
    c = cv2.resize(np.clip(face[y0:y0 + h, x0:x0 + w], 0, 255).astype(np.uint8), None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
    yy = np.mgrid[0:c.shape[0], 0:c.shape[1]][0]; g = np.clip((yy - 196) / 150., 0, 1)[..., None]
    skin = np.array([92, 138, 214.]) * (1 - g) + np.array([112, 162, 238.]) * g
    for a, top, b, bot in EYES:
        t = _curve(a, top, b); edge = t * (1 - p) + _curve(a, bot, b) * p
        m = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(m, [np.r_[t, edge[::-1]].astype(np.int32)], 255, cv2.LINE_AA)
        m = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7), np.uint8)), (0, 0), 3)[..., None] / 255.
        c = (c * (1 - m) + skin * m).astype(np.uint8)
        th = 6 + 17 * np.sin(np.pi * np.linspace(0, 1, len(edge))) ** .7; d = np.c_[0 * th, th / 2]
        cv2.fillPoly(c, [np.r_[edge - d, (edge + d)[::-1]].astype(np.int32)], (18, 18, 24), cv2.LINE_AA)
    out = face.copy(); out[y0:y0 + h, x0:x0 + w] = cv2.resize(c, (w, h), interpolation=cv2.INTER_AREA); return out
