"""Infographic painters for the centre of a scene: big stat, timeline, VS, flow, device diagram, line chart, globe.
Each painter: fn(cv, t, T0, T1, cx, cy)  -> draws a panel (1100x620) centred at cx,cy with a pop-in."""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter
from engine import *   # noqa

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
def ctext(d, xy, txt, size, col=WH, anchor='mm'):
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


# ---------------------------------------------------------------- 1. big stat (count-up)
def bigstat(cv, t, T0, T1, cx, cy, val=5.0, pre='$', unit='TRILLION', cap="WORLD'S NUMBER 1 COMPANY", fixed=None, dec=1, t_on=0.5, dur=2.4, cap_at=None, lead=None, lead_unit=''):
    p, d = frame(CY)
    r = ease(cl((t - T0 - t_on) / dur)); v = val * r
    cxp, cyp, R = PW // 2, 215, 172
    d.ellipse((cxp - R, cyp - R, cxp + R, cyp + R), outline=(60, 70, 130, 255), width=14)
    d.arc((cxp - R, cyp - R, cxp + R, cyp + R), -90, -90 + 360 * r, fill=MG + (255,), width=18)
    if lead and (t - T0) < t_on:
        num, unit_t = lead, lead_unit
    else:
        num, unit_t = (fixed if fixed and r > 0.15 else (f'{pre}{v:.{dec}f}' if not fixed else '')), unit
    # number always sits fully inside the ring (shrinks to fit), label and caption sit below it, never on the ring
    sz = 112
    while sz > 50 and fnt(sz).getlength(num or ' ') > 2 * R - 70: sz -= 4
    ctext(d, (cxp, cyp), num, sz, YL)
    usz = 54
    while usz > 30 and fnt(usz).getlength(unit_t or ' ') > PW - 140: usz -= 3
    ctext(d, (cxp, 438), unit_t, usz, WH)
    if (cap_at is None and r > 0.97) or (cap_at is not None and (t - T0) > cap_at):
        csz = 46
        while csz > 28 and fnt(csz).getlength(cap) > PW - 120: csz -= 3
        ctext(d, (cxp, 530), cap, csz, CY)
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- 2. timeline with locked future cards
def timeline(cv, t, T0, T1, cx, cy, items=None, title='THE STORY MAP', foot='ONE HOTEL TABLE. THREE ENGINEERS.'):
    p, d = frame(YL)
    ctext(d, (PW // 2, 70), title, 54, CY)
    items = items or [('1993', 'THE START', True), ('1996', '? ? ?', False), ('30 YEARS', '? ? ?', False)]
    xs = [190, 550, 910] if len(items) == 3 else [260, 840]; y = 310
    d.line((100, y, PW - 100, y), fill=(70, 80, 140, 255), width=12)
    r = ease(cl((t - T0 - 0.6) / 1.2))
    d.line((100, y, 100 + (xs[-1 if len([1 for it in items if it[2]]) > 1 else 0] - 100) * r, y), fill=YL + (255,), width=12)
    for i, (a, b, lit) in enumerate(items):
        x = xs[i]; col = YL if lit else (110, 120, 170)
        k = eout_back(cl((t - T0 - 0.5 - i * 0.25) / 0.4))
        if k < 0.03: continue
        rr = int(34 * k)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=col + (255,), outline=WH + (255,), width=4)
        card = Image.new('RGBA', (300, 150), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((4, 4, 296, 146), 24, fill=(25, 30, 70, 255), outline=col + (255,), width=5)
        cd.text((150, 56), a, font=fnt(64 if i < 2 else 54), fill=col + (255,), anchor='mm'); cd.text((150, 112), b, font=fnt(40), fill=WH + (255,) if lit else (150, 160, 200, 255), anchor='mm')
        p.alpha_composite(card.resize((int(300 * k), int(150 * k))), (int(x - 150 * k), int(y + 70)))
    if r > 0.95:
        pr = 0.5 + 0.5 * math.sin((t - T0) * 5)
        d.ellipse((xs[0] - 50 - 8 * pr, y - 50 - 8 * pr, xs[0] + 50 + 8 * pr, y + 50 + 8 * pr), outline=YL + (150,), width=4)
    ctext(d, (PW // 2, 560), foot, 44, WH)
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- 3. VS comparison
def _gamepad(d, cx, cy, s=1.0):
    d.rounded_rectangle((cx - 120 * s, cy - 55 * s, cx + 120 * s, cy + 55 * s), int(50 * s), fill=(70, 90, 190, 255), outline=WH + (255,), width=5)
    d.rectangle((cx - 85 * s, cy - 10 * s, cx - 35 * s, cy + 10 * s), fill=WH + (255,)); d.rectangle((cx - 65 * s, cy - 30 * s, cx - 55 * s, cy + 30 * s), fill=WH + (255,))
    for dx, dy, c in ((50, 0, RD), (85, -20, YL), (85, 20, GR), (120, 0, CY)):
        d.ellipse((cx + (dx - 14) * s - 10, cy + (dy - 14) * s, cx + (dx + 14) * s - 10, cy + (dy + 14) * s), fill=c + (255,))


def _chip(d, cx, cy, s=1.0, col=GR):
    for i in range(-3, 4):
        d.line((cx + i * 24 * s, cy - 95 * s, cx + i * 24 * s, cy - 70 * s), fill=YL + (255,), width=6); d.line((cx + i * 24 * s, cy + 70 * s, cx + i * 24 * s, cy + 95 * s), fill=YL + (255,), width=6)
        d.line((cx - 95 * s, cy + i * 24 * s, cx - 70 * s, cy + i * 24 * s), fill=YL + (255,), width=6); d.line((cx + 70 * s, cy + i * 24 * s, cx + 95 * s, cy + i * 24 * s), fill=YL + (255,), width=6)
    d.rounded_rectangle((cx - 72 * s, cy - 72 * s, cx + 72 * s, cy + 72 * s), 14, fill=(20, 26, 60, 255), outline=col + (255,), width=6)
    d.rounded_rectangle((cx - 38 * s, cy - 38 * s, cx + 38 * s, cy + 38 * s), 8, fill=col + (255,))
    ctext(d, (cx, cy), 'AI', int(40 * s), NV)


def _rocket(d, cx, cy, s, kind):
    col = (230, 235, 255)
    if kind == 0:   # used once: rocket falling, red X
        pts = [(cx - 20 * s, cy - 80 * s), (cx + 20 * s, cy - 80 * s), (cx + 24 * s, cy + 40 * s), (cx - 24 * s, cy + 40 * s)]
        d.polygon(pts, fill=col + (255,), outline=WH + (255,)); d.polygon([(cx - 20 * s, cy - 80 * s), (cx + 20 * s, cy - 80 * s), (cx, cy - 125 * s)], fill=RD + (255,))
        d.line((cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 60 * s), fill=RD + (255,), width=14); d.line((cx + 70 * s, cy - 70 * s, cx - 70 * s, cy + 60 * s), fill=RD + (255,), width=14)
    else:           # reused: rocket + loop arrow
        pts = [(cx - 20 * s, cy - 70 * s), (cx + 20 * s, cy - 70 * s), (cx + 24 * s, cy + 30 * s), (cx - 24 * s, cy + 30 * s)]
        d.polygon(pts, fill=col + (255,), outline=WH + (255,)); d.polygon([(cx - 20 * s, cy - 70 * s), (cx + 20 * s, cy - 70 * s), (cx, cy - 115 * s)], fill=GR + (255,))
        d.arc((cx - 90 * s, cy - 90 * s, cx + 90 * s, cy + 90 * s), 40, 320, fill=GR + (255,), width=12)
        d.polygon([(cx + 69 * s, cy - 58 * s), (cx + 110 * s, cy - 50 * s), (cx + 80 * s, cy - 18 * s)], fill=GR + (255,))


def vs(cv, t, T0, T1, cx, cy, kind='chip', L=('GAMING CARD', 'FOR PLAYING GAMES'), R=('AI ENGINE', 'POWERS THE WORLD'), at=(0.3, 0.75), badge=None, cols=None):
    p, d = frame(MG)
    for i, (x, ttl, sub, col) in enumerate(((290, L[0], L[1], cols[0] if cols else GR if kind == 'pct' else CY if kind == 'chip' else RD), (810, R[0], R[1], cols[1] if cols else RD if kind == 'pct' else GR))):
        k = eout_back(cl((t - T0 - at[i]) / 0.45))
        if k < 0.03: continue
        card = Image.new('RGBA', (420, 470), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((4, 4, 416, 466), 30, fill=(24, 30, 76, 255), outline=col + (255,), width=6)
        if kind == 'pct':
            cd.ellipse((70, 40, 350, 320), outline=col + (255,), width=10)
            pc = sub.split()[0]; sz_ = 120
            while sz_ > 50 and fnt(sz_).getlength(pc) > 230: sz_ -= 6
            cd.text((210, 180), pc, font=fnt(sz_), fill=col + (255,), anchor='mm'); sub = ' '.join(sub.split()[1:]) or 'TAX'
        elif kind == 'rocket': _rocket(cd, 210, 190, 1.2, i)
        elif i == 0: _gamepad(cd, 210, 190, 1.2)
        else: _chip(cd, 210, 190, 1.2, GR)
        cd.text((210, 355), ttl, font=fnt(54), fill=col + (255,), anchor='mm'); cd.text((210, 420), sub, font=fnt(32), fill=WH + (255,), anchor='mm')
        p.alpha_composite(card.resize((int(420 * k), int(470 * k))), (int(x - 210 * k), int(305 - 235 * k)))
    k = eout_back(cl((t - T0 - (badge if badge is not None else 0.9)) / 0.4)) if max(at) < 90 else 0
    if k > 0.03:
        r = int(62 * k * (1 + 0.05 * math.sin((t - T0) * 6)))
        d.ellipse((PW // 2 - r, 300 - r, PW // 2 + r, 300 + r), fill=YL + (255,), outline=WH + (255,), width=5)
        ctext(d, (PW // 2, 300), 'VS', int(70 * k), NV)
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- 4. flow / connection map
def flow(cv, t, T0, T1, cx, cy, nodes=(('1', '1996', 'NEAR BANKRUPT'), ('2', 'THE BLIND', 'BET'), ('3', 'THE AI', 'FORTRESS')), title='3 SECRETS', at=None):
    p, d = frame(CY)
    ctext(d, (PW // 2, 70), title, 56, YL)
    n = len(nodes); m0 = 190 if n < 4 else 150; xs = [m0 + i * (PW - 2 * m0) / (n - 1) for i in range(n)]; y = 330; cs = 1.0 if n < 4 else 0.8
    dur = max(2.0, (T1 - T0) - 1.0)
    for i, x in enumerate(xs):
        tin = T0 + (at[i] if at else 0.6 + i * dur / n)
        k = eout_back(cl((t - tin) / 0.45))
        if i < n - 1:
            ka = cl((t - tin - 0.3) / 0.8)
            x0 = x + 130 * cs; x1 = xs[i + 1] - 130 * cs
            if ka > 0:
                xe = x0 + (x1 - x0) * ka
                d.line((x0, y, xe, y), fill=CY + (255,), width=10)
                if ka > 0.98: d.polygon([(x1, y), (x1 - 34, y - 26), (x1 - 34, y + 26)], fill=CY + (255,))
                for j in range(3):
                    q = ((t - T0) * 0.9 + j / 3) % 1.0
                    if ka > 0.98: d.ellipse((x0 + (x1 - x0) * q - 9, y - 9, x0 + (x1 - x0) * q + 9, y + 9), fill=WH + (255,))
        if k < 0.03: continue
        col = [MG, YL, GR][i % 3]
        card = Image.new('RGBA', (280, 300), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((4, 4, 276, 296), 30, fill=(24, 30, 76, 255), outline=col + (255,), width=7)
        cd.ellipse((100, 20, 180, 100), fill=col + (255,)); cd.text((140, 60), nodes[i][0], font=fnt(54), fill=NV + (255,), anchor='mm')
        cd.text((140, 160), nodes[i][1], font=fnt(46 if len(nodes[i][1]) < 9 else 40), fill=WH + (255,), anchor='mm'); cd.text((140, 225), nodes[i][2], font=fnt(40 if len(nodes[i][2]) < 10 else 27), fill=col + (255,), anchor='mm')
        p.alpha_composite(card.resize((int(280 * k * cs), int(300 * k * cs))), (int(x - 140 * k * cs), int(y - 150 * k * cs)))
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- 5. devices diagram (phone + monitor + chip)
def devices(cv, t, T0, T1, cx, cy):
    p, d = frame(GR)
    r0 = t - T0
    # monitor
    d.rounded_rectangle((600, 90, 1030, 330), 18, fill=(10, 14, 36, 255), outline=WH + (255,), width=6)
    sky = Image.new('RGBA', (400, 200)); sd = ImageDraw.Draw(sky)
    for yy in range(200): sd.line((0, yy, 400, yy), fill=(int(255 - yy * 0.6), int(120 + yy * 0.2), int(190 - yy * 0.1), 255))
    sd.polygon([(40, 200), (170, 50), (260, 150), (310, 90), (400, 200)], fill=(40, 40, 110, 255)); sd.polygon([(170, 50), (150, 80), (190, 80)], fill=WH + (255,))
    sd.ellipse((300, 20, 350, 70), fill=YL + (255,))
    show_k = cl((r0 - 1.2) / 0.6)
    if show_k > 0: p.alpha_composite(sky.convert('RGBA'), (615, 105)) if show_k > 0.99 else p.alpha_composite(Image.blend(Image.new('RGBA', (400, 200), (10, 14, 36, 255)), sky, show_k), (615, 105))
    d.rectangle((790, 330, 840, 380), fill=(90, 100, 150, 255)); d.rounded_rectangle((730, 375, 900, 395), 8, fill=(90, 100, 150, 255))
    ctext(d, (815, 440), 'AI PHOTOS', 38, MG)
    # phone
    d.rounded_rectangle((90, 70, 330, 450), 34, fill=(10, 14, 36, 255), outline=WH + (255,), width=7)
    d.rounded_rectangle((110, 110, 310, 160), 18, fill=(40, 60, 150, 255)); ctext(d, (210, 135), 'Ask anything…', 28, WH)
    k = cl((r0 - 0.6) / 0.5)
    if k > 0: d.rounded_rectangle((120, 190, 120 + 170 * k, 240), 18, fill=CY + (255,))
    dots = int(r0 * 3) % 4
    if r0 > 1.0:
        d.rounded_rectangle((110, 260, 270, 330), 18, fill=(60, 66, 120, 255)); d.text((190, 295), '.' * (dots + 1), font=fnt(60), fill=WH + (255,), anchor='mm')
    ctext(d, (210, 490), 'ChatGPT', 38, CY)
    # chip centre-bottom with data lines
    chx, chy = 550, 470
    for (x1, y1) in ((210, 450), (815, 400)):
        d.line((chx, chy - 30, x1, y1), fill=(90, 110, 190, 255), width=6)
        for j in range(3):
            q = (r0 * 0.7 + j / 3) % 1.0
            xx = chx + (x1 - chx) * q; yy = (chy - 30) + (y1 - (chy - 30)) * q
            d.ellipse((xx - 9, yy - 9, xx + 9, yy + 9), fill=YL + (255,))
    s = 0.62
    _chip(d, chx, chy, s, GR)
    ctext(d, (chx, 575), 'NVIDIA CHIP INSIDE', 40, GR)
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- 6. line chart (illustrative)
def linechart(cv, t, T0, T1, cx, cy):
    p, d = frame(YL)
    ox, oy, ex, ey = 130, 520, 1020, 110
    d.line((ox, oy, ox, ey), fill=WH + (255,), width=6); d.line((ox, oy, ex, oy), fill=WH + (255,), width=6)
    d.text((ox - 10, ey - 20), 'VALUE', font=fnt(32), fill=CY + (255,), anchor='lm'); d.text((ex, oy + 36), 'TIME', font=fnt(32), fill=CY + (255,), anchor='rm')
    pts = [(0, .35), (.12, .42), (.22, .32), (.32, .10), (.45, .08), (.55, .12), (.68, .30), (.8, .62), (.9, .85), (1, 1.0)]
    def P(u, v): return (ox + 30 + (ex - ox - 60) * u, oy - 30 - (oy - ey - 70) * v)
    r = ease(cl((t - T0 - 0.5) / max(2.0, (T1 - T0) - 1.8)))
    # smooth with interpolation
    xs = [a for a, _ in pts]; ys = [b for _, b in pts]
    N = 120; line = []
    for i in range(N + 1):
        u = i / N * r
        for j in range(len(xs) - 1):
            if xs[j] <= u <= xs[j + 1]:
                f = (u - xs[j]) / (xs[j + 1] - xs[j]); f = f * f * (3 - 2 * f); line.append(P(u, ys[j] + (ys[j + 1] - ys[j]) * f)); break
    if len(line) > 2:
        d.line(line, fill=GR + (255,) if r > 0.6 else YL + (255,), width=10, joint='curve')
        x, y = line[-1]; d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=WH + (255,))
    if r > 0.32:
        x, y = P(.32, .10); d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=RD + (255,)); ctext(d, (x + 20, y + 62), '"NO!"', 44, RD)
        d.line((x, y - 18, x, y - 80), fill=RD + (255,), width=5); ctext(d, (x, y - 108), 'WALL STREET', 34, RD)
    if r > 0.7:
        x, y = P(.68, .30); ctext(d, (x + 60, y + 90), 'BLIND BET', 44, YL); d.line((x + 20, y + 62, x, y + 14), fill=YL + (255,), width=5)
    ctext(d, (PW // 2, 590), 'ILLUSTRATION - NOT REAL PRICES', 24, (150, 160, 200))
    show(cv, p, cx, cy, t, T0)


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
