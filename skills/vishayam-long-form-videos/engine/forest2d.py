"""2D side-view forest-density diagram: drone thermal scan blocked by canopy, tiger hidden in bush, dart clock.
Registered as info.forest_density."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import info as I
from engine import WH, YL, CY, RD, MG
import tiger2d

_static = {}
def _layers(mood='night'):
    import scenery2d
    return scenery2d.layers(mood)

def _layers_old():
    if _static: return _static
    PW, PH = I.PW, I.PH
    rr = random.Random(5)
    back = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(back)
    d.rectangle((14, 470, PW - 14, PH - 14), fill=(40, 28, 18, 255))                  # soil
    for i in range(16):                                                               # back trees
        x = 40 + i * 70 + rr.randint(-15, 15); h = rr.randint(200, 280)
        d.rectangle((x - 7, 470 - h + 40, x + 7, 470), fill=(30, 45, 35, 255))
        d.ellipse((x - 60, 470 - h - 30, x + 60, 470 - h + 80), fill=(20, 70, 45, 255))
    front = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); f = ImageDraw.Draw(front)
    for i in range(22):                                                               # canopy (dense)
        x = 20 + i * 50 + rr.randint(-10, 10); y = 200 + rr.randint(-25, 20)
        f.ellipse((x - 70, y - 45, x + 70, y + 55), fill=(30 + rr.randint(0, 20), 120 + rr.randint(0, 40), 60, 255))
    for i in range(26):                                                               # bushes / thorns
        x = 10 + i * 44 + rr.randint(-8, 8); y = 445 + rr.randint(-10, 10)
        f.ellipse((x - 48, y - 55, x + 48, y + 35), fill=(25 + rr.randint(0, 25), 105 + rr.randint(0, 45), 50, 255))
    for i in range(40):
        x = rr.randint(20, PW - 20); y = rr.randint(395, 470)
        f.line((x, y, x + rr.randint(-14, 14), y - rr.randint(10, 22)), fill=(140, 110, 60, 255), width=3)
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle((14, 14, PW - 14, PH - 14), 30, fill=255)
    for im in (back, front): im.putalpha(Image.composite(im.getchannel('A'), Image.new('L', im.size, 0), m))
    _static.update(back=back, front=front)
    return _static

def forest_density(cv, t, T0, T1, cx, cy, **kw):
    r = t - T0
    p, d = I.frame(CY)
    L = _layers()
    mask = Image.new('L', p.size, 0); ImageDraw.Draw(mask).rounded_rectangle((14, 14, I.PW - 14, I.PH - 14), 30, fill=255)
    sky = Image.new('RGBA', p.size, (10, 20, 55, 255)); sky.putalpha(mask)
    p.alpha_composite(sky)
    gr = I.ease(I.cl((r - 0.3) / 1.0))                                                   # forest grows in
    for key in ('back',):
        lay = L[key].copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * gr))); p.alpha_composite(lay)
    # tiger walks into bush and lies hidden
    kx = I.ease(I.cl((r - 0.6) / 1.6)); tx = int(120 + 420 * kx)
    tg = tiger2d.tiger(0.62, r * 5.0 if kx < 1 else 0.0, 1)
    p.alpha_composite(tg, (tx, 446 - tg.height))
    fr = L['front'].copy(); fr.putalpha(fr.getchannel('A').point(lambda v: int(v * gr))); p.alpha_composite(fr)
    d = ImageDraw.Draw(p)
    # drone + thermal cone, blocked at canopy
    if r > 1.4:
        dx = 300 + 200 * math.sin((r - 1.4) * 0.8) + 260 * I.ease(I.cl((r - 1.4) / 1.4)); dy = 70
        cone = Image.new('RGBA', p.size, (0, 0, 0, 0)); cd = ImageDraw.Draw(cone)
        cd.polygon([(dx - 12, dy + 18), (dx + 12, dy + 18), (dx + 110, 175), (dx - 110, 175)], fill=(255, 120, 40, 70))
        p.alpha_composite(cone)
        d.line((dx - 50, dy, dx + 50, dy), fill=(200, 210, 230, 255), width=6)
        for sx in (-50, 50): d.ellipse((dx + sx - 24, dy - 7, dx + sx + 24, dy + 1), outline=CY + (255,), width=3)
        d.rounded_rectangle((dx - 22, dy - 6, dx + 22, dy + 20), 6, fill=(40, 45, 60, 255)); d.ellipse((dx - 7, dy + 12, dx + 7, dy + 26), fill=RD + (255,))
        if r > 2.4:
            k = I.eout_back(I.cl((r - 2.4) / 0.35)); bx = dx + 10
            for j in range(3):                                                         # X marks at canopy
                x = bx - 70 + j * 70; y = 185
                d.line((x - 12 * k, y - 12 * k, x + 12 * k, y + 12 * k), fill=RD + (255,), width=7); d.line((x + 12 * k, y - 12 * k, x - 12 * k, y + 12 * k), fill=RD + (255,), width=7)
            if k > 0.1: I.ctext(d, (min(max(bx, 230), I.PW - 330), 300), 'HEAT SIGNAL BLOCKED', int(40 * k), YL)
    # labels left side
    if r > 0.9:
        k = I.eout_back(I.cl((r - 0.9) / 0.35))
        if k > 0.05: I.ctext(d, (150, 120), 'THICK CANOPY', int(30 * k), WH)
    if r > 1.8:
        k = I.eout_back(I.cl((r - 1.8) / 0.35))
        if k > 0.05: I.ctext(d, (160, 545), 'THORNY BUSH', int(32 * k), WH)
    # dart clock (top-right)
    if r > 3.4:
        k = I.eout_back(I.cl((r - 3.4) / 0.4)); ccx, ccy = I.PW - 120, 120
        rad = 70 * k
        d.ellipse((ccx - rad, ccy - rad, ccx + rad, ccy + rad), fill=(15, 20, 50, 240), outline=(70, 80, 140, 255), width=8)
        sw = I.cl((r - 3.6) / 2.5)
        d.arc((ccx - rad, ccy - rad, ccx + rad, ccy + rad), -90, -90 + 360 * (1 - sw), fill=RD + (255,), width=10)
        if k > 0.2:
            I.ctext(d, (ccx, ccy - 8), '15-20', int(40 * k), WH)
            I.ctext(d, (ccx, ccy + 32), 'MIN', int(24 * k), RD)
            I.ctext(d, (ccx, ccy + 100), 'DART TIME', int(28 * k), RD)
    I.show(cv, p, cx, cy, t, T0)

I.forest_density = forest_density
