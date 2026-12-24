"""Shared number formatting and text fitting for every painter (added 2026-12-20), so no painter formats its own numbers.
  inr(n)            -> '6,32,000'   Indian digit grouping
  rs_full(n)        -> '₹6,32,000'  FULL number: use in INFOGRAPHICS (panels, charts, ledgers, scoreboards)
  rs_name(n)        -> '₹6.32 lakh' / '₹1.25 crore' from 1 lakh up: use in 2D ANIMATION scenes only; below 1 lakh same as rs_full
  fit_size(s, size, maxw, fnt, lo)  largest font size <= size whose text width <= maxw
  fit_text(d, xy, s, size, maxw, fill, fnt, anchor)  draw text shrunk to fit maxw (never overflows its box)"""


def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        h, tl = s[:-3], s[-3:]; parts = []
        while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ','.join(parts + [tl])
    return ('-' if n < 0 else '') + s


def rs_full(n): return '₹' + inr(n)


def rs_name(n, exact=False):
    n = int(round(n)); a = abs(n); sg = '-' if n < 0 else ''
    if exact or a < 100000: return sg + '₹' + inr(a)
    def f(x): return ('%.2f' % x).rstrip('0').rstrip('.')
    if a >= 10000000: return sg + '₹' + f(a / 10000000.0) + ' crore'
    return sg + '₹' + f(a / 100000.0) + ' lakh'


def fit_size(s, size, maxw, fnt, lo=14):
    while size > lo and fnt(size).getlength(s) > maxw: size -= 2
    return size


def fit_text(d, xy, s, size, maxw, fill, fnt, anchor='mm', lo=14):
    d.text(xy, s, font=fnt(fit_size(s, size, maxw, fnt, lo)), fill=fill, anchor=anchor)
