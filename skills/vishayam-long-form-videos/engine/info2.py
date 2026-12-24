"""New painters for the petrol-bunk money video: ledger / equations / donut / bars / checklist / compare + 2D animated scenes
(station, evap, moneyflow, teashop, lease, income, subscribe). Each: fn(cv, t, T0, T1, cx, cy, **kw), panel 1100x620."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import info as I
from info import frame, show, ctext, cl, PW, PH, panel
from engine import *   # noqa

ORG = (255, 150, 40); BL = (70, 140, 255); GY = (110, 120, 160)


from fmt import inr, rs_full, rs_name, fit_size, fit_text   # shared formatting (engine/fmt.py)


def rs(n): return rs_full(n)   # infographics: always the FULL number with Indian commas


def _txt(d, xy, s, size, col=WH, anchor='lm'):
    d.text(xy, s, font=fnt(size), fill=col + (255,), anchor=anchor)


def _fitsize(s, size, maxw, lo=30):
    while size > lo and fnt(size).getlength(s) > maxw: size -= 2
    return size


def _title(d, s, col=CY, y=56, size=48):
    d.text((PW // 2, y), s, font=fnt(_fitsize(s, size, PW - 120)), fill=col + (255,), anchor='mm')


# ---------------------------------------------------------------- ledger (live subtraction)
def ledger(cv, t, T0, T1, cx, cy, rows=(), title='WHAT IS LEFT', shown=None, start=None):
    p, d = frame(YL)
    k = len(rows) if shown is None else shown
    vis = rows[:k]; v0 = max(0, len(vis) - 6)
    _title(d, title, CY, 52)
    tot = 0; prev = 0
    for i, (lab, amt) in enumerate(vis):
        prev = tot; tot += amt
    a = cl((t - T0 - 0.25) / 0.45)
    for i, (lab, amt) in enumerate(vis):
        if i < v0: continue
        j = i - v0; y = 126 + j * 64
        last = (i == len(vis) - 1)
        off = (1 - eout(a)) * 420 if last else 0
        col = GR if amt >= 0 else RD
        d.rounded_rectangle((36, y - 28, PW - 36, y + 28), 16, fill=(28, 34, 80, 255) if not last else (40, 50, 110, 255))
        sz = _fitsize(lab, 46, 600)
        d.text((62 + off, y), lab, font=fnt(sz), fill=WH + (255,), anchor='lm')
        sgn = '' if i == 0 else ('+ ' if amt >= 0 else '− ')
        fit_text(d, (PW - 62 + off, y), sgn + rs(abs(amt)), 46, 300, col + (255,), fnt, 'rm')
    # running total
    r = ease(cl((t - T0 - 0.5) / 1.5)); cur = prev + (tot - prev) * r
    d.rounded_rectangle((36, 520, PW - 36, 592), 20, fill=(8, 60, 50, 255), outline=GR + (255,), width=4)
    d.text((62, 556), 'LEFT' if len(vis) > 1 else 'START', font=fnt(44), fill=WH + (255,), anchor='lm')
    d.text((PW - 62, 556), rs(cur), font=fnt(56), fill=YL + (255,), anchor='rm')
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- equation stack (calc lines appear in order)
def eq(cv, t, T0, T1, cx, cy, lines=(), title='THE MATHS', col=CY, at=None):
    p, d = frame(col)
    _title(d, title, col, 52)
    n = len(lines); dur = max(1.5, (T1 - T0) - 0.8)
    for i, ln in enumerate(lines):
        txt, c, sz = (ln + (None, None))[:3] if isinstance(ln, tuple) else (ln, None, None)
        c = c or (YL if i == n - 1 else WH); sz = sz or (70 if i == n - 1 else 54)
        ta = (at[i] if at else 0.4 + i * dur / max(1, n)) + 0.0
        a = eout_back(cl((t - T0 - ta) / 0.45))
        if a <= 0.02: continue
        y = 150 + i * (400 / max(1, n - 1 if n > 1 else 1)) if n > 1 else 330
        y = min(y, 520)
        ln_img = Image.new('RGBA', (PW, 120), (0, 0, 0, 0)); dd = ImageDraw.Draw(ln_img)
        dd.text((PW // 2, 60), txt, font=fnt(_fitsize(txt, sz, PW - 100)), fill=c + (255,), anchor='mm')
        s_ = max(0.01, a)
        ln2 = ln_img.resize((int(PW * s_), int(120 * s_)), Image.BILINEAR)
        p.alpha_composite(ln2, (PW // 2 - ln2.width // 2, int(y - ln2.height // 2)))
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- donut
def donut(cv, t, T0, T1, cx, cy, parts=(), center='97%', sub='', title='', col=CY, at=0.5):
    p, d = frame(col)
    if title: _title(d, title, col, 52)
    R = 190; ccx, ccy = 330, 345
    r = ease(cl((t - T0 - at) / 1.6)); tot = sum(v for _, v, _ in parts); a0 = -90
    for lab, v, c in parts:
        sw = 360 * v / tot * r
        d.arc((ccx - R, ccy - R, ccx + R, ccy + R), a0, a0 + sw, fill=c + (255,), width=64); a0 += 360 * v / tot
    d.text((ccx, ccy - 8), center, font=fnt(_fitsize(center, 100, 300)), fill=WH + (255,), anchor='mm')
    if sub: d.text((ccx, ccy + 66), sub, font=fnt(_fitsize(sub, 40, 300)), fill=YL + (255,), anchor='mm')
    for i, (lab, v, c) in enumerate(parts):
        a = cl((t - T0 - at - 0.5 - i * 0.5) / 0.4)
        if a <= 0: continue
        y = 250 + i * 110
        d.rounded_rectangle((640, y - 34, 674, y + 0), 8, fill=c + (255,))
        d.text((700, y - 17), lab, font=fnt(_fitsize(lab, 46, 360)), fill=WH + (255,), anchor='lm')
        d.text((700, y + 32), f'{v:g}%', font=fnt(40), fill=c + (255,), anchor='lm')
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- bars
def bars(cv, t, T0, T1, cx, cy, items=(), title='', col=CY, vmax=None, at=0.5, unit=''):
    p, d = frame(col)
    if title: _title(d, title, col, 52)
    vmax = vmax or max(v for _, v, _, _ in items); n = len(items)
    gap = 440 // max(n, 1); h = min(86, gap - 30)
    for i, (lab, v, c, txt) in enumerate(items):
        y = 150 + i * gap + gap // 2
        r = ease(cl((t - T0 - at - i * 0.35) / 1.2))
        d.text((50, y - h // 2 - 22), lab, font=fnt(_fitsize(lab, 42, 600)), fill=WH + (255,), anchor='lm')
        W0 = 960
        d.rounded_rectangle((50, y - h // 2 + 6, 50 + W0, y + h // 2 + 6), 18, fill=(30, 36, 86, 255))
        w = max(1, W0 * v / vmax * r)
        d.rounded_rectangle((50, y - h // 2 + 6, 50 + w, y + h // 2 + 6), 18, fill=c + (255,))
        if r > .6:
            tw = fnt(48).getlength(txt)
            if w > tw + 60: d.text((50 + w - 26, y + 6), txt, font=fnt(48), fill=NV + (255,), anchor='rm')
            else: d.text((50 + w + 18, y + 6), txt, font=fnt(48), fill=c + (255,), anchor='lm')
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- checklist
def checklist(cv, t, T0, T1, cx, cy, items=(), title='', col=GR, at=None, nums=True, num0=1):
    p, d = frame(col)
    if title: _title(d, title, col, 52)
    n = len(items); dur = max(2.0, (T1 - T0) - 1.0); gap = min(100, 470 // max(n, 1))
    for i, it in enumerate(items):
        ta = at[i] if at else 0.6 + i * dur / n
        a = cl((t - T0 - ta) / 0.4)
        y = 150 + gap // 2 + i * gap
        if a <= 0: continue
        off = (1 - eout(a)) * 300
        d.rounded_rectangle((40 + off, y - gap // 2 + 8, PW - 40 + off, y + gap // 2 - 8), 20, fill=(28, 34, 80, 255))
        d.ellipse((64 + off, y - 28, 120 + off, y + 28), fill=col + (255,))
        if nums: d.text((92 + off, y), str(i + num0), font=fnt(40), fill=NV + (255,), anchor='mm')
        else: d.line((78 + off, y + 2, 90 + off, y + 14, 108 + off, y - 12), fill=NV + (255,), width=8, joint='curve')
        d.text((146 + off, y), it, font=fnt(_fitsize(it, 46, PW - 230)), fill=WH + (255,), anchor='lm')
    show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- compare (two cards)
def compare(cv, t, T0, T1, cx, cy, L=('', '', '', RD), R=('', '', '', GR), mid='VS', at=(0.3, 0.9)):
    p, d = frame(MG)
    for k, (tit, big, sub, c) in enumerate((L, R)):
        a = eout_back(cl((t - T0 - at[k]) / 0.5)); x0 = 20 + k * 560
        if a <= 0.02: continue
        card = Image.new('RGBA', (500, 520), (0, 0, 0, 0)); dd = ImageDraw.Draw(card)
        dd.rounded_rectangle((4, 4, 496, 516), 30, fill=(24, 30, 76, 255), outline=c + (255,), width=6)
        dd.text((250, 66), tit, font=fnt(_fitsize(tit, 50, 400)), fill=c + (255,), anchor='mm')
        dd.text((250, 250), big, font=fnt(_fitsize(big, 90, 340)), fill=WH + (255,), anchor='mm')
        sy = 390
        for ln in sub.split('|'):
            dd.text((250, sy), ln, font=fnt(_fitsize(ln, 44, 340)), fill=YL + (255,), anchor='mm'); sy += 56
        s_ = min(1.0, max(0.02, a)); card = card.resize((int(500 * s_), int(520 * s_)), Image.BILINEAR)   # no overshoot: a bigger card would poke out past the panel border
        p.alpha_composite(card, (x0 + 250 - card.width // 2, 310 - card.height // 2))
    a = eout_back(cl((t - T0 - 0.6) / 0.4))
    if a > 0.05:
        r = int(50 * a); d.ellipse((PW // 2 - r, 310 - r, PW // 2 + r, 310 + r), fill=MG + (255,))
        if a > .6: d.text((PW // 2, 310), mid, font=fnt(40), fill=WH + (255,), anchor='mm')
    show(cv, p, cx, cy, t, T0)


# ================================================================= 2D animated scenes
def _scene_panel(col, sky=((20, 28, 70), (60, 40, 110))):
    p, d = frame(col)
    sk = Image.new('RGBA', (PW - 24, PH - 24), (0, 0, 0, 255)); sd = ImageDraw.Draw(sk)
    for y in range(PH - 24):
        k = y / (PH - 24); sd.line((0, y, PW, y), fill=tuple(int(sky[0][i] * (1 - k) + sky[1][i] * k) for i in range(3)) + (255,))
    m = Image.new('L', sk.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sk.width - 1, sk.height - 1), 30, fill=255)
    p.paste(sk, (12, 12), m)
    d = ImageDraw.Draw(p); d.rounded_rectangle((8, 8, PW - 8, PH - 8), 36, outline=col + (255,), width=5)
    return p, d


def _ground(p, col, y0, fill):
    """Ground / floor strip for a 2D scene panel, CLIPPED to the panel's rounded interior (same radius as the sky, 30 px
    at an inset of 12), so its bottom corners follow the curve instead of poking out as square corners over the border.
    The border is redrawn on top afterwards (rule 2026-12-20: no content may spill over a curve)."""
    lay = Image.new('RGBA', p.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((12, y0, PW - 12, PH - 12), fill=fill)
    m = Image.new('L', p.size, 0); ImageDraw.Draw(m).rounded_rectangle((12, 12, PW - 12, PH - 12), 30, fill=255)
    lay.putalpha(Image.fromarray(__import__('numpy').minimum(__import__('numpy').array(lay.split()[3]), __import__('numpy').array(m))))
    p.alpha_composite(lay)
    ImageDraw.Draw(p).rounded_rectangle((8, 8, PW - 8, PH - 8), 36, outline=col + (255,), width=5)


def _car(d, x, y, col, s=1.0, kind='car', ph=0):
    """side view vehicle with ground contact at y"""
    if kind == 'car':
        d.rounded_rectangle((x, y - 56 * s, x + 170 * s, y - 20 * s), int(12 * s), fill=col + (255,))
        d.polygon([(x + 40 * s, y - 56 * s), (x + 70 * s, y - 92 * s), (x + 125 * s, y - 92 * s), (x + 150 * s, y - 56 * s)], fill=col + (255,))
        d.polygon([(x + 52 * s, y - 58 * s), (x + 74 * s, y - 86 * s), (x + 96 * s, y - 86 * s), (x + 96 * s, y - 58 * s)], fill=(170, 220, 255, 255))
        d.polygon([(x + 102 * s, y - 58 * s), (x + 102 * s, y - 86 * s), (x + 122 * s, y - 86 * s), (x + 140 * s, y - 58 * s)], fill=(170, 220, 255, 255))
        for wx in (x + 38 * s, x + 132 * s):
            d.ellipse((wx - 20 * s, y - 40 * s, wx + 20 * s, y), fill=(20, 20, 30, 255)); d.ellipse((wx - 9 * s, y - 29 * s, wx + 9 * s, y - 11 * s), fill=(160, 165, 190, 255))
        d.ellipse((x + 160 * s, y - 46 * s, x + 172 * s, y - 34 * s), fill=(255, 240, 150, 255))
    elif kind == 'bike':
        for wx in (x + 20 * s, x + 90 * s):
            d.ellipse((wx - 24 * s, y - 48 * s, wx + 24 * s, y), outline=(20, 20, 30, 255), width=int(7 * s))
        d.line((x + 20 * s, y - 24 * s, x + 55 * s, y - 56 * s, x + 90 * s, y - 24 * s), fill=col + (255,), width=int(8 * s))
        d.rounded_rectangle((x + 36 * s, y - 70 * s, x + 76 * s, y - 52 * s), int(8 * s), fill=col + (255,))
        d.line((x + 80 * s, y - 70 * s, x + 90 * s, y - 84 * s), fill=GY + (255,), width=int(6 * s))
        d.ellipse((x + 44 * s, y - 104 * s, x + 66 * s, y - 82 * s), fill=(240, 190, 150, 255)); d.rounded_rectangle((x + 40 * s, y - 84 * s, x + 66 * s, y - 56 * s), int(8 * s), fill=(60, 80, 160, 255))
    elif kind == 'auto':
        d.polygon([(x, y - 30 * s), (x + 20 * s, y - 96 * s), (x + 110 * s, y - 96 * s), (x + 130 * s, y - 30 * s)], fill=(255, 205, 30, 255))
        d.rectangle((x + 22 * s, y - 92 * s, x + 108 * s, y - 70 * s), fill=(20, 60, 40, 255)); d.rounded_rectangle((x, y - 52 * s, x + 130 * s, y - 20 * s), int(8 * s), fill=(255, 205, 30, 255))
        for wx in (x + 26 * s, x + 112 * s): d.ellipse((wx - 17 * s, y - 34 * s, wx + 17 * s, y), fill=(20, 20, 30, 255))
    else:   # lorry
        d.rounded_rectangle((x, y - 120 * s, x + 200 * s, y - 28 * s), int(8 * s), fill=col + (255,))
        d.polygon([(x + 200 * s, y - 28 * s), (x + 200 * s, y - 100 * s), (x + 250 * s, y - 100 * s), (x + 278 * s, y - 60 * s), (x + 278 * s, y - 28 * s)], fill=(210, 60, 50, 255))
        d.rectangle((x + 214 * s, y - 92 * s, x + 250 * s, y - 64 * s), fill=(170, 220, 255, 255))
        for wx in (x + 40 * s, x + 90 * s, x + 220 * s): d.ellipse((wx - 20 * s, y - 40 * s, wx + 20 * s, y), fill=(20, 20, 30, 255))


def _pump(d, x, y, s=1.0, glow=False):
    d.rounded_rectangle((x - 40 * s, y - 150 * s, x + 40 * s, y), int(10 * s), fill=(235, 238, 250, 255))
    d.rectangle((x - 40 * s, y - 150 * s, x + 40 * s, y - 128 * s), fill=(220, 50, 50, 255))
    d.rounded_rectangle((x - 28 * s, y - 118 * s, x + 28 * s, y - 70 * s), int(6 * s), fill=(20, 40, 30, 255) if not glow else (30, 120, 70, 255))
    d.rectangle((x + 40 * s, y - 100 * s, x + 52 * s, y - 40 * s), fill=(40, 120, 70, 255))
    d.rectangle((x - 40 * s, y - 14 * s, x + 40 * s, y), fill=(90, 95, 120, 255))


def _canopy(d, x0, x1, y, col=(215, 50, 50), ph=292):
    d.rectangle((x0, y, x1, y + 26), fill=col + (255,)); d.rectangle((x0, y + 26, x1, y + 38), fill=(250, 250, 255, 255))
    for xx in range(int(x0) + 60, int(x1), 230): d.rectangle((xx, y + 38, xx + 16, y + 38 + ph), fill=(210, 215, 235, 255))


def station(cv, t, T0, T1, cx, cy, kind='queue', title='', counter=None, per_min=10, col=CY, lit=True):
    """2D petrol bunk: pumps under a canopy, vehicles roll in, fill, roll out. counter=(label, start, end)"""
    p, d = _scene_panel(col, ((250, 150, 90), (60, 40, 110)) if kind == 'queue' else ((18, 24, 64), (50, 40, 100)))
    GY0 = 520
    _ground(p, col, GY0, (50, 52, 78, 255)); d.rectangle((12, GY0, PW - 12, GY0 + 8), fill=(255, 220, 90, 255))
    for xx in range(0, PW, 120): d.rectangle((xx + (-int(t * 60) % 120), GY0 + 60, xx + 50 + (-int(t * 60) % 120), GY0 + 66), fill=(220, 220, 230, 160))
    _canopy(d, 160, 1000, 150, ph=292)
    for px in (330, 560, 790): _pump(d, px, GY0 - 8, 0.95, glow=True)
    # building
    d.rectangle((12, 330, 150, GY0), fill=(60, 70, 120, 255)); d.rectangle((26, 360, 136, 430), fill=(255, 230, 140, 255))
    # vehicles: continuous flow, left to right, slowing at pumps
    random.seed(7); kinds = ['car', 'bike', 'auto', 'car', 'lorry', 'bike', 'auto', 'car']
    cols = [(230, 60, 80), (60, 120, 230), (240, 240, 250), (60, 190, 130), (240, 150, 40), (150, 80, 220)]
    cyc = 12.0 if kind == 'queue' else 16.0
    for i in range(8):
        ph = ((t - T0) / cyc + i / 8.0) % 1.0
        x = -320 + ph * (PW + 640)
        kd = kinds[i]; ww = {'car': 172, 'bike': 110, 'auto': 130, 'lorry': 280}[kd]
        _car(d, x, GY0 + 40, cols[i % len(cols)], 1.0, kd)
    # gold coins popping above pumps
    for i in range(10):
        ph = ((t - T0) * 0.45 + i * 0.1) % 1.0; xx = (330, 560, 790)[i % 3] + 20 * math.sin(i)
        yy = 330 - 140 * ph; a = int(255 * (1 - ph))
        d.ellipse((xx - 14, yy - 14, xx + 14, yy + 14), fill=(255, 214, 10, a), outline=(255, 255, 255, a), width=2)
    if title: d.text((PW // 2, 52), title, font=fnt(_fitsize(title, 46, PW - 100)), fill=WH + (255,), anchor='mm')
    if counter:
        lab, a0, a1 = counter; r = ease(cl((t - T0 - 0.4) / max(1.5, (T1 - T0) - 1.4))); v = a0 + (a1 - a0) * r
        d.rounded_rectangle((300, 92, PW - 300, 162), 20, fill=(8, 12, 40, 235), outline=YL + (255,), width=4)
        d.text((PW // 2, 130), f'{lab} {inr(v)}' if isinstance(a1, int) else f'{lab} {v:,.0f}', font=fnt(50), fill=YL + (255,), anchor='mm')
    show(cv, p, cx, cy, t, T0)


def evap(cv, t, T0, T1, cx, cy, loss_l=750, loss_rs=81000, show_money=True, col=CY):
    p, d = _scene_panel(col, ((30, 50, 110), (120, 90, 150)))
    GY0 = 330
    _ground(p, col, GY0, (80, 66, 56, 255)); d.rectangle((12, GY0, PW - 12, GY0 + 10), fill=(110, 150, 70, 255))
    # underground tank (cut-away)
    d.rounded_rectangle((330, 380, 770, 520), 60, fill=(120, 130, 160, 255), outline=(220, 225, 245, 255), width=6)
    lvl = 1.0 - 0.12 * ease(cl((t - T0) / max(2, (T1 - T0))))
    fh = 118 * lvl; d.rounded_rectangle((344, 520 - 8 - fh, 756, 512), 46, fill=(255, 190, 40, 255))
    d.text((550, 465), 'PETROL', font=fnt(44), fill=NV + (255,), anchor='mm')
    d.rectangle((540, GY0 - 40, 560, 382), fill=(190, 195, 215, 255)); d.rectangle((520, GY0 - 60, 580, GY0 - 40), fill=(220, 50, 50, 255))
    # tanker truck unloading
    tx0 = 70 + 0; d.rounded_rectangle((tx0, 190, tx0 + 250, 290), 40, fill=(220, 225, 240, 255)); d.rectangle((tx0 + 250, 230, tx0 + 320, 290), fill=(210, 60, 50, 255))
    for wx in (tx0 + 60, tx0 + 120, tx0 + 280): d.ellipse((wx - 24, 266, wx + 24, 314), fill=(20, 20, 30, 255))
    d.line((tx0 + 130, 292, 560, GY0 - 40), fill=(60, 60, 70, 255), width=10)
    # vapour wisps rising from fill pipe and tank vent
    for i in range(16):
        ph = ((t - T0) * 0.35 + i / 16.0) % 1.0
        for (bx, by) in ((570, GY0 - 62), (880, GY0 - 30)):
            xx = bx + 40 * math.sin(ph * 7 + i) + (i % 3) * 14; yy = by - 230 * ph
            r_ = 10 + 22 * ph; a = int(190 * (1 - ph))
            d.ellipse((xx - r_, yy - r_, xx + r_, yy + r_), outline=(200, 235, 255, a), width=4)
    # pump + car filling (right)
    _pump(d, 880, GY0 + 6, 0.9, glow=True); _car(d, 960, GY0 + 54, (60, 120, 230), 0.55)
    # sun
    d.ellipse((930, 40, 1030, 140), fill=(255, 210, 90, 255))
    if show_money:
        r = ease(cl((t - T0 - 0.6) / 2.2))
        d.rounded_rectangle((60, 520, 560, 596), 20, fill=(8, 12, 40, 235), outline=RD + (255,), width=4)
        d.text((310, 558), f'LOST {int(loss_l * r)} L  =  {rs_name(loss_rs * r)}', font=fnt(_fitsize('LOST 750 L  =  ₹81,000', 44, 470)), fill=RD + (255,), anchor='mm')
    show(cv, p, cx, cy, t, T0)


def moneyflow(cv, t, T0, T1, cx, cy, big=('OIL CO + TAX', 97, RD), small=('OWNER', 3, GR), title='WHERE ₹100 GOES', at=0.4):
    p, d = _scene_panel(CY, ((14, 20, 56), (36, 30, 84)))
    d.text((PW // 2, 54), title, font=fnt(_fitsize(title, 50, 900)), fill=CY + (255,), anchor='mm')
    _pump(d, 150, 520, 1.3, glow=True); d.text((150, 560), 'YOU PAY', font=fnt(40), fill=WH + (255,), anchor='mm')
    def bez(p0, p1, p2, k): return ((1 - k) ** 2 * p0[0] + 2 * (1 - k) * k * p1[0] + k * k * p2[0], (1 - k) ** 2 * p0[1] + 2 * (1 - k) * k * p1[1] + k * k * p2[1])
    S = (230, 420)
    targets = [((860, 190), big, 5), ((860, 470), small, 1)]
    for (E_, (lab, pc, c), n) in targets:
        k = cl((t - T0 - at) / 0.5)
        mid = (540, S[1] + (E_[1] - S[1]) * 0.25)
        for q in range(0, 40):
            pp = bez(S, mid, E_, q / 40); d.ellipse((pp[0] - 3, pp[1] - 3, pp[0] + 3, pp[1] + 3), fill=c + (int(90 * k),))
        ww = 170; hh = 150 if pc > 50 else 130
        a = eout_back(cl((t - T0 - at - 0.3) / 0.5))
        d.rounded_rectangle((E_[0] - 20, E_[1] - hh // 2, E_[0] + 190, E_[1] + hh // 2), 24, fill=(24, 28, 70, 255), outline=c + (255,), width=6)
        d.text((E_[0] + 85, E_[1] - 24), f'{pc}%', font=fnt(72 if pc > 50 else 64), fill=c + (255,), anchor='mm')
        d.text((E_[0] + 85, E_[1] + 40), lab, font=fnt(_fitsize(lab, 30, 176, lo=14)), fill=WH + (255,), anchor='mm')
        # coin stream
        cnt = 12 if pc > 50 else 3
        for i in range(cnt):
            ph = (((t - T0 - at) * 0.55 + i / cnt) % 1.0)
            if t - T0 < at: continue
            pp = bez(S, mid, E_, ph); r_ = 13
            if E_[0] - 40 < pp[0] < E_[0] + 210 and abs(pp[1] - E_[1]) < hh // 2 + 20: continue   # never draw a coin over the label box
            d.ellipse((pp[0] - r_, pp[1] - r_, pp[0] + r_, pp[1] + r_), fill=(255, 214, 10, 255), outline=(255, 255, 255, 255), width=2)
            d.text((pp[0], pp[1]), '₹', font=fnt(16), fill=NV + (255,), anchor='mm')
    show(cv, p, cx, cy, t, T0)


def teashop(cv, t, T0, T1, cx, cy, col=YL):
    p, d = _scene_panel(col, ((40, 24, 70), (120, 60, 70)))
    GY0 = 470
    _ground(p, col, GY0, (70, 50, 56, 255))
    # stall
    d.polygon([(40, 150), (520, 150), (570, 230), (0 + 40, 230)], fill=(220, 70, 70, 255))
    for i in range(6): d.polygon([(40 + i * 80, 150), (120 + i * 80, 150), (150 + i * 80 + 0, 230), (70 + i * 80, 230)], fill=(250, 245, 240, 255) if i % 2 else (220, 70, 70, 255))
    d.rectangle((60, 230, 80, GY0), fill=(150, 110, 70, 255)); d.rectangle((520, 230, 540, GY0), fill=(150, 110, 70, 255))
    d.rectangle((40, 360, 560, 386), fill=(170, 120, 70, 255)); d.rectangle((60, 386, 540, GY0), fill=(120, 80, 50, 255))
    # kettle with steam
    d.rounded_rectangle((90, 290, 210, 360), 20, fill=(190, 195, 210, 255)); d.polygon([(210, 310), (260, 280), (262, 292), (210, 332)], fill=(190, 195, 210, 255))
    for i in range(7):
        ph = ((t - T0) * 0.6 + i / 7) % 1.0; xx = 150 + 34 * math.sin(ph * 6 + i); yy = 280 - 150 * ph
        d.ellipse((xx - 12 - 12 * ph, yy - 12 - 12 * ph, xx + 12 + 12 * ph, yy + 12 + 12 * ph), fill=(255, 255, 255, int(120 * (1 - ph))))
    for i, x0 in enumerate((300, 380, 460)):
        d.polygon([(x0, 322), (x0 + 56, 322), (x0 + 48, 360), (x0 + 8, 360)], fill=(250, 245, 240, 255)); d.rectangle((x0 + 4, 326, x0 + 52, 338), fill=(200, 130, 70, 255))
    # price split card (right)
    a = eout_back(cl((t - T0 - 0.4) / 0.5))
    if a > 0.05:
        card = Image.new('RGBA', (460, 480), (0, 0, 0, 0)); dd = ImageDraw.Draw(card)
        dd.rounded_rectangle((4, 4, 456, 476), 28, fill=(14, 18, 48, 245), outline=YL + (255,), width=5)
        dd.text((230, 46), 'ONE TEA = ₹15', font=fnt(48), fill=YL + (255,), anchor='mm')
        rows = [('MILK', 5.5, BL), ('SUGAR + GAS', 3.5, ORG), ('TEA POWDER', 3.0, MG)]
        r = ease(cl((t - T0 - 1.2) / 1.6)); y = 100; x0 = 30; W0 = 400
        acc = 0
        for lab, v, c in rows:
            w = W0 * v / 15 * r; dd.rounded_rectangle((x0 + W0 * acc / 15 * r, y, x0 + W0 * acc / 15 * r + w, y + 44), 10, fill=c + (255,)); acc += v
        y = 168
        for lab, v, c in rows:
            dd.rounded_rectangle((x0, y, x0 + 26, y + 26), 6, fill=c + (255,)); dd.text((x0 + 42, y + 14), f'{lab}  ₹{v:g}', font=fnt(38), fill=WH + (255,), anchor='lm'); y += 50
        rr = eout_back(cl((t - T0 - 3.4) / 0.5))
        if rr > 0.05:
            dd.rounded_rectangle((30, 340, 430, 450), 22, fill=(8, 70, 50, 255), outline=GR + (255,), width=4)
            dd.text((230, 372), 'YOUR PROFIT', font=fnt(40), fill=WH + (255,), anchor='mm'); dd.text((230, 420), '₹3 - ₹4', font=fnt(64), fill=GR + (255,), anchor='mm')
        s_ = max(0.02, a); card = card.resize((int(460 * s_), int(480 * s_)), Image.BILINEAR)
        p.alpha_composite(card, (800 - card.width // 2, 310 - card.height // 2))
    show(cv, p, cx, cy, t, T0)


def lease(cv, t, T0, T1, cx, cy, own=False, col=ORG):
    p, d = _scene_panel(col, ((26, 34, 84), (70, 50, 110)))
    GY0 = 470; _ground(p, col, GY0, (60, 80, 70, 255)); d.rectangle((12, GY0, PW - 12, GY0 + 8), fill=(110, 180, 90, 255))
    # plot with fuel station
    d.rectangle((100, 360, 540, GY0), fill=(70, 72, 104, 255)); _canopy(d, 130, 510, 280, ph=150)
    for px in (230, 400): _pump(d, px, GY0 - 6, 0.8, glow=True)
    # fence + landlord house
    for xx in range(90, 560, 40): d.rectangle((xx, 420, xx + 10, GY0), fill=(210, 190, 150, 255))
    d.rectangle((80, 420, 560, 432), fill=(210, 190, 150, 255))
    d.rectangle((700, 330, 960, GY0), fill=(180, 120, 90, 255)); d.polygon([(680, 330), (830, 230), (980, 330)], fill=(130, 60, 60, 255)); d.rectangle((790, 400, 870, GY0), fill=(90, 50, 40, 255))
    d.rectangle((720, 360, 770, 410), fill=(250, 230, 140, 255)); d.rectangle((890, 360, 940, 410), fill=(250, 230, 140, 255))
    d.text((830, 290), 'LANDLORD' if not own else 'OWNER', font=fnt(34), fill=WH + (255,), anchor='mm')
    if not own:
        for i in range(7):
            ph = ((t - T0 - 0.4) * 0.5 + i / 7) % 1.0
            if t - T0 < 0.4: continue
            x = 540 + (700 - 540) * ph; y = 420 - 150 * math.sin(math.pi * ph) - 20
            d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=(255, 214, 10, 255), outline=WH + (255,), width=2); d.text((x, y), '₹', font=fnt(20), fill=NV + (255,), anchor='mm')
    a = eout_back(cl((t - T0 - 0.3) / 0.5))
    if a > .05:
        c_ = GR if own else RD
        d.rounded_rectangle((220, 60, 880, 178), 26, fill=(14, 18, 48, 240), outline=c_ + (255,), width=5)
        d.text((550, 96), 'OWN LAND: NO RENT' if own else 'RENT EVERY MONTH', font=fnt(40), fill=WH + (255,), anchor='mm'); d.text((550, 146), '₹0' if own else rs_name(150000), font=fnt(54), fill=c_ + (255,), anchor='mm')
    show(cv, p, cx, cy, t, T0)


def income(cv, t, T0, T1, cx, cy, items=(), title='EXTRA INCOME', col=GR, at=None):
    """items: (icon, label, amount_text); icon in oil/atm/shop/ev/car"""
    p, d = _scene_panel(col, ((14, 22, 60), (34, 30, 84)))
    d.text((PW // 2, 52), title, font=fnt(_fitsize(title, 48, 900)), fill=col + (255,), anchor='mm')
    n = len(items); w = (PW - 80) // n
    for i, (ic, lab, amt) in enumerate(items):
        ta = at[i] if at else 0.5 + i * max(1.2, (T1 - T0 - 1.6) / n)
        a = eout_back(cl((t - T0 - ta) / 0.5))
        if a <= 0.03: continue
        card = Image.new('RGBA', (w - 20, 470), (0, 0, 0, 0)); dd = ImageDraw.Draw(card); W_ = w - 20
        dd.rounded_rectangle((3, 3, W_ - 3, 467), 26, fill=(24, 30, 76, 255), outline=col + (255,), width=5)
        mx, my = 100, 100; big = W_ > 600
        ico = Image.new('RGBA', (200, 200), (0, 0, 0, 0)); dd0 = dd; dd = ImageDraw.Draw(ico)
        if ic == 'oil':
            dd.rounded_rectangle((mx - 50, my - 40, mx + 50, my + 70), 14, fill=(255, 200, 40, 255)); dd.rectangle((mx - 20, my - 62, mx + 24, my - 40), fill=(200, 60, 50, 255)); dd.ellipse((mx - 20, my - 4, mx + 20, my + 36), fill=NV + (255,))
        elif ic == 'atm':
            dd.rounded_rectangle((mx - 50, my - 70, mx + 50, my + 80), 12, fill=(70, 140, 255, 255)); dd.rectangle((mx - 36, my - 54, mx + 36, my - 6), fill=(15, 25, 60, 255)); dd.rectangle((mx - 30, my + 20, mx + 30, my + 32), fill=NV + (255,)); dd.text((mx, my - 30), '₹', font=fnt(34), fill=GR + (255,), anchor='mm')
        elif ic == 'shop':
            dd.polygon([(mx - 64, my - 20), (mx - 50, my - 62), (mx + 50, my - 62), (mx + 64, my - 20)], fill=(230, 70, 70, 255)); dd.rectangle((mx - 54, my - 20, mx + 54, my + 70), fill=(250, 240, 220, 255)); dd.rectangle((mx - 16, my + 10, mx + 16, my + 70), fill=(120, 80, 60, 255))
        elif ic == 'ev':
            dd.rounded_rectangle((mx - 38, my - 70, mx + 38, my + 76), 14, fill=(60, 220, 140, 255)); dd.polygon([(mx + 8, my - 44), (mx - 18, my + 6), (mx - 2, my + 6), (mx - 8, my + 50), (mx + 20, my - 8), (mx + 4, my - 8)], fill=NV + (255,))
        else:
            dd.ellipse((mx - 50, my - 50, mx + 50, my + 50), fill=(255, 214, 10, 255)); dd.text((mx, my), '₹', font=fnt(70), fill=NV + (255,), anchor='mm')
        sc_ = 1.9 if big else 1.0; ico = ico.resize((int(200 * sc_), int(200 * sc_)), Image.BILINEAR); card.alpha_composite(ico, (W_ // 2 - ico.width // 2, 150 - ico.height // 2 + (0 if big else 0)))
        dd = dd0
        dd.text((W_ // 2, 290 + (60 if big else 0)), lab, font=fnt(_fitsize(lab, 42, W_ - 30)), fill=WH + (255,), anchor='mm')
        dd.text((W_ // 2, 390 + (20 if big else 0)), amt, font=fnt(_fitsize(amt, 52, W_ - 30)), fill=YL + (255,), anchor='mm')
        s_ = max(0.02, a); card = card.resize((max(1, int(W_ * s_)), int(470 * s_)), Image.BILINEAR)
        p.alpha_composite(card, (40 + i * w + w // 2 - card.width // 2, 340 - card.height // 2))
    show(cv, p, cx, cy, t, T0)


_FC = {}
def fullclip(cv, t, T0, name='k_full_welcome'):
    import os
    fd = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clips', name)
    if name not in _FC: _FC[name] = len([f for f in os.listdir(fd) if f.endswith('.jpg')])
    i = max(0, min(_FC[name] - 1, int((t - T0) * 24)))
    cv.alpha_composite(Image.open(f'{fd}/{i:04d}.jpg').convert('RGBA'))


for _n in ('fullclip ledger eq donut bars checklist compare station evap moneyflow teashop lease income inr rs').split():
    setattr(I, _n, globals()[_n])
