"""More 2D story animations + charts + clip player. All registered on info (I.<name>)."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter
import info as I
from engine import WH, YL, CY, RD, MG, GR, NV
import tiger2d, forest2d

PW, PH = I.PW, I.PH
def _mask():
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle((14, 14, PW - 14, PH - 14), 30, fill=255); return m
_MK = None
def clipin(p, im):
    global _MK
    if _MK is None: _MK = _mask()
    im = im.convert('RGBA'); im.putalpha(Image.composite(im.getchannel('A'), Image.new('L', im.size, 0), _MK)); p.alpha_composite(im)
def label(d, txt, r, t0=0.4, y=560, col=YL):
    k = I.eout_back(I.cl((r - t0) / 0.4))
    if k < 0.05: return
    sz = int(30 * k); tw = I.fnt(sz).getlength(txt)
    d.rounded_rectangle((PW / 2 - tw / 2 - 18, y - 24, PW / 2 + tw / 2 + 18, y + 24), 18, fill=(10, 14, 40, 230), outline=col + (255,), width=3)
    I.ctext(d, (PW / 2, y), txt, sz, col)

# ---------------------------------------------------------------- clip player (clip3d is only its old name)
_CL = {}
def clip_width(name):
    fd = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clips', name, '0000.jpg')
    return Image.open(fd).width if os.path.exists(fd) else 0
def object_meta(name):
    '''type and times of an object infographic (tools/object_info.py)'''
    import json
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clips', name, 'meta.json')
    return json.load(open(f)) if name.startswith('obj_') and os.path.exists(f) else None
def clip3d(cv, t, T0, T1, cx, cy, name='dart', cap=None, off=0.0, warp=None, **kw):
    r = t - T0 + off
    if warp:
        import numpy as _np
        r = float(_np.interp(t - T0, [w[0] for w in warp], [w[1] for w in warp]))
    if name.startswith('obj_') and not kw.get('full'): name += '_box'      # object infographics have their own frames for the box
    fd = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clips', name)
    n = _CL.get(name)
    if n is None: n = _CL[name] = len([f for f in os.listdir(fd) if f.endswith('.jpg')])
    i = max(0, min(n - 1, int(r * 24)))
    fr = Image.open(f'{fd}/{i:04d}.jpg').convert('RGBA')
    if kw.get('full'):                                   # full screen, no panel (scenes without the presenter)
        k = max(1920 / fr.width, 1080 / fr.height); fr = fr.resize((round(fr.width * k), round(fr.height * k)), Image.LANCZOS) if abs(k - 1) > .001 else fr
        cv.paste(fr.crop(((fr.width - 1920) // 2, (fr.height - 1080) // 2, (fr.width - 1920) // 2 + 1920, (fr.height - 1080) // 2 + 1080)), (0, 0)); return
    if fr.width != 1068:                                 # full-size frames shown in the panel
        fr = fr.resize((1068, round(fr.height * 1068 / fr.width)), Image.LANCZOS); y = (fr.height - 588) // 2; fr = fr.crop((0, y, 1068, y + 588))
    p, d = I.frame(CY)
    bg = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); bg.paste(fr, (16, 16)); clipin(p, bg); d = ImageDraw.Draw(p)
    if cap: label(d, cap, r, 0.6)
    I.show(cv, p, cx, cy, t, T0)

# ---------------------------------------------------------------- 2D: no clear shot (sight line blocked)
def _sky(col):
    s = Image.new('RGBA', (PW, PH), col + (255,)); return s
def noshot(cv, t, T0, T1, cx, cy, **kw):
    r = t - T0; p, d = I.frame(CY)
    L = forest2d._layers('dawn'); clipin(p, _sky((60, 80, 120))); p.alpha_composite(L['back'])
    tg = tiger2d.tiger(0.7, 0, -1); p.alpha_composite(tg, (760, 446 - tg.height))
    p.alpha_composite(L['front']); d = ImageDraw.Draw(p)
    # vet silhouette
    vx, vy = 130, 470
    d.ellipse((vx - 22, vy - 150, vx + 22, vy - 106), fill=(30, 40, 30, 255)); d.rounded_rectangle((vx - 30, vy - 110, vx + 30, vy - 10), 14, fill=(60, 80, 50, 255))
    d.line((vx + 10, vy - 90, vx + 120, vy - 100), fill=(30, 30, 30, 255), width=10)
    k = I.ease(I.cl((r - 0.6) / 1.2)); ex, ey = vx + 120 + (820 - vx - 120) * k, vy - 100 + (395 - vy + 100) * k
    for j in range(0, 30):
        u = j / 30
        if u > k or j % 2: continue
        d.line((vx + 120 + (820 - vx - 120) * u, vy - 100 + (395 - vy + 100) * u, vx + 120 + (820 - vx - 120) * (u + 1 / 30), vy - 100 + (395 - vy + 100) * (u + 1 / 30)), fill=YL + (255,), width=5)
    if r > 1.9:
        kk = I.eout_back(I.cl((r - 1.9) / 0.35)); bx, by = 560, 410
        d.line((bx - 30 * kk, by - 30 * kk, bx + 30 * kk, by + 30 * kk), fill=RD + (255,), width=10); d.line((bx + 30 * kk, by - 30 * kk, bx - 30 * kk, by + 30 * kk), fill=RD + (255,), width=10)
    label(d, 'BUSHES BLOCK THE LINE OF SIGHT', r, 2.2)
    I.show(cv, p, cx, cy, t, T0)

# ---------------------------------------------------------------- 2D: dart hits, tiger runs into bush
def bushrun(cv, t, T0, T1, cx, cy, **kw):
    r = t - T0; p, d = I.frame(CY)
    L = forest2d._layers('dawn'); clipin(p, _sky((240, 170, 110))); p.alpha_composite(L['back'])
    run = I.ease(I.cl((r - 1.4) / 1.6)); tx = 300 + 600 * run
    tg = tiger2d.tiger(0.8, r * 7 if 1.4 < r < 3.0 else 0, 1); ty = 430 - tg.height + 50 * run
    p.alpha_composite(tg, (int(tx), int(ty)))
    p.alpha_composite(L['front']); d = ImageDraw.Draw(p)
    k = I.cl((r - 0.3) / 0.9); dx = 30 + (tx + 60 - 30) * k
    if r < 1.4: d.line((dx - 50, 330, dx, 334), fill=(220, 220, 220, 255), width=6); d.polygon([(dx - 60, 324), (dx - 44, 334), (dx - 60, 344)], fill=(255, 60, 140, 255))
    if 1.2 < r < 1.7: d.ellipse((tx + 20, 300, tx + 120, 400), outline=(255, 255, 255, 220), width=6)
    if r > 1.6: label(d, 'DART HIT. TIGER RAN INTO THE BUSH', r, 1.8)
    I.show(cv, p, cx, cy, t, T0)

# ---------------------------------------------------------------- 2D: morning fog lowers visibility
def fog(cv, t, T0, T1, cx, cy, **kw):
    r = t - T0; p, d = I.frame(CY)
    L = forest2d._layers('fog'); clipin(p, _sky((200, 190, 170))); p.alpha_composite(L['back'])
    tg = tiger2d.tiger(0.7, r * 4, 1); p.alpha_composite(tg, (int(520 + 60 * math.sin(r * .5)), 446 - tg.height))
    p.alpha_composite(L['front'])
    f = I.ease(I.cl((r - 0.5) / 2.5))
    fog = Image.new('RGBA', (PW, PH), (235, 235, 240, int(200 * f))); clipin(p, fog)
    d = ImageDraw.Draw(p)
    # visibility meter
    d.rounded_rectangle((60, 60, 420, 110), 20, fill=(15, 20, 50, 230), outline=CY + (255,), width=3)
    w = int(330 * (1 - 0.8 * f)); d.rounded_rectangle((75, 72, 75 + w, 98), 12, fill=(GR if f < 0.5 else RD) + (255,))
    I.ctext(d, (240, 132), 'VISIBILITY', 26, (30, 40, 70))
    label(d, 'FOG = NO SAFE DART AIM', r, 2.6, col=RD)
    I.show(cv, p, cx, cy, t, T0)

# ---------------------------------------------------------------- 2D: small quiet team vs big noisy crowd
def quiet(cv, t, T0, T1, cx, cy, **kw):
    r = t - T0; p, d = I.frame(CY)
    L = forest2d._layers('night'); clipin(p, _sky((50, 70, 100))); p.alpha_composite(L['back']); p.alpha_composite(L['front']); d = ImageDraw.Draw(p)
    def person(x, y, col):
        d.ellipse((x - 14, y - 70, x + 14, y - 42), fill=(220, 180, 150, 255)); d.rounded_rectangle((x - 18, y - 42, x + 18, y + 10), 8, fill=col + (255,))
    side = 0 if r < 3.2 else 1
    if side == 0:
        for j in range(12): person(120 + j * 34, 520 + (j % 2) * 8, (200, 80, 80))
        for j in range(4):
            rr = ((r * 120 + j * 60) % 260) + 40; d.arc((300 - rr, 420 - rr, 300 + rr, 420 + rr), -60, 60, fill=RD + (int(255 * (1 - rr / 300)),), width=6)
        tx = 640 + 320 * I.ease(I.cl((r - 0.8) / 1.6)); tg = tiger2d.tiger(0.6, r * 8, 1); p.alpha_composite(tg, (int(tx), 446 - tg.height))
        label(d, 'BIG NOISY TEAM: TIGER PANICS', r, 0.5, col=RD)
    else:
        for j in range(2): person(260 + j * 50, 520, (80, 120, 60))
        rr = 30 + 10 * math.sin(r * 4); d.arc((285 - rr, 420 - rr, 285 + rr, 420 + rr), -60, 60, fill=GR + (200,), width=4)
        tg = tiger2d.tiger(0.6, 0, 1); p.alpha_composite(tg, (640, 446 - tg.height))
        label(d, 'SMALL QUIET TEAM: TIGER STAYS CALM', r, 3.3, col=GR)
    I.show(cv, p, cx, cy, t, T0)

# ---------------------------------------------------------------- 2D: fake forwards on a phone
def forward(cv, t, T0, T1, cx, cy, **kw):
    r = t - T0; p, d = I.frame(CY)
    px, py = 380, 40; d.rounded_rectangle((px, py, px + 340, py + 540), 40, fill=(20, 22, 30, 255), outline=(120, 130, 150, 255), width=6)
    d.rounded_rectangle((px + 18, py + 50, px + 322, py + 500), 18, fill=(230, 236, 228, 255))
    msgs = [('OLD VIDEO: TIGER ON ROAD!!', RD), ('FORWARD TO ALL!!', RD), ('UNVERIFIED NEWS', RD)]
    for i, (m, c) in enumerate(msgs):
        k = I.eout_back(I.cl((r - 0.5 - i * 0.7) / 0.35))
        if k < 0.05: continue
        y = py + 90 + i * 120; d.rounded_rectangle((px + 40, y, px + 40 + 260 * k, y + 80), 16, fill=(210, 250, 200, 255))
        if k > 0.6: I.ctext(d, (px + 170, y + 40), m, 18, (40, 40, 40))
        if r > 2.8 + i * 0.3:
            d.line((px + 36, y - 4, px + 304, y + 84), fill=RD + (255,), width=8); d.line((px + 304, y - 4, px + 36, y + 84), fill=RD + (255,), width=8)
    if r > 3.8:
        k = I.eout_back(I.cl((r - 3.8) / 0.4)); d.rounded_rectangle((760, 220, 1060, 380), 24, fill=(15, 40, 30, 240), outline=GR + (255,), width=5)
        I.ctext(d, (910, 270), 'CHECK FIRST', int(34 * k), GR); I.ctext(d, (910, 330), 'SHARE ONLY OFFICIAL', int(22 * k), WH)
    I.show(cv, p, cx, cy, t, T0)

# ---------------------------------------------------------------- charts
def bars(cv, t, T0, T1, cx, cy, title='TIGER ACTIVITY BY TIME', items=(('NIGHT', 0.9), ('DAWN', 0.8), ('MORNING', 0.3), ('NOON', 0.1), ('EVENING', 0.6)), foot=None, col=None, **kw):
    r = t - T0; p, d = I.frame(CY)
    I.ctext(d, (PW // 2, 70), title, 46, YL)
    n = len(items); bw = 120; gap = (PW - 160 - n * bw) / max(1, n - 1)
    for i, (lab, v) in enumerate(items):
        k = I.ease(I.cl((r - 0.5 - i * 0.25) / 0.8)); x0 = 80 + i * (bw + gap); hh = 340 * v * k
        c = col[i] if col else (GR if v >= 0.6 else (YL if v >= 0.3 else (120, 130, 160)))
        d.rounded_rectangle((x0, 470 - hh, x0 + bw, 470), 14, fill=c + (255,))
        I.ctext(d, (x0 + bw / 2, 505), lab, 26, WH)
    d.line((60, 472, PW - 60, 472), fill=(120, 130, 170, 255), width=3)
    if foot and r > 1.8: I.ctext(d, (PW // 2, 565), foot, 30, CY)
    I.show(cv, p, cx, cy, t, T0)

def checklist(cv, t, T0, T1, cx, cy, title='5 REASONS', items=(), **kw):
    r = t - T0; p, d = I.frame(CY)
    I.ctext(d, (PW // 2, 66), title, 48, YL)
    dur = max(2.0, (T1 - T0) - 1.0)
    for i, it in enumerate(items):
        k = I.eout_back(I.cl((r - 0.5 - i * dur / len(items) * 0.8) / 0.35))
        if k < 0.05: continue
        y = 135 + i * 88
        d.rounded_rectangle((140, y, 140 + 820 * k, y + 70), 20, fill=(20, 26, 70, 240), outline=[MG, CY, YL, GR, RD][i % 5] + (255,), width=4)
        d.ellipse((156, y + 10, 206, y + 60), fill=[MG, CY, YL, GR, RD][i % 5] + (255,)); I.ctext(d, (181, y + 35), str(i + 1), 32, NV)
        if k > 0.6: I.ctext(d, (580, y + 35), it, 32, WH)
    I.show(cv, p, cx, cy, t, T0)

def vs2(cv, t, T0, T1, cx, cy, L=('SHOOT', 'NOT ALLOWED'), R=('DART', 'LIVE CAPTURE'), title='COURT ORDER', **kw):
    r = t - T0; p, d = I.frame(CY)
    I.ctext(d, (PW // 2, 66), title, 46, YL)
    for side, (a, b), col, ok, x in ((0, L, RD, False, 290), (1, R, GR, True, 810)):
        k = I.eout_back(I.cl((r - 0.5 - side * 0.6) / 0.4))
        if k < 0.05: continue
        d.rounded_rectangle((x - 210 * k, 130, x + 210 * k, 520), 30, fill=(18, 22, 60, 240), outline=col + (255,), width=6)
        if k > 0.6:
            I.ctext(d, (x, 230), a, 64, WH); I.ctext(d, (x, 300), b, 32, col)
            if ok:
                d.line((x - 60, 410, x - 15, 455, x + 70, 360), fill=GR + (255,), width=18, joint='curve')
            else:
                d.line((x - 55, 355, x + 55, 465), fill=RD + (255,), width=18); d.line((x + 55, 355, x - 55, 465), fill=RD + (255,), width=18)
    I.ctext(d, (PW // 2, 325), 'VS', 52, MG)
    I.show(cv, p, cx, cy, t, T0)

def dartbar(cv, t, T0, T1, cx, cy, **kw):
    r = t - T0; p, d = I.frame(CY)
    I.ctext(d, (PW // 2, 70), 'AFTER THE DART HITS', 46, YL)
    x0, x1, y = 100, 1000, 300
    d.rounded_rectangle((x0, y - 30, x1, y + 30), 30, fill=(30, 36, 80, 255))
    z0 = x0 + (x1 - x0) * 15 / 25; z1 = x0 + (x1 - x0) * 20 / 25
    d.rounded_rectangle((z0, y - 30, z1, y + 30), 10, fill=(255, 190, 40, 255))
    k = I.cl((r - 0.6) / max(2, (T1 - T0) - 2.5)); xx = x0 + (x1 - x0) * k
    d.rounded_rectangle((x0, y - 30, xx, y + 30), 30, fill=(255, 80, 100, 200))
    for m in (0, 5, 10, 15, 20, 25):
        X = x0 + (x1 - x0) * m / 25; d.line((X, y + 36, X, y + 52), fill=WH + (255,), width=3); I.ctext(d, (X, y + 80), f'{m}', 28, WH)
    I.ctext(d, ((z0 + z1) / 2, y - 70), 'FIND IT BY 15-20 MIN', 30, YL)
    I.ctext(d, (PW // 2, 470), 'OR IT LIES DOWN DEEP IN THE BUSH', 32, RD)
    I.ctext(d, (PW // 2, 412), 'MINUTES', 24, (160, 170, 210))
    I.show(cv, p, cx, cy, t, T0)

def scorecard(cv, t, T0, T1, cx, cy, good=(), bad=(), **kw):
    r = t - T0; p, d = I.frame(CY)
    I.ctext(d, (PW // 2, 60), 'HONEST SCORECARD', 46, YL)
    for col_i, (items, col, head, x) in enumerate(((good, GR, 'STRENGTHS', 290), (bad, RD, 'CHALLENGES', 810))):
        k0 = I.eout_back(I.cl((r - 0.4 - col_i * 0.5) / 0.35))
        if k0 < 0.05: continue
        I.ctext(d, (x, 125), head, int(38 * k0), col)
        for i, it in enumerate(items):
            k = I.eout_back(I.cl((r - 0.9 - col_i * 0.5 - i * 0.4) / 0.35))
            if k < 0.05: continue
            y = 170 + i * 120
            d.rounded_rectangle((x - 230 * k, y, x + 230 * k, y + 96), 20, fill=(18, 22, 60, 240), outline=col + (255,), width=4)
            if k > 0.6:
                for j, ln in enumerate(it.split('|')): I.ctext(d, (x, y + 30 + j * 36 if '|' in it else y + 48), ln, 28, WH)
    I.show(cv, p, cx, cy, t, T0)


# ---------------------------------------------------------------- money-math painters (scoreboard, cutoff zones, rupee math)
def _rs(v):
    """Indian rupee text with lakh/crore style grouping: 1234567 -> 12,34,567"""
    neg = v < 0; frac = abs(v) - int(abs(v)); dec = '' if frac < 0.005 else ('%.2f' % frac)[1:]; v = int(abs(v)); s = str(v)
    if len(s) > 3:
        h, t3 = s[:-3], s[-3:]; parts = []
        while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ','.join(parts + [t3])
    return ('-' if neg else '') + '\u20b9' + s + dec

def scoreboard(cv, t, T0, T1, cx, cy, rows=(), title='SCOREBOARD 1', title2='SCOREBOARD 2 (AFTER THE TWIST)', twist=None, twist_at=0.55, unit='\u20b9', lower_is_better=False, **kw):
    """rows = [(name, v1, v2)]. Phase 1 ranks by v1; at twist_at (fraction of scene) the values morph to v2 and the rows SWAP places
    with an eased slide; badges: green = moved up / better, red = moved down / worse. twist = short text banner shown at the swap."""
    r = t - T0; dur = max(1.0, T1 - T0); p, d = I.frame(CY)
    n = len(rows); sw = I.ease(I.cl((r - twist_at * dur) / 1.1)); ph2 = sw > 0.01
    I.ctext(d, (PW // 2, 52), title2 if sw > 0.5 else title, 40, YL)
    key = (lambda v: v) if lower_is_better else (lambda v: -v)
    o1 = sorted(range(n), key=lambda i: key(rows[i][1])); o2 = sorted(range(n), key=lambda i: key(rows[i][2]))
    rk1 = {i: o1.index(i) for i in range(n)}; rk2 = {i: o2.index(i) for i in range(n)}
    mx = max(max(x[1], x[2]) for x in rows) or 1; rh = min(120, (PH - 170) // max(n, 1)); top = 100
    order = sorted(range(n), key=lambda i: rk1[i] - rk2[i]); pos = {i: rk1[i] + (rk2[i] - rk1[i]) * sw for i in range(n)}      # the row that moves up passes in front
    for z, i in enumerate(order):
        name, v1, v2 = rows[i]; clear = all(abs(pos[i] - pos[j]) > 0.8 for j in order[z + 1:])      # a row that is being passed hides its text
        k = I.eout_back(I.cl((r - 0.3 - rk1[i] * 0.25) / 0.4))
        if k < 0.04: continue
        y = top + pos[i] * rh
        v = v1 + (v2 - v1) * sw; moved = rk2[i] - rk1[i]
        col = GR if (sw > 0.9 and moved < 0) else RD if (sw > 0.9 and moved > 0) else CY
        x0, x1 = 80, PW - 80; bw = (x1 - x0 - 330) * (v / mx) * k
        d.rounded_rectangle((x0, y, x1, y + rh - 14), 18, fill=(18, 22, 60, 255), outline=col + (255,), width=4)
        d.rounded_rectangle((x0 + 12, y + 12, x0 + 12 + max(8, bw), y + rh - 26), 12, fill=col + (140,))
        if clear: I.ctext(d, (x0 + 24, y + (rh - 14) / 2), name, 34, WH, anchor='lm'); I.ctext(d, (x1 - 20, y + (rh - 14) / 2), unit + f'{v:,.0f}' if unit != '\u20b9' else _rs(round(v)), 38, YL, anchor='rm')
        d.ellipse((x0 - 22, y + 14, x0 + 18, y + 54), fill=(10, 14, 40, 255), outline=col + (255,), width=3)
        if clear: I.ctext(d, (x0 - 2, y + 34), str(int(round(pos[i] + 1))), 26, WH)
        if sw > 0.9 and moved != 0:
            bk = I.eout_back(I.cl((r - twist_at * dur - 1.1) / 0.35))
            if bk > 0.05:
                bc = GR if moved < 0 else RD; bx = x1 - 330
                d.rounded_rectangle((bx - 60 * bk, y + 14, bx + 60 * bk, y + 54), 16, fill=bc + (255,))
                I.ctext(d, (bx, y + 34), ('\u25b2 ' if moved < 0 else '\u25bc ') + str(abs(moved)), int(26 * bk), WH)
    if twist and abs(sw - 0.5) < 0.5:
        tk = I.eout_back(I.cl((r - twist_at * dur + 0.4) / 0.35)) * (1 - I.cl((r - twist_at * dur - 1.6) / 0.4))
        if tk > 0.05:
            d.rounded_rectangle((PW // 2 - 300 * tk, PH - 92, PW // 2 + 300 * tk, PH - 36), 22, fill=RD + (255,), outline=WH + (255,), width=3)
            I.ctext(d, (PW // 2, PH - 64), twist, int(30 * tk), WH)
    I.show(cv, p, cx, cy, t, T0)

def cutoff_zones(cv, t, T0, T1, cx, cy, zones=(('MONEY TRAP', 'BELOW 20 KM', RD), ('CAREFUL', '20 TO 40 KM', YL), ('WINNER', 'ABOVE 40 KM', GR)),
                 options=(), title='WHO WINS?', verdict=None, win=None, **kw):
    """zones = 3 (label, range text, colour) left to right, always results (MONEY TRAP / CAREFUL / WINNER, LOSS / BREAK-EVEN / PROFIT), never orders;
    options = [(name, position 0..1, zone_index)] drop onto the bar one by one with a pin;
    win = dict(zone=2, amount=100000, label='SAVED IN 5 YEARS', at=seconds): the winning zone lights up and its rupee amount counts up big;
    verdict = text banner at the end when there is no amount (for example 'EV COSTS LESS')."""
    r = t - T0; p, d = I.frame(CY); I.ctext(d, (PW // 2, 52), title, 42, YL)
    bx0, bx1, by = 70, PW - 70, 190; zw = (bx1 - bx0) / 3; end = 1.4 + len(options) * 0.9
    wt = (win.get('at') if win and win.get('at') is not None else end + 0.3) if win else 0
    wk = I.ease(I.cl((r - wt) / 0.35)) if win else 0
    for i, (lab, rng, col) in enumerate(zones):
        k = I.ease(I.cl((r - 0.2 - i * 0.3) / 0.5)); x0 = bx0 + i * zw; on = win and i == win.get('zone', 2)
        g = 8 * wk if on else 0; al = int(150 + 90 * wk) if on else int(150 - 90 * wk); hh = (74 + g) * k
        if on and wk > 0.05: d.rounded_rectangle((x0 - 3, by - hh - 7, x0 + zw + 3, by + hh + 7), 30, outline=WH + (int(150 + 100 * math.sin(r * 6)) if wk > .95 else int(200 * wk),), width=5)
        d.rounded_rectangle((x0 + 4, by - hh, x0 + zw - 4, by + hh), 22, fill=col + (al,), outline=col + (255,), width=4)
        if k > 0.7:
            tc = (8, 16, 40) if on and wk > .5 else WH; I.ctext(d, (x0 + zw / 2, by - 22), lab, int(42 + (6 * wk if on and len(lab) < 9 else 0)), tc); I.ctext(d, (x0 + zw / 2, by + 30), rng, 31, tc)
    for j, (name, pos, zi) in enumerate(options):
        k = I.eout_back(I.cl((r - 1.4 - j * 0.9) / 0.5))
        if k < 0.05: continue
        px = bx0 + pos * (bx1 - bx0); drop = (1 - min(1.0, k)) * 80; col = zones[zi][2]
        d.polygon([(px, by + 88 - drop), (px - 16, by + 118 - drop), (px + 16, by + 118 - drop)], fill=WH + (255,))
        near = any(abs(q[1] - pos) * (bx1 - bx0) < 270 for q in options[:j]); yy = by + 152 + (j % 2 if near else 0) * 66 - drop
        d.rounded_rectangle((px - 125, yy - 31, px + 125, yy + 31), 16, fill=(10, 14, 40, 245), outline=col + (255,), width=4)
        I.ctext(d, (px, yy), name, max(8, int(34 * min(1, k))), WH)
    if win:
        vk = I.eout_back(I.cl((r - wt) / 0.4)); col = zones[win.get('zone', 2)][2]
        if vk > 0.05:
            m = min(1, vk); y0 = PH - 170; d.rounded_rectangle((PW // 2 - 400 * m, y0, PW // 2 + 400 * m, PH - 34), 28, fill=(8, 12, 34, 250), outline=col + (255,), width=6)
            n = int(round(win['amount'] * I.ease(I.cl((r - wt - 0.1) / 0.9))))
            I.ctext(d, (PW // 2, y0 + 52), _rs(n), int(74 * m), col); I.ctext(d, (PW // 2, y0 + 108), win.get('label', 'SAVED'), int(34 * m), WH)
    elif verdict:
        vk = I.eout_back(I.cl((r - end - 0.4) / 0.4))
        if vk > 0.05:
            d.rounded_rectangle((PW // 2 - 360 * vk, PH - 112, PW // 2 + 360 * vk, PH - 40), 24, fill=YL + (255,))
            I.ctext(d, (PW // 2, PH - 76), verdict, int(42 * vk), (20, 20, 40))
    I.show(cv, p, cx, cy, t, T0)

def rupee_math(cv, t, T0, T1, cx, cy, lines=(), title='THE REAL MATH', total_label='LEFT IN HAND', at=None, tot_at=None, **kw):
    """lines = [(label, amount)] with + or - amounts; each line slides in on the beat, a running total ticks after it; the final total counts in red or green."""
    r = t - T0; p, d = I.frame(CY); I.ctext(d, (PW // 2, 52), title, 42, YL)
    run = 0; rh = min(118, (PH - 266) // max(len(lines), 1)); fs = int(rh * 0.36); fa = int(rh * 0.42)
    for i, (lab, amt) in enumerate(lines):
        k = I.eout_back(I.cl((r - (at[i] if at else 0.5 + i * 0.9)) / 0.4))
        if k < 0.04: continue
        run += amt; y = 100 + i * rh; col = GR if amt >= 0 else RD
        d.rounded_rectangle((90, y, PW - 90, y + rh - 12), 16, fill=(18, 22, 60, 240), outline=col + (255,), width=3)
        I.ctext(d, (120, y + (rh - 12) / 2), lab, max(8, int(fs * min(1, k))), WH, anchor='lm')
        I.ctext(d, (PW - 120, y + (rh - 12) / 2), ('+' if amt >= 0 else '') + _rs(amt), max(8, int(fa * min(1, k))), col, anchor='rm')
    done = r > 0.5 + len(lines) * 0.9 + 0.2
    yt = 100 + len(lines) * rh + 18     # the total box ends 40 px above the panel border
    tk = I.eout_back(I.cl((r - (tot_at if tot_at is not None else 0.7 + len(lines) * 0.9)) / 0.5))
    if tk > 0.05:
        col = GR if run >= 0 else RD
        hb = 108 * min(1, tk); d.rounded_rectangle((90, yt, PW - 90, yt + hb), 24, fill=col + (255,), outline=WH + (255,), width=4)
        if tk > 0.6: I.ctext(d, (120, yt + 54), total_label, 44, WH, anchor='lm'); I.ctext(d, (PW - 120, yt + 54), '= ' + _rs(run), int(62 * min(1, tk)), WH, anchor='rm')
    I.show(cv, p, cx, cy, t, T0)

for _n in ('scoreboard', 'cutoff_zones', 'rupee_math', 'clip3d', 'noshot', 'bushrun', 'fog', 'quiet', 'forward', 'bars', 'checklist', 'vs2', 'dartbar', 'scorecard'):
    setattr(I, _n, globals()[_n])
