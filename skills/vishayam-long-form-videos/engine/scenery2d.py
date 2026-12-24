"""Illustrated 2D scenery (sky, sun, hazy hills, shaded trees, bushes, grass, rays) + nicer 2D tiger.
Used by forest2d / anim2d. layers(mood) -> dict(back=RGBA, front=RGBA) cached per mood. tiger(s, ph, face) -> RGBA."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np

PW, PH = 1100, 620
MOODS = {
    'dawn': dict(sky=((255, 196, 140), (120, 150, 200)), sun=(255, 220, 160), hill=((150, 120, 140), (95, 95, 120)), leaf=((34, 92, 52), (70, 140, 70), (150, 200, 110)), soil=(62, 44, 28)),
    'day': dict(sky=((150, 205, 255), (230, 240, 255)), sun=(255, 250, 220), hill=((120, 170, 150), (80, 130, 110)), leaf=((28, 90, 44), (60, 150, 64), (150, 215, 110)), soil=(80, 58, 36)),
    'night': dict(sky=((14, 22, 52), (40, 60, 110)), sun=(220, 230, 255), hill=((35, 50, 80), (25, 36, 60)), leaf=((14, 44, 40), (26, 74, 62), (70, 130, 120)), soil=(28, 24, 22)),
    'fog': dict(sky=((215, 215, 210), (240, 238, 232)), sun=(255, 245, 225), hill=((185, 190, 185), (165, 172, 168)), leaf=((50, 90, 60), (80, 125, 85), (150, 185, 150)), soil=(90, 80, 66)),
}
_C = {}
SS = 2

def _grad(w, h, c0, c1):
    t = np.linspace(0, 1, h)[:, None, None]; a = np.array(c0, np.float32) * (1 - t) + np.array(c1, np.float32) * t
    return Image.fromarray(np.repeat(a, w, 1).astype(np.uint8)).convert('RGBA')

def _blob(d, cx, cy, r, cols, rr):
    dark, mid, hi = cols
    for k in range(7):
        a = rr.random() * 6.28; q = r * (0.45 + rr.random() * 0.55); x = cx + math.cos(a) * r * 0.55; y = cy + math.sin(a) * r * 0.35
        d.ellipse((x - q, y - q * 0.85, x + q, y + q * 0.85), fill=dark)
    for k in range(6):
        a = rr.random() * 6.28; q = r * (0.35 + rr.random() * 0.4); x = cx + math.cos(a) * r * 0.45 - r * 0.1; y = cy + math.sin(a) * r * 0.3 - r * 0.15
        d.ellipse((x - q, y - q * 0.85, x + q, y + q * 0.85), fill=mid)
    for k in range(4):
        q = r * (0.15 + rr.random() * 0.2); x = cx - r * 0.35 + rr.random() * r * 0.5; y = cy - r * 0.45 + rr.random() * r * 0.3
        d.ellipse((x - q, y - q * 0.8, x + q, y + q * 0.8), fill=hi)

def layers(mood='dawn'):
    if mood in _C: return _C[mood]
    M = MOODS[mood]; rr = random.Random(9); W, H = PW * SS, PH * SS
    back = _grad(W, H, *M['sky'])
    d = ImageDraw.Draw(back)
    # sun / moon glow
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); sx, sy = int(W * 0.72), int(H * 0.22)
    gd.ellipse((sx - 260, sy - 260, sx + 260, sy + 260), fill=M['sun'] + (110,)); g = g.filter(ImageFilter.GaussianBlur(90)); back.alpha_composite(g)
    d.ellipse((sx - 46, sy - 46, sx + 46, sy + 46), fill=M['sun'] + (255,))
    # hills
    for li, col in enumerate(M['hill']):
        pts = [(0, H)]; base = H * (0.52 + 0.08 * li)
        for x in range(0, W + 40, 40): pts.append((x, base - 90 * math.sin(x / (230 + li * 90) + li * 2) - 40 * math.sin(x / 97 + li)))
        pts.append((W, H)); d.polygon(pts, fill=col + (255,))
    # back trees (trunks + soft canopies)
    tr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tr)
    dk, md, hi = [c + (255,) for c in M['leaf']]
    dk2 = tuple(int(v * 0.75) for v in M['leaf'][0]) + (255,)
    for i in range(18):
        x = 30 + i * 125 + rr.randint(-30, 30); top = int(H * (0.22 + rr.random() * 0.12))
        td.rectangle((x - 9, top + 60, x + 9, int(H * 0.78)), fill=(52, 36, 26, 255))
        _blob(td, x, top + 40, 110 + rr.random() * 50, (dk2, dk, md), rr)
    back.alpha_composite(tr.filter(ImageFilter.GaussianBlur(1.5)))
    # soil
    d = ImageDraw.Draw(back); d.rectangle((0, int(H * 0.76), W, H), fill=M['soil'] + (255,))
    for i in range(400):
        x = rr.randint(0, W); y = rr.randint(int(H * 0.77), H); d.ellipse((x - 3, y - 2, x + 3, y + 2), fill=tuple(min(255, v + 18) for v in M['soil']) + (255,))
    # front layer: canopy band at top + bush band
    fr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fr)
    for i in range(26): _blob(fd, -40 + i * 95 + rr.randint(-20, 20), int(H * 0.30) + rr.randint(-30, 20), 120 + rr.random() * 40, (dk, md, hi), rr)
    for i in range(30): _blob(fd, -20 + i * 80 + rr.randint(-10, 10), int(H * 0.73) + rr.randint(-15, 15), 85 + rr.random() * 35, (dk, md, hi), rr)
    for i in range(900):  # grass blades
        x = rr.randint(0, W); y = int(H * 0.80) + rr.randint(-20, 30); h = rr.randint(18, 46); c = [dk, md, hi][rr.randint(0, 2)]
        fd.polygon([(x - 3, y), (x + 3, y), (x + rr.randint(-14, 14), y - h)], fill=c)
    # rays
    if mood in ('dawn', 'day'):
        ray = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ray)
        for k in range(5): x = sx - 500 + k * 230; rd.polygon([(x, 0), (x + 90, 0), (x - 260, H), (x - 420, H)], fill=(255, 240, 200, 26))
        fr.alpha_composite(ray.filter(ImageFilter.GaussianBlur(20)))
    back = back.resize((PW, PH), Image.LANCZOS); fr = fr.resize((PW, PH), Image.LANCZOS)
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle((14, 14, PW - 14, PH - 14), 30, fill=255)
    for im in (back, fr): im.putalpha(ImageChops.multiply(im.getchannel('A'), m))
    _C[mood] = dict(back=back, front=fr)
    return _C[mood]

# ---------------------------------------------------------------- tiger (side view, walk cycle), drawn at 3x and downscaled
OR = (232, 128, 34, 255); OR2 = (205, 104, 22, 255); CR = (250, 238, 220, 255); BK = (28, 16, 10, 255)
_TC = {}
def tiger(s=1.0, ph=0.0, face=1):
    key = (round(s, 2), round(ph % 6.283, 1), face)
    if key in _TC: return _TC[key]
    k = 3 * s; W, H = int(300 * k), int(170 * k)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda x, y: (x * k, y * k)
    bob = 2.5 * math.sin(ph * 2)
    # far legs (darker)
    def leg(x, ph_off, col, front):
        a = 0.45 * math.sin(ph + ph_off); kn = max(0, math.sin(ph + ph_off + 1.2)) * 0.5 * (1 if front else -1)
        x1, y1 = x + 34 * math.sin(a), 112 + bob + 34 * math.cos(a); x2, y2 = x1 + 26 * math.sin(a - kn), y1 + 26 * math.cos(a - kn)
        d.line((P(x, 92 + bob), P(x1, y1)), fill=col, width=int(19 * k)); d.line((P(x1, y1), P(x2, y2)), fill=col, width=int(14 * k))
        d.ellipse((*P(x2 - 12, y2 - 6), *P(x2 + 14, y2 + 8)), fill=CR)
    leg(85, math.pi, OR2, False); leg(205, 0, OR2, True)
    # tail
    pts = [P(52 - 46 * math.sin(i / 14 * 2.0) - i * 1.5, 74 + bob - 30 * math.sin(i / 14 * 1.6) + 6 * math.sin(ph * 2 + i / 3)) for i in range(15)]
    d.line(pts, fill=OR, width=int(10 * k), joint='curve')
    for j in (4, 8, 12): q = pts[j]; d.ellipse((q[0] - 5 * k, q[1] - 5 * k, q[0] + 5 * k, q[1] + 5 * k), fill=BK)
    d.ellipse((pts[-1][0] - 7 * k, pts[-1][1] - 7 * k, pts[-1][0] + 7 * k, pts[-1][1] + 7 * k), fill=BK)
    # body (smooth polygon)
    body = [(52, 70), (80, 52), (130, 48), (185, 50), (225, 58), (240, 80), (232, 104), (200, 114), (150, 116), (100, 114), (64, 106), (50, 88)]
    d.polygon([P(x, y + bob) for x, y in body], fill=OR)
    d.polygon([P(x, y + bob) for x, y in [(90, 108), (150, 112), (205, 108), (200, 116), (150, 118), (95, 116)]], fill=CR)
    for sx in range(70, 232, 17):  # curved stripes
        top = 50 + 3 * math.sin(sx); d.polygon([P(sx, top + bob), P(sx + 7, top + bob), P(sx + 2, top + 30 + bob), P(sx + 9, top + 46 + bob), P(sx + 3, top + 48 + bob), P(sx - 4, top + 28 + bob)], fill=BK)
    leg(100, 0, OR, False); leg(218, math.pi, OR, True)
    # head
    hx, hy = 248, 52 + bob
    d.ellipse((*P(hx - 30, hy - 26), *P(hx + 34, hy + 34)), fill=OR)
    d.polygon([P(hx - 30, hy + 10), P(hx - 40, hy + 34), P(hx - 10, hy + 30)], fill=CR)          # ruff
    for ex in (-16, 6):
        d.ellipse((*P(hx + ex - 10, hy - 36), *P(hx + ex + 10, hy - 14)), fill=OR); d.ellipse((*P(hx + ex - 5, hy - 30), *P(hx + ex + 5, hy - 20)), fill=CR)
    d.ellipse((*P(hx + 10, hy + 8), *P(hx + 48, hy + 36)), fill=CR)                               # muzzle
    d.ellipse((*P(hx + 40, hy + 12), *P(hx + 50, hy + 22)), fill=(60, 30, 26, 255))              # nose
    d.ellipse((*P(hx + 12, hy - 6), *P(hx + 24, hy + 4)), fill=(255, 210, 70, 255)); d.ellipse((*P(hx + 17, hy - 4), *P(hx + 21, hy + 2)), fill=BK)
    for j in range(3): d.line((P(hx - 22 + j * 9, hy - 22), P(hx - 16 + j * 9, hy - 8)), fill=BK, width=int(3.5 * k))
    for j in range(2): d.line((P(hx - 24, hy + 4 + j * 9), P(hx - 6, hy + 8 + j * 9)), fill=BK, width=int(3 * k))
    im = im.resize((W // 3, H // 3), Image.LANCZOS)
    if face < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if len(_TC) > 400: _TC.clear()
    _TC[key] = im
    return im
