"""Globe rotates to India -> slow zoom into one state -> pin A, walking tiger (or any animal) along a dashed route -> pin B.
Registered as info.tn_zoom. INFO entry example:
  15: ('tn_zoom', 'L2', dict(a=(11.41, 76.70, 'NILGIRIS'), b=(12.88, 80.08, 'VANDALUR, CHENNAI'), state='Tamil Nadu', box=(74.0, 82.4, 7.6, 14.2), walker=True))
State names come from india_states.json (old public GADM-style outlines: 'Tamil Nadu', 'Kerala', 'Karnataka', 'Andhra Pradesh', ...).
Timeline (s from scene start): globe rotate 0-2.8, India pin 3.6, zoom 4.2-7.6, state glow 7.2, pin A 7.8, walk 8.2-10.2, pin B 10.0. Needs a scene of ~11 s."""
import math, json, os
from PIL import Image, ImageDraw
import info as I
from engine import WH, YL, CY, RD, NV

_ST = None
def states():
    global _ST
    if _ST is None: _ST = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'india_states.json')))
    return _ST

NIL = (11.41, 76.70); VAN = (12.88, 80.08); STATE = 'Tamil Nadu'
BOX0 = (66.0, 99.0, 5.5, 37.5)     # all India
BOX1 = (74.0, 82.4, 7.6, 14.2)     # Tamil Nadu
SS = 2

def _centroid():
    pts = [pt for ring in states().get(STATE, []) for pt in ring]
    if not pts: return (10.3, 78.4)
    big = max(states()[STATE], key=len)
    return (sum(y for x, y in big) / len(big) - 0.6, sum(x for x, y in big) / len(big))

def _lerp(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))

def _flat(t, T0, k_zoom, alpha):
    W2, H2 = I.PW * SS, I.PH * SS
    im = Image.new('RGBA', (W2, H2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lo0, lo1, la0, la1 = _lerp(BOX0, BOX1, k_zoom)
    mx, my, mw, mh = 40 * SS, 40 * SS, W2 - 80 * SS, H2 - 80 * SS
    # keep aspect: fit box into area
    sx = mw / (lo1 - lo0); sy = mh / (la1 - la0); s = min(sx, sy)
    cxl, cyl = (lo0 + lo1) / 2, (la0 + la1) / 2
    def pr(lon, lat): return W2 / 2 + (lon - cxl) * s, H2 / 2 - (lat - cyl) * s
    # sea
    d.rounded_rectangle((16 * SS, 16 * SS, W2 - 16 * SS, H2 - 16 * SS), 30 * SS, fill=(8, 22, 70, 255))
    for c in I.land():
        if c['n'] in ('India',): continue
        for ring in c['r']:
            if not any(lo0 - 15 < x < lo1 + 15 and la0 - 15 < y < la1 + 15 for x, y in ring): continue
            d.polygon([pr(x, y) for x, y in ring], fill=(26, 44, 92, 255), outline=(60, 85, 150, 255))
    hl = I.ease(I.cl((t - T0 - 3.4) / 0.6))
    for nm, rings in states().items():
        tn = nm == STATE
        fill = tuple(int(a + (b - a) * hl) for a, b in zip((40, 140, 90), (60, 200, 120))) + (255,) if tn else (40, 120, 85, 255)
        if not tn and hl > 0: fill = tuple(int(a * (1 - 0.45 * hl)) for a in fill[:3]) + (255,)
        for ring in rings:
            d.polygon([pr(x, y) for x, y in ring], fill=fill, outline=(130, 230, 170, 255) if tn and hl > 0.5 else (90, 170, 130, 255), width=(3 * SS if tn and hl > 0.5 else 1))
    im = im.resize((I.PW, I.PH), Image.LANCZOS)
    if alpha < 1: im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    return im, pr, s

IND = (21.0, 79.0)
G_ROT, G_PIN, G_ZOOM = 2.8, 3.6, 4.4      # seconds: globe rotate end, India pin, zoom-out of globe
Z0, Z1 = 4.2, 7.6                          # flat map slow zoom India -> Tamil Nadu
HL, NP, TW0, TW1, VP = 7.2, 7.8, 8.2, 10.2, 10.0

def _globe(t, T0, grow):
    r = t - T0
    p = I.panel(); d = ImageDraw.Draw(p)
    R = int(225 * grow); gx, gy = I.PW // 2, 310
    if grow < 1.4:
        d.ellipse((gx - R - 14, gy - R - 14, gx + R + 14, gy + R + 14), outline=CY + (90,), width=10)
    d.ellipse((gx - R, gy - R, gx + R, gy + R), fill=(8, 22, 70, 255), outline=CY + (255,), width=4)
    k = I.ease(I.cl(r / G_ROT))
    lon0 = math.radians(-IND[1]) + (1 - k) * 3.4
    lat0 = math.radians(IND[0]) * 0.8 * k
    def proj(lat, lon):
        la = math.radians(lat); lo = math.radians(lon) + lon0
        x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
        return x, y * math.cos(lat0) - z * math.sin(lat0), y * math.sin(lat0) + z * math.cos(lat0)
    hl = I.cl((r - G_ROT + 0.3) / 0.5)
    for c in I.land():
        for ring in c['r']:
            pts = [proj(la, lo) for lo, la in ring]
            if all(v[2] < -0.05 for v in pts): continue
            poly = []
            for x, y, z in pts:
                if z < 0: n = math.hypot(x, y) or 1; x, y = x / n, y / n
                poly.append((gx + R * x, gy - R * y))
            ind = c['n'] == 'India'
            col = (int(40 + 30 * hl), int(140 + 70 * hl), int(90 + 40 * hl), 255) if ind else (40, 140, 90, 255)
            if len(poly) > 2: d.polygon(poly, fill=col, outline=(120, 230, 170, 255))
    if r > G_PIN - 0.2:
        x, y, z = proj(*IND); x, y = gx + R * x, gy - R * y; ph = (r - G_PIN) % 1.2
        for rr in (ph * 40, ((ph + 0.6) % 1.2) * 40): d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=RD + (int(255 * max(0, 1 - rr / 48)),), width=4)
        kk = I.eout_back(I.cl((r - G_PIN + 0.2) / 0.35))
        d.ellipse((x - 10 * kk, y - 10 * kk, x + 10 * kk, y + 10 * kk), fill=RD + (255,), outline=WH + (255,), width=3)
        if kk > 0.1 and grow < 1.3: I.ctext(d, (x + 90, y - 30), 'INDIA', int(46 * kk), YL)
    return p

def tn_zoom(cv, t, T0, T1, cx, cy, a=None, b=None, state='Tamil Nadu', box=None, walker=True, quick=False, **kw):
    """quick=True (recommended whenever the whole video is already about one named state):
    skips the globe + full-India dwell and goes almost straight to the zoomed state view -
    a short highlight flash, then push into the area, instead of a multi-second establishing shot."""
    import tiger2d
    global NIL, VAN, BOX1, STATE
    la, lb = (a[2] if a else 'NILGIRIS'), (b[2] if b else 'VANDALUR, CHENNAI')
    if a: NIL = a[:2]
    if b: VAN = b[:2]
    if box: BOX1 = box
    STATE = state
    r = t - T0
    p, d = I.frame(CY)
    mask = Image.new('L', (I.PW, I.PH), 0); ImageDraw.Draw(mask).rounded_rectangle((14, 14, I.PW - 14, I.PH - 14), 30, fill=255)
    z0, z1 = (0.15, 1.4) if quick else (Z0, Z1)
    kfloor = 0.65 if quick else 0.0   # quick: starts the lerp already 65% of the way from full-India to the state box,
    a = I.cl((r - z0) / 0.6)          # so there is no lingering full-country establishing shot to sit through
    if not quick and a < 1:
        grow = 1 + 2.2 * I.ease(I.cl((r - G_ZOOM + 0.6) / 1.4)) ** 2
        g = _globe(t, T0, grow)
        g.putalpha(Image.composite(g.getchannel('A'), Image.new('L', g.size, 0), mask).point(lambda v: int(v * (1 - a))))
        p.alpha_composite(g)
    pr = None
    if a > 0:
        kz = kfloor + (1 - kfloor) * I.ease(I.cl((r - z0) / (z1 - z0)))
        hl_time = 0.3 if quick else HL   # quick: highlight colour kicks in right away, not after a 7s+ wait
        mp, pr, s = _flat(t, T0 + (hl_time - 3.4), kz, 1.0)
        mp.putalpha(Image.composite(mp.getchannel('A'), Image.new('L', mp.size, 0), mask).point(lambda v: int(v * a)))
        p.alpha_composite(mp)
    d = ImageDraw.Draw(p)
    # quick mode: pull the label/pin/walk beats in much earlier too, so the whole scene plays
    # faster to match the faster zoom, instead of sitting on the zoomed-in state doing nothing
    hl_e, np_e, tw0_e, tw1_e, vp_e = (hl_time + 0.2, 1.1, 1.5, 3.2, 3.0) if quick else (HL + 0.2, NP, TW0, TW1, VP)
    if pr:
        def P(ll): x, y = pr(ll[1], ll[0]); return x / SS, y / SS
        if r > hl_e:
            k = I.eout_back(I.cl((r - hl_e) / 0.4))
            if k > 0.03: I.ctext(d, P(_centroid()), STATE.upper(), int(46 * k), WH)
        if r > np_e:
            x, y = P(NIL); k = I.eout_back(I.cl((r - np_e) / 0.35))
            d.ellipse((x - 11 * k, y - 11 * k, x + 11 * k, y + 11 * k), fill=YL + (255,), outline=WH + (255,), width=3)
            if k > 0.1: I.ctext(d, (x - 70, y - 30), la, int(38 * k), YL)
        if r > tw0_e:
            x0, y0 = P(NIL); x1, y1 = P(VAN); kk = I.cl((r - tw0_e) / (tw1_e - tw0_e)); kk = kk * kk * (3 - 2 * kk)
            mxp, myp = (x0 + x1) / 2 - 20, min(y0, y1) - 120
            def B(u): return ((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mxp + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * myp + u * u * y1)
            prev = None
            for i in range(61):
                u = i / 60
                if u > kk: break
                q = B(u)
                if prev and i % 2 == 0: d.line((prev, q), fill=YL + (255,), width=6)
                prev = q
            if r > vp_e:
                x, y = P(VAN); ph = (r - vp_e) % 1.2
                for rr in (ph * 40, ((ph + 0.6) % 1.2) * 40): d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=RD + (int(255 * max(0, 1 - rr / 48)),), width=4)
                d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=RD + (255,), outline=WH + (255,), width=3)
                k = I.eout_back(I.cl((r - vp_e - 0.1) / 0.35))
                if k > 0.03:
                    lab = lb; sz = int(36 * k); tw = I.fnt(sz).getlength(lab)
                    I.ctext(d, (min(x - 20 + tw / 2, I.PW - 30 - tw / 2), y + 48), lab, sz, RD)
            # walking tiger rides the route head
            hx, hy = B(kk); hx2, _ = B(min(1, kk + 0.02))
            if not walker: tg = None
            else: tg = tiger2d.tiger(0.6, r * 5.5 if kk < 1 else 0.0, 1 if hx2 >= hx else -1)
            if tg is not None: p.alpha_composite(tg, (int(hx - tg.width / 2), int(hy - tg.height + 6)))
    p.alpha_composite(Image.new('RGBA', p.size, (0, 0, 0, 0)))
    I.show(cv, p, cx, cy, t, T0)

I.tn_zoom = tn_zoom
