"""Panel helpers, globe, maps, camera effects and the small gap widgets. The infographics are designs in kit2d/infographics.js (tools/infographic.py).
Each painter: fn(cv, t, T0, T1, cx, cy)  -> draws a panel (1100x620) centred at cx,cy with a pop-in."""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter
from engine import *   # noqa
from engine import _runs

PW, PH = 1100, 620
CARD = (14, 18, 48, 225)


def cl(x): return max(0.0, min(1.0, x))


def panel(): return Image.new('RGBA', (PW, PH), (0, 0, 0, 0))


def frame(col):
    p = panel(); d = ImageDraw.Draw(p)
    g = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle((6, 6, PW - 6, PH - 6), 36, outline=col + (200,), width=10)
    g = g.filter(ImageFilter.GaussianBlur(10)); p.alpha_composite(g)
    d.rounded_rectangle((8, 8, PW - 8, PH - 8), 36, fill=CARD, outline=col + (255,), width=5)
    return p, d


def show(cv, p, cx, cy, t, T0, delay=0.15, out_t=None):
    s = eout_back(cl((t - T0 - delay) / 0.5))
    if out_t is not None and t > out_t: s *= max(0.0, 1 - (t - out_t) / 0.25)
    if s < 0.03: return
    place(cv, p, cx, cy, scale=s)


_FIT = None
WORDS = {'DAYS LEFT': 'நாள் இருக்கு', 'HALF': 'பாதி', 'LET GO': 'போச்சு', 'AT THE END': 'கடைசில', 'WHO NOTICED?': 'யார் பாத்தா?', 'CASH': 'பணம்', 'UNBREAKABLE': 'உடையாது', 'COST': 'செலவு',
         'FAILED': 'தோல்வி', 'LAST MONEY LEFT': 'கடைசி பணம்'}      # fixed words of the small widgets, only with TEXT=mix
def ctext(d, xy, txt, size, col=WH, anchor='mm'):
    if MIX: txt = WORDS.get(txt, txt)
    if has_ta(txt) and anchor == 'mm':
        sz = int(max(size, 40 if _FIT else 0) * 0.95)
        while _FIT and sz > 18 and sum(f_.getlength(t_) for t_, f_ in _runs(txt, sz)) > _FIT: sz -= 1
        draw_mid(d, xy, txt, sz, col + (255,)); return
    if _FIT and anchor == 'mm':
        words = txt.split(' '); sz = size
        for _ in range(30):
            f = fnt(sz, has_ta(txt)); lines = []; cur = ''
            for w in words:
                tr = (cur + ' ' + w).strip()
                if d.textlength(tr, font=f) <= _FIT or not cur: cur = tr
                else: lines.append(cur); cur = w
            lines.append(cur)
            if max(d.textlength(l, font=f) for l in lines) <= _FIT: break
            sz = int(sz * 0.93)
        lh = sz * 1.08; y0 = xy[1] - lh * (len(lines) - 1) / 2
        for i, l in enumerate(lines): d.text((xy[0], y0 + i * lh), l, font=f, fill=col + (255,), anchor='mm')
        return
    if has_ta(txt):
        runs = _runs(txt, size); tw = sum(f_.getlength(t_) for t_, f_ in runs); x = xy[0] - tw / 2
        for t_, f_ in runs:
            d.text((x, xy[1]), t_, font=f_, fill=col + (255,), anchor='lm'); x += f_.getlength(t_)
        return
    d.text(xy, txt, font=fnt(size), fill=col + (255,), anchor=anchor)


def _chip(d, cx, cy, s=1.0, col=GR):
    for i in range(-3, 4):
        d.line((cx + i * 24 * s, cy - 95 * s, cx + i * 24 * s, cy - 70 * s), fill=YL + (255,), width=6); d.line((cx + i * 24 * s, cy + 70 * s, cx + i * 24 * s, cy + 95 * s), fill=YL + (255,), width=6)
        d.line((cx - 95 * s, cy + i * 24 * s, cx - 70 * s, cy + i * 24 * s), fill=YL + (255,), width=6); d.line((cx + 70 * s, cy + i * 24 * s, cx + 95 * s, cy + i * 24 * s), fill=YL + (255,), width=6)
    d.rounded_rectangle((cx - 72 * s, cy - 72 * s, cx + 72 * s, cy + 72 * s), 14, fill=(20, 26, 60, 255), outline=col + (255,), width=6)
    d.rounded_rectangle((cx - 38 * s, cy - 38 * s, cx + 38 * s, cy + 38 * s), 8, fill=col + (255,))
    ctext(d, (cx, cy), 'AI', int(40 * s), NV)


# ---------------------------------------------------------------- 7. rotating globe with connection arcs
_pts = None
def globe(cv, t, T0, T1, cx, cy):
    global _pts
    p, d = frame(CY)
    rr = random.Random(7)
    if _pts is None: _pts = [(rr.uniform(-55, 65), rr.uniform(-180, 180)) for _ in range(14)]
    R = 235; gx, gy = PW // 2, 315; ang = (t - T0) * 0.7
    d.ellipse((gx - R, gy - R, gx + R, gy + R), fill=(10, 20, 70, 255), outline=CY + (255,), width=5)
    def proj(lat, lon, lift=1.0):
        la = math.radians(lat); lo = math.radians(lon) + ang
        x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
        return gx + R * lift * x, gy - R * lift * y, z
    for lat in range(-60, 61, 30):
        seg = [proj(lat, lo) for lo in range(-180, 181, 6)]
        for a, b in zip(seg, seg[1:]):
            if a[2] > 0 and b[2] > 0: d.line((a[0], a[1], b[0], b[1]), fill=(40, 120, 200, 255), width=2)
    for lon in range(-180, 180, 30):
        seg = [proj(la, lon) for la in range(-80, 81, 5)]
        for a, b in zip(seg, seg[1:]):
            if a[2] > 0 and b[2] > 0: d.line((a[0], a[1], b[0], b[1]), fill=(40, 120, 200, 255), width=2)
    pairs = [(0, 5), (1, 8), (2, 11), (3, 9), (4, 12), (6, 13), (7, 10), (0, 9)]
    for n, (i, j) in enumerate(pairs):
        pr = cl(((t - T0) * 0.5 - n * 0.08) % 1.4)
        a = _pts[i]; b = _pts[j]
        prev = None
        steps = 28
        for s in range(steps + 1):
            f = s / steps
            if f > min(1.0, pr * 1.4): break
            lat = a[0] + (b[0] - a[0]) * f; lon = a[1] + (b[1] - a[1]) * f
            x, y, z = proj(lat, lon, 1 + 0.28 * math.sin(math.pi * f))
            if prev and z > -0.1 and prev[2] > -0.1: d.line((prev[0], prev[1], x, y), fill=YL + (255,), width=4)
            prev = (x, y, z)
    for lat, lon in _pts:
        x, y, z = proj(lat, lon)
        if z > 0: d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=MG + (255,), outline=WH + (255,), width=2)
    tags = [('ChatGPT', 90, 150, CY), ('AI PHOTOS', 840, 120, MG), ('AI EVERYWHERE', 830, 500, GR), ('NVIDIA CHIPS', 130, 500, YL)]
    for i, (s, x, y, c) in enumerate(tags):
        k = eout_back(cl((t - T0 - 0.8 - i * 0.35) / 0.4))
        if k > 0.03: ctext(d, (x + 60, y), s, int(38 * k), c)
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- camera effects (whole frame)
def camfx(cv, t, sc):
    cam = sc.get('cam')
    if not cam: return cv
    t0 = sc['t0']; t1 = sc['t1']; r = cl((t - t0) / max(0.5, t1 - t0))
    z = 1.0; dx = dy = 0.0
    if 'push' in cam: z *= 1 + cam['push'] * ease(r)
    if 'punch' in cam:
        q = (t - t0) / 0.55
        if 0 <= q < 1: z *= 1 + cam['punch'] * (1 - eout(q))
    if 'shake' in cam:
        q = (t - t0 - cam.get('delay', 0.0)) / 0.8
        if 0 <= q < 1:
            a = cam['shake'] * (1 - q) ** 1.5
            dx = a * (math.sin(t * 91) + 0.6 * math.sin(t * 53 + 1)); dy = a * (math.sin(t * 77 + 2) + 0.6 * math.sin(t * 61))
            z *= 1.035
    if z == 1.0 and dx == 0 and dy == 0: return cv
    im = cv.convert('RGB'); w = W / z; h = H / z
    x0 = (W - w) / 2 - dx * 0.5 + cam.get('fx', 0) * (z - 1) * W; y0 = (H - h) / 2 - dy * 0.5
    x0 = max(0, min(W - w, x0)); y0 = max(0, min(H - h, y0))
    return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR).convert('RGBA')


# ---------------------------------------------------------------- small gap widgets (280x340)
WW, WH_ = 290, 340


def wframe(col):
    p = Image.new('RGBA', (WW, WH_), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    g = Image.new('RGBA', (WW, WH_), (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle((6, 6, WW - 6, WH_ - 6), 30, outline=col + (200,), width=8)
    p.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)))
    d.rounded_rectangle((6, 6, WW - 6, WH_ - 6), 30, fill=CARD, outline=col + (255,), width=4)
    return p, d


def w_countdown(t, T0, d, p):
    r = ease(cl((t - T0 - 0.8) / 3.0)); v = int(round(30 * (1 - r)))
    d.arc((45, 40, 245, 240), -90, 270, fill=(70, 80, 140, 255), width=14)
    d.arc((45, 40, 245, 240), -90, -90 + 360 * (1 - r), fill=RD + (255,), width=14)
    ctext(d, (145, 140), str(v), 100, WH); ctext(d, (145, 285), 'DAYS LEFT', 40, RD)


def w_people(t, T0, d, p):
    r = cl((t - T0 - 0.8) / 1.5)
    for i in range(10):
        x = 62 + (i % 5) * 42; y = 90 + (i // 5) * 95
        gone = i >= 5 and r > (i - 5) / 5.0 * 0.9 + 0.05
        col = (90, 95, 130) if gone else GR
        d.ellipse((x - 13, y - 30, x + 13, y - 4), fill=col + (255,)); d.rounded_rectangle((x - 17, y - 1, x + 17, y + 42), 12, fill=col + (255,))
    ctext(d, (145, 250), 'HALF', 62, WH); ctext(d, (145, 305), 'LET GO', 40, RD)


def w_bonus(t, T0, d, p):
    c = (145, 130); s = 1 + 0.06 * math.sin((t - T0) * 5)
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = (88 if i % 2 == 0 else 38) * s; pts.append((c[0] + rr * math.cos(a), c[1] + rr * math.sin(a)))
    d.polygon(pts, fill=YL + (255,), outline=WH + (255,))
    ctext(d, (145, 250), 'BONUS', 66, YL); ctext(d, (145, 305), 'AT THE END', 36, WH)


def w_magnifier(t, T0, d, p):
    ox = 8 * math.sin((t - T0) * 2.5)
    d.ellipse((60 + ox, 50, 190 + ox, 180), outline=CY + (255,), width=14); d.line((178 + ox, 168, 230 + ox, 222), fill=CY + (255,), width=18)
    ctext(d, (125 + ox, 115), '?', 90, YL); ctext(d, (145, 290), 'WHO NOTICED?', 32, WH)


def w_fall(t, T0, d, p):
    r = ease(cl((t - T0 - 0.7) / 1.8)); hs = [200, 140, 70, 25]
    for i, h in enumerate(hs):
        k = cl(r * 4 - i * 0.6)
        hh = 200 - (200 - h) * k if True else h
        d.rounded_rectangle((48 + i * 56, 250 - hh, 92 + i * 56, 250), 8, fill=(RD if i > 1 else GR) + (255,))
    ctext(d, (145, 298), 'CASH', 44, WH)


def w_shield(t, T0, d, p):
    pts = [(145, 40), (240, 75), (232, 175), (145, 245), (58, 175), (50, 75)]
    d.polygon(pts, fill=(20, 40, 90, 255), outline=GR + (255,)); d.line(pts + [pts[0]], fill=GR + (255,), width=8)
    _chip(d, 145, 140, 0.45, GR)
    ctext(d, (145, 292), 'UNBREAKABLE', 30, GR)


def w_three(t, T0, d, p):
    for i in range(3):
        k = eout_back(cl((t - T0 - 0.7 - i * 0.35) / 0.4)); x = 60 + i * 85
        if k < 0.03: continue
        col = [CY, MG, YL][i]
        d.ellipse((x - 26 * k, 105 - 52 * k, x + 26 * k, 105), fill=col + (255,)); d.rounded_rectangle((x - 34 * k, 108, x + 34 * k, 108 + 80 * k), 20, fill=col + (255,))
    ctext(d, (145, 250), '3', 86, WH); ctext(d, (145, 305), 'ENGINEERS', 40, CY)


def w_names(t, T0, d, p):
    for i, (nm, col) in enumerate((('JENSEN HUANG', MG), ('CHRIS MALACHOWSKY', CY), ('CURTIS PRIEM', YL))):
        k = eout_back(cl((t - T0 - 0.6 - i * 0.5) / 0.4))
        if k < 0.03: continue
        y = 70 + i * 100
        d.rounded_rectangle((20, y - 34 * k, 270, y + 34 * k), 20, fill=(30, 36, 90, 255), outline=col + (255,), width=4)
        ctext(d, (145, y), nm, int((21 if len(nm) > 14 else 30) * k), WH)
    ctext(d, (145, 318), 'THE 3 FOUNDERS', 28, (150, 160, 200))


WIDGETS = {'countdown': (w_countdown, RD), 'people': (w_people, GR), 'bonus': (w_bonus, YL), 'magnifier': (w_magnifier, CY),
           'fall': (w_fall, RD), 'shield': (w_shield, GR), 'three': (w_three, CY), 'names': (w_names, MG)}


def widget(cv, t, T0, kind, cx, cy):
    global _FIT
    fn, col = WIDGETS[kind]
    p, d = wframe(col); _FIT = 250
    try: fn(t, T0, d, p)
    finally: _FIT = None
    show(cv, p, cx, cy, t, T0, delay=0.7)


def _mk(big, small, col, bs=84, ss=34):
    def f(t, T0, d, p):
        k = 1 + 0.05 * math.sin((t - T0) * 5)
        ctext(d, (145, 130), big, int(bs * k), col)
        ctext(d, (145, 250), small, ss, WH)
    return f


def w_failx(t, T0, d, p):
    for i in range(3):
        k = eout_back(cl((t - T0 - 0.8 - i * 0.5) / 0.35))
        if k < 0.03: continue
        x = 70 + i * 75; r = 26 * k
        d.line((x - r, 80 - r, x + r, 80 + r), fill=RD + (255,), width=12); d.line((x + r, 80 - r, x - r, 80 + r), fill=RD + (255,), width=12)
    ctext(d, (145, 170), '3', 100, WH); ctext(d, (145, 250), 'LAUNCHES', 34, WH); ctext(d, (145, 292), 'FAILED', 40, RD)


def w_date(t, T0, d, p):
    d.rounded_rectangle((55, 50, 235, 250), 18, fill=(245, 245, 250, 255)); d.rectangle((55, 50, 235, 100), fill=RD + (255,))
    ctext(d, (145, 76), 'MARCH', 34, WH); ctext(d, (145, 165), '14', 96, NV); ctext(d, (145, 225), '2002', 40, NV)
    ctext(d, (145, 292), 'EL SEGUNDO, CALIFORNIA', 21, CY)


def w_costdown(t, T0, d, p):
    r = ease(cl((t - T0 - 0.7) / 1.8)); hs = [200, 140, 80, 35]
    for i, h in enumerate(hs):
        k = cl(r * 4 - i * 0.6); hh = 200 - (200 - h) * k
        d.rounded_rectangle((48 + i * 56, 250 - hh, 92 + i * 56, 250), 8, fill=(RD if i < 2 else GR) + (255,))
    ctext(d, (145, 298), 'COST', 44, WH)


WIDGETS.update({'failx': (w_failx, RD), 'date': (w_date, CY), 'costdown': (w_costdown, GR), 'stat30': (_mk('$30M', 'LAST MONEY LEFT', YL), YL)})


# ---------------------------------------------------------------- real-land globe + flat map
import json as _json
_LAND = None
def land():
    global _LAND
    if _LAND is None: _LAND = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'land.json')))
    return _LAND


def globe_land(cv, t, T0, T1, cx, cy, pin=(33.9, -118.4), tags=(), orbit=False, label=None):
    p, d = frame(CY)
    R = 225; gx, gy = PW // 2, 305
    d.ellipse((gx - R - 14, gy - R - 14, gx + R + 14, gy + R + 14), outline=CY + (90,), width=10)
    d.ellipse((gx - R, gy - R, gx + R, gy + R), fill=(8, 22, 70, 255), outline=CY + (255,), width=4)
    spin = (t - T0) * 0.35
    lon0 = math.radians(-pin[1]) - 0.0 + max(0, 1 - (t - T0) / 2.5) * 2.2 + (0 if not orbit else spin * 0.4)
    lat0 = math.radians(pin[0]) * 0.6
    def proj(lat, lon):
        la = math.radians(lat); lo = math.radians(lon) + lon0
        x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
        y2 = y * math.cos(lat0) - z * math.sin(lat0); z2 = y * math.sin(lat0) + z * math.cos(lat0)
        return x, y2, z2
    def px(v, lift=1.0): return gx + R * lift * v[0], gy - R * lift * v[1]
    for c in land():
        for ring in c['r']:
            pts = [proj(la, lo) for lo, la in ring]
            if all(v[2] < -0.05 for v in pts): continue
            poly = []
            for v in pts:
                x, y, z = v
                if z < 0:
                    n = math.hypot(x, y) or 1; x, y = x / n, y / n
                poly.append((gx + R * x, gy - R * y))
            if len(poly) > 2: d.polygon(poly, fill=((40, 140, 90, 255) if c['n'] != 'United States of America' else (60, 190, 110, 255)), outline=(120, 230, 170, 255))
    if orbit:
        a = (t - T0) * 1.6
        for k in range(60):
            b = a - k * 0.045; x = gx + (R + 55) * math.cos(b); y = gy + 0.38 * (R + 55) * math.sin(b)
            if math.sin(b) > -0.2 or True: d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 220, 90, int(255 * (1 - k / 60))))
        x = gx + (R + 55) * math.cos(a); y = gy + 0.38 * (R + 55) * math.sin(a)
        d.rounded_rectangle((x - 16, y - 8, x + 16, y + 8), 4, fill=WH + (255,), outline=YL + (255,), width=3)
    v = proj(*pin)
    if v[2] > 0:
        x, y = px(v); k = (t - T0 - 1.6) % 1.2
        if t - T0 > 1.4:
            for r in (k * 40, (k + .6) % 1.2 * 40): d.ellipse((x - r, y - r, x + r, y + r), outline=RD + (int(255 * (1 - r / 48)),), width=4)
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=RD + (255,), outline=WH + (255,), width=3)
    if label:
        k = eout_back(cl((t - T0 - 1.8) / 0.4))
        if k > 0.03: ctext(d, (PW // 2, 586), label, int(42 * k), YL)
    pos = [(190, 130), (905, 130), (190, 450), (905, 450)]
    for i, (sx, c) in enumerate(tags):
        k = eout_back(cl((t - T0 - 0.9 - i * 0.4) / 0.4)); x, y = pos[i % 4]
        if k > 0.03: ctext(d, (x, y), sx, int(40 * k), c)
    show(cv, p, cx, cy, t, T0)


def usmap(cv, t, T0, T1, cx, cy, label='EL SEGUNDO, CALIFORNIA', date='MARCH 14, 2002', pin=(33.9, -118.4)):
    p, d = frame(CY)
    lo0, lo1, la0, la1 = -128, -64, 22, 52
    mw, mh = 900, 440; ox, oy = (PW - mw) // 2, 70
    def pr(lon, lat): return ox + (lon - lo0) / (lo1 - lo0) * mw, oy + (la1 - lat) / (la1 - la0) * mh
    g = ease(cl((t - T0 - 0.2) / 0.9))
    for c in land():
        for ring in c['r']:
            if not any(lo0 - 3 < x < lo1 + 3 and la0 - 3 < y < la1 + 3 for x, y in ring): continue
            poly = [pr(max(lo0 - 3, min(lo1 + 3, x)), max(la0 - 3, min(la1 + 3, y))) for x, y in ring]
            us = c['n'] == 'United States of America'
            d.polygon(poly, fill=((50, 130, 200, int(255 * g)) if us else (28, 40, 90, 255)), outline=((140, 210, 255, 255) if us else (60, 80, 140, 255)))
    x, y = pr(pin[1], pin[0]); k0 = cl((t - T0 - 1.0) / 0.4)
    if k0 > 0:
        k = (t - T0) % 1.2
        for r in (k * 60, (k + .6) % 1.2 * 60): d.ellipse((x - r, y - r, x + r, y + r), outline=RD + (int(255 * (1 - r / 70)),), width=5)
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=RD + (255,), outline=WH + (255,), width=3)
        kk = eout_back(cl((t - T0 - 1.2) / 0.4))
        if kk > 0.03:
            d.rounded_rectangle((x + 40, y - 60, x + 420, y + 10), 14, fill=NV + (255,) if False else (10, 14, 40, 255), outline=YL + (255,), width=3)
            ctext(d, (x + 230, y - 38), label, int(24 * kk), YL); ctext(d, (x + 230, y - 10), date, int(22 * kk), WH)
    ctext(d, (PW // 2, 565), 'WHERE SPACEX BEGAN', 40, CY)
    show(cv, p, cx, cy, t, T0)
