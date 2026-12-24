"""Widgets built for the theatre / popcorn video (registered into info.WIDGETS)."""
import math
from info import ctext, cl, ease, eout_back, WIDGETS, _mk
from engine import WH, YL, CY, RD, MG, GR, NV

def w_split3(t, T0, d, p):
    r = t - T0; cx, cy = 145, 70
    d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=YL + (255,), outline=WH + (255,), width=4); ctext(d, (cx, cy + 2), '\u20b9', 40, NV)
    for i, (dx, col) in enumerate(((-90, RD), (0, MG), (90, GR))):
        k = ease(cl((r - 0.8 - i * 0.25) / 0.6)); ex, ey = cx + dx * k, cy + 40 + 110 * k
        d.line((cx, cy + 32, ex, ey), fill=col + (255,), width=8)
        if k > 0.6: d.ellipse((ex - 18, ey - 18, ex + 18, ey + 18), fill=col + (255,))
    ctext(d, (145, 290), 'WHO GETS IT?', 34, WH)

def w_crowd(t, T0, d, p):
    r = t - T0
    for i in range(15):
        k = eout_back(cl((r - 0.7 - i * 0.07) / 0.3))
        if k < 0.05: continue
        x = 50 + (i % 5) * 48; y = 70 + (i // 5) * 62; s = k
        d.ellipse((x - 12 * s, y - 26 * s, x + 12 * s, y - 2 * s), fill=GR + (255,)); d.rounded_rectangle((x - 16 * s, y, x + 16 * s, y + 30 * s), 10, fill=GR + (255,))
    ctext(d, (145, 290), 'HOUSEFULL', 42, YL)

def w_seats(t, T0, d, p):
    r = ease(cl((t - T0 - 0.7) / 1.8))
    for i in range(15):
        x = 50 + (i % 5) * 48; y = 70 + (i // 5) * 62
        gone = i % 5 != 2 and r > (i % 7) / 7 * 0.9 + 0.05
        col = (80, 86, 120) if gone else GR
        d.ellipse((x - 12, y - 26, x + 12, y - 2), fill=col + (255,)); d.rounded_rectangle((x - 16, y, x + 16, y + 30), 10, fill=col + (255,))
    ctext(d, (145, 290), 'EMPTY SEATS', 38, RD)


import info as I
from info import frame, show
def pricetags(cv, t, T0, T1, cx, cy, tags=(), title='', end='ANY PRICE THEY WANT', **kw):
    from engine import WH, YL, CY, RD, MG, GR, NV
    p, d = frame(CY); r = t - T0
    ctext(d, (I.PW // 2, 70), title, 56, YL)
    n = max(1, len(tags)); slot = (I.PW - 120) / n; bw = int(min(400, slot - 30)); bh = int(bw * 0.55)
    for i, (txt, at, col) in enumerate(tags):
        k = eout_back(cl((r - at) / 0.45))
        if k < 0.03: continue
        x = 60 + slot * (i + 0.5); y = 330; w_, h_ = int(bw * k), int(bh * k)
        d.rounded_rectangle((x - w_ // 2, y - h_ // 2, x + w_ // 2, y + h_ // 2), 36, fill=(24, 30, 76, 255), outline=col + (255,), width=8)
        ctext(d, (x, y), txt, int(bw * 0.3 * k) + 1, col)
    if end and r > max(a[1] for a in tags) + 0.8:
        k = eout_back(cl((r - max(a[1] for a in tags) - 0.8) / 0.4)); ctext(d, (I.PW // 2, 540), end, int(52 * k) + 1, WH)
    show(cv, p, cx, cy, t, T0)
I.pricetags = pricetags

WIDGETS.update({'split3': (w_split3, CY), 'crowd': (w_crowd, GR), 'seats': (w_seats, RD),
                'left161': (_mk('\u20b9161', 'LEFT AFTER GST', GR), GR)})
