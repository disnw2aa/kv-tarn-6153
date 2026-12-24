"""Real-land globe with pulsing pin + orbit, and flat US map with label. Needs land.json (Natural Earth lowres, list of {n: name, r: [rings of (lon,lat)]})."""
import json as _json
_LAND = None
def land():
    global _LAND
    if _LAND is None: _LAND = _json.load(open('/home/claude/sx/land.json'))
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
