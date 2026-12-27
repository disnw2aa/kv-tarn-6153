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
    '''type and times of an object infographic (tools/infographic.py)'''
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


for _n in ('clip3d', 'noshot', 'bushrun', 'fog', 'quiet', 'forward'):
    setattr(I, _n, globals()[_n])
