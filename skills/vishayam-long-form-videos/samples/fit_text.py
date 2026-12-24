"""Auto-wrap/shrink text inside a box: wrap to a new line at the same size, shrink only if a word still does not fit."""
_FIT = None
def ctext(d, xy, txt, size, col=WH, anchor='mm'):
    if _FIT and anchor == 'mm':
        words = txt.split(' '); sz = size
        for _ in range(30):
            f = fnt(sz); lines = []; cur = ''
            for w in words:
                tr = (cur + ' ' + w).strip()
                if d.textlength(tr, font=f) <= _FIT or not cur: cur = tr
                else: lines.append(cur); cur = w
            lines.append(cur)
            if max(d.textlength(l, font=f) for l in lines) <= _FIT: break
            sz = int(sz * 0.93)
        lh = sz * 1.08; y0 = xy[1] - lh * (len(lines) - 1) / 2
        for i, l in enumerate(lines): d.text((xy[0], y0 + i * lh), l, font=f, fill=col + (255,), anchor='mm')
        return
    d.text(xy, txt, font=fnt(size), fill=col + (255,), anchor=anchor)


