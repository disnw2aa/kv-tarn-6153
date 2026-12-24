"""Simple cartoon tiger (side view, walk cycle) drawn with PIL. tiger(scale, phase, facing) -> RGBA image."""
import math
from PIL import Image, ImageDraw

OR = (245, 140, 30, 255); DK = (40, 20, 10, 255); WHT = (255, 245, 230, 255)

def tiger(s=1.0, ph=0.0, face=1, ss=3):
    import scenery2d
    return scenery2d.tiger(s * 0.9, ph, face)

def tiger_old(s=1.0, ph=0.0, face=1, ss=3):
    W, H = int(260 * s * ss), int(170 * s * ss)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = s * ss
    def P(x, y): return (x * k, y * k)
    def E(x0, y0, x1, y1, **kw): d.ellipse((*P(x0, y0), *P(x1, y1)), **kw)
    bob = 3 * math.sin(ph * 2)
    # tail
    pts = [P(40 - 30 * math.cos(i / 10 * 2.2), 70 + bob - 40 * math.sin(i / 10 * 2.2) + 8 * math.sin(ph * 2 + i / 3)) for i in range(11)]
    d.line(pts, fill=OR, width=int(11 * k), joint='curve'); d.ellipse((pts[-1][0] - 7 * k, pts[-1][1] - 7 * k, pts[-1][0] + 7 * k, pts[-1][1] + 7 * k), fill=DK)
    # legs (walk)
    for i, (lx, off) in enumerate(((70, 0), (90, math.pi), (165, math.pi), (185, 0))):
        a = 0.45 * math.sin(ph * 2 + off)
        x1 = lx + 38 * math.sin(a); y1 = 150
        d.line((P(lx, 100 + bob), P(x1, y1)), fill=OR if i % 2 == 0 else (215, 115, 20, 255), width=int(20 * k))
        E(x1 - 13, y1 - 6, x1 + 13, y1 + 8, fill=WHT)
    # body
    E(45, 55 + bob, 210, 120 + bob, fill=OR)
    E(95, 104 + bob, 180, 121 + bob, fill=WHT)
    for sx in range(70, 200, 22):
        d.line((P(sx, 58 + bob), P(sx + 8, 80 + bob), P(sx + 2, 96 + bob)), fill=DK, width=int(6 * k), joint='curve')
    # head
    hx, hy = 212, 52 + bob
    E(hx - 12, hy - 8, hx + 6, hy + 10, fill=OR); E(hx + 8, hy - 8, hx + 26, hy + 10, fill=OR)       # ears
    E(hx - 22, hy - 2, hx + 40, hy + 58, fill=OR)
    E(hx + 14, hy + 26, hx + 48, hy + 52, fill=WHT)                                                  # muzzle
    E(hx + 36, hy + 28, hx + 46, hy + 36, fill=DK)                                                   # nose
    E(hx + 12, hy + 14, hx + 22, hy + 24, fill=DK); E(hx + 14, hy + 15, hx + 18, hy + 19, fill=(255, 220, 80, 255))
    for j in range(3): d.line((P(hx - 18 + j * 9, hy + 4), P(hx - 12 + j * 9, hy + 16)), fill=DK, width=int(4 * k))
    im = im.resize((W // ss, H // ss), Image.LANCZOS)
    if face < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im
