"""Fixed first-10-seconds layout (user rule, 2026-12-21), used when there is no AI hook clip.
0-3 s two pictures (presenter in the middle), 3-6 s one big picture (presenter on the right),
6-10 s one full-screen picture (big presenter on the left, heading on the right). Pictures only."""
PHASES = ((0.0, 3.0), (3.0, 6.0), (6.0, 10.0))


def phase(t):
    return next((i for i, (a, b) in enumerate(PHASES) if a <= t < b), None)


def tiles(TM, chosen=()):
    """the 4 opening pictures: the OPENING list in the plan, else the first 4 tiles of the plan in time order"""
    out = list(dict.fromkeys(list(chosen) or [tk for i in sorted(TM) for tk in TM[i]]))
    if not out:
        raise SystemExit('opening: no pictures found; fill TM or OPENING with 4 tiles')
    return [out[i % len(out)] for i in range(4)]


def scene(n, four, t0, t1, PL, pose='present'):
    """pictures, presenter and heading position of phase n"""
    host = dict(poses=[(0, pose)], expr='happy', bottom=1040)
    a, b = PHASES[n]
    def pic(tk, cx, cy, h, style, ar, enter, zoom):
        return dict(tile=tk, t0=a, t1=b, style=style, ar=ar, cx=cx, cy=cy, h=h, zoom=zoom, enter=enter, rot=0)
    if n == 0:
        two = [pic(four[0], 348, 580, 400, 'neon', 1.6, 'pop', 'in')]
        if four[1] != four[0]:   # never the same picture twice on screen
            two.append(pic(four[1], 1585, 600, 400, 'neon_m', 1.6, 'slide_up', 'out'))
        return dict(pics=two,
                    host=dict(host, x=960, scale=0.58), head=(960, 160, 1500), lay='D1')
    if n == 1:
        return dict(pics=[pic(four[2], 680, 694, 660, 'neon', 1.7, 'pop', 'in')],
                    host=dict(host, x=1640, scale=0.6), head=(960, 160, 1500), lay='L1')
    return dict(pics=PL.pictures('F3', [four[3]], a - 0.2, b + 0.05, b - a, 0, 0, [], []),
                host=dict(host, x=300, scale=0.8), head=(1340, 300, 1000), lay='F3')
