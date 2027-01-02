import sys, os
import math, random, json
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import engine as E
import info as I
import tnmap, forest2d, anim2d   # painters: info.tn_zoom, info.forest_density, info.clip3d (plays rendered 2D clip frames), charts
from engine import *   # noqa
import placement as PL
import opening as OP
import hosttime as HT
import designs as DS
# Picture placement chosen by the user in the first message: 'old' (L1/L2/L3 as before) or 'new' (full-bleed, behind-presenter and
# two-pictures-at-once layouts with a built-in variety scheduler, see placement.py). Set by the environment variable PLACEMENT.
PLACEMENT = os.environ.get('PLACEMENT', 'old')
CINE = os.environ.get('OPENING_STYLE', 'old') == 'new'   # new opening: tools/cine.py made the first minute, this plan starts after it
HOOK_CLIP = CINE or os.environ.get('HOOK_CLIP', '0') == '1'   # an AI hook clip is used for the opening (so the first 10 s need not be duo pictures)

D = json.load(open('/home/claude/sx/lines.json'))
PART_CARDS = os.environ.get('PART_CARDS', '0') == '1'   # old 'PART n' title cards; off (user rule 2026-12-23), a CH line is a normal scene
LN = D['lines']; CH = [14]; TOT = D['T']

# ---------------------------------------------------------------- headings: (main, sub, mood)
HD = {
0: ('FELL INTO THE SEA', 'CRORES WASTED', 'g'), 1: ('REUSE IT', 'LAND IT. LAUNCH AGAIN', 'h'), 2: ('3 FAILED LAUNCHES', '2008: SHUT DOWN?', 'g'),
3: ('SPACEX + ELON MUSK', 'THE COMEBACK STORY', 's'), 4: ('REAL BONUS LESSON', 'WAITING AT THE END', 'h'), 5: ('WELCOME!', 'NEW HERE?', 'h'),
6: ('CARGO TO THE ISS', 'ASTRONAUTS TOO', 'n'), 7: ('NOT ONE DAY', 'FAILURES + GRIT', 'g'), 8: ('3 BIG THINGS', 'TODAY', 'c'),
9: ('2002 TO 2008', 'FALCON 1 FIRST WIN', 'n'), 10: ('REUSABILITY', 'LAND IT. USE AGAIN', 'q'), 11: ('NASA TO STARSHIP', 'HOW IT GREW', 'h'),
12: ('BREAK THE BARRIER', 'THINK BIG', 's'), 13: ('BUT FIRST...', '2002 BEGINS', 'n'), 15: ('MARCH 14, 2002', 'EL SEGUNDO, CALIFORNIA', 'n'),
16: ('COST WAS HUGE', 'THE GOAL: REDUCE IT', 'g'), 17: ('SMALL + USEFUL', 'FALCON 1', 'h'), 18: ('$90-100 MILLION', 'FIRST 3 LAUNCHES FAILED', 's'),
19: ('2008 CRISIS', 'LAST $30 MILLION', 'g'),
}
HD[14] = ('2002', 'THE START', 'n')
PT = {14: '2002 start and Falcon 1'}   # CH = lines where the topic changes, PT = their YouTube chapter titles (never drawn on screen)
INFO = {8: ('clip3d', 'L1', dict(name='k2_three_doors')),               # k2_ = a 2D scene, obj_ = an infographic design (tools/infographic.py), wb_ = a board, map_ = a map
        9: ('clip3d', 'L2', dict(name='obj_falcon_road')),               # type road
        10: ('clip3d', 'L1', dict(name='k2_rocket_lands')),
        11: ('clip3d', 'L2', dict(name='obj_starship_towers')),          # type towers
        6: ('globe_land', 'L2', dict(pin=(28.5, -80.6), orbit=True, tags=(('CARGO', YL), ('ASTRONAUTS', CY)), label='SPACE STATION RUNS')),
        15: ('usmap', 'L1', dict()),
        18: ('clip3d', 'L1', dict(name='obj_launch_cost'))}              # type vault
CAM = {0: dict(shake=20), 2: dict(shake=14), 3: dict(push=0.05), 7: dict(push=0.05), 12: dict(push=0.05), 14: dict(punch=0.16, shake=14), 17: dict(push=0.04), 19: dict(push=0.05)}
# MUSIC: {line_index: (mood, level)} - a quiet ambient bed under JUST that line's scene (synthesized, royalty-free,
# never the whole video). mood in sfx.MOODS ('tension','uplift','curious','warm'); level ~0.08-0.14 (fraction of voice
# loudness). Use only on a handful of lines that need it (a twist, the hook, the payoff) - most lines get none.
MUSIC = {}   # keep empty: background music is now added by tools/music.py after sfx.py
OPENING = []   # 4 tile ids for the first 10 s (hook pictures first); empty = first 4 tiles of TM
WID = {2: 'failx', 4: 'bonus', 16: 'costdown', 19: 'stat30'}
PARTNER = {2: 'b03', 19: 'b02'}
ROUND = set()   # normal pictures whose main subject sits near the centre, checked by eye, e.g. {'a07'}. Only these may appear in a round frame, see round_ok()
CALL = {}
OUTFIT = {}   # M3's clothes, {first line of a scene: 'navy'|'check'|'teal'|'black'|'olive'}, worn until the next entry; empty, or only an entry for line 0 = the engine changes them at topic changes (CH) and shares his time evenly
CINE_SC = {}   # cinematic scenes after the opening, {first line: ('cine_wave', last line)}: clips made by tools/cine.py frames, full screen, no presenter and no heading (references/CINEMATIC_SCENES.md)
HOST_ON, HOST_OFF = set(), set()   # HOSTTIME=new: first lines of scenes where the presenter must stay / must go (the rest is chosen by hosttime.py)
SRC = {}   # small source text on a scene, only where the voice names the source: {first line of the scene: 'EB RATE CARD'}
TM = {0: ['a01', 'a02'], 1: ['a03'], 2: ['a04'], 3: ['a07'], 4: ['a10'], 7: ['a06'], 12: ['b04'], 16: ['b05'], 17: ['a09'], 19: ['b01']}
SETS = [['a'], ['b']]   # theme 0..8
POSE = {'n': ['explain', 'present', 'point'], 'q': ['think', 'idea'], 's': ['idea', 'point', 'explain'], 'h': ['thumbs', 'explain', 'present'],
        'g': ['arms', 'point', 'present'], 'c': ['count', 'explain'], 'p': ['phone', 'explain']}
EXPR = {'n': 'happy', 'q': 'happy', 's': 'surprised', 'h': 'happy', 'g': 'happy', 'c': 'happy', 'p': 'happy'}
MAINC = [WH, YL, CY, MG]
SHP = [('neon', 1.7), ('card', 1.6), ('tv', 1.6), ('neon_m', 1.7), ('film', 1.6), ('panel', 1.6), ('polaroid', 1.3)]
ENT = ['pop', 'drop', 'flip', 'tape_slap', 'spin_pop', 'iris', 'slide_up', 'slide_down']
MSTYLE = ['pop', 'slam', 'wipe', 'letters', 'slide_up', 'pop', 'slam']
TRANSK = ['push_l', 'wipe', 'fade', 'glitch', 'zoom', 'push_u', 'wipe_d', 'fade', 'flash']

# ---------------------------------------------------------------- themes
def theme_of(i):
    th = 0
    for k, c in enumerate(CH):
        if i >= c: th = k + 1
    return th
TH_T0 = [0.0] + [LN[c]['t0'] for c in CH]
TH_T1 = TH_T0[1:] + [TOT]

_tint = {}
def tint(th):
    if th in _tint: return _tint[th]
    ys = np.linspace(0, 1, H)[:, None, None]; xs = np.linspace(0, 1, W)[None, :, None]
    a = np.zeros((H, W, 4), np.float32)
    def grad(c0, c1, al, vertical=True):
        k = ys if vertical else xs
        c0 = np.array(c0, np.float32); c1 = np.array(c1, np.float32)
        a[..., :3] = c0 * (1 - k) + c1 * k + 0 * xs + 0 * ys; a[..., 3] = al
    if th == 0: grad((120, 10, 60), (255, 30, 90), 70)
    elif th == 1: grad((20, 180, 80), (220, 30, 40), 80)
    elif th == 2: grad((255, 190, 20), (200, 20, 160), 75)
    elif th == 3:
        grad((0, 190, 255), (255, 150, 10), 75, False)
    elif th == 4: grad((255, 120, 20), (120, 30, 20), 80)
    elif th == 5: grad((10, 60, 200), (0, 20, 90), 95)
    elif th == 6: grad((255, 130, 40), (0, 190, 255), 85)
    elif th == 7: grad((0, 70, 60), (10, 20, 70), 90)
    else: grad((70, 20, 140), (20, 8, 70), 100)
    im = Image.fromarray(a.astype(np.uint8), 'RGBA')
    _tint[th] = im
    return im

_bok = {}
def bokeh():
    if 'b' not in _bok:
        o = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((50, 50, 250, 250), fill=(255, 190, 80, 120))
        _bok['b'] = o.filter(ImageFilter.GaussianBlur(16))
        o = Image.new('RGBA', (1200, 1200), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((200, 200, 1000, 1000), fill=(255, 170, 40, 170))
        _bok['s'] = o.filter(ImageFilter.GaussianBlur(150))
    return _bok

_ibg = {}
def img_bg(tk):
    if tk not in _ibg:
        im = tile(tk).convert('RGB'); iw, ih = im.size
        s = 2200 / iw; im = im.resize((2200, int(ih * s)), Image.BILINEAR)
        top = max(0, int(im.height * 0.25)); im = im.crop((0, top, 2200, min(im.height, top + 1250)))
        if im.height < 1250: im = im.resize((2200, 1250))
        im = im.filter(ImageFilter.GaussianBlur(9))
        arr = (np.asarray(im).astype(np.float32) * 0.34 + np.array([4, 5, 12], np.float32) * 0.66).astype(np.uint8)
        _ibg[tk] = Image.fromarray(arr).convert('RGBA')
        if len(_ibg) > 12: _ibg.pop(next(iter(_ibg)))
    return _ibg[tk]


ACC = {'n': (0, 150, 255), 'q': (150, 90, 255), 's': (255, 170, 40), 'h': (40, 210, 140), 'g': (255, 80, 90), 'c': (0, 200, 200), 'p': (255, 60, 170)}
PACC = [(255, 60, 120), (60, 220, 120), (255, 190, 30), (0, 170, 255), (255, 140, 40), (60, 120, 255), (255, 150, 60), (0, 220, 170), (150, 90, 255)]
_gl = {}
def glow(col):
    if col not in _gl:
        o = Image.new('RGBA', (900, 900), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((150, 150, 750, 750), fill=col + (120,))
        _gl[col] = o.filter(ImageFilter.GaussianBlur(130))
    return _gl[col]
_base = {}
def black_base():
    if 'b' not in _base:
        ys = np.linspace(0, 1, H)[:, None, None]; xs = np.linspace(0, 1, W)[None, :, None]
        a = np.zeros((H, W, 3), np.float32)
        a[..., 0] = 26 - 14 * ys[..., 0] + 0 * xs[..., 0]; a[..., 1] = 28 - 15 * ys[..., 0] + 0 * xs[..., 0]; a[..., 2] = 46 - 24 * ys[..., 0] + 0 * xs[..., 0]
        _base['b'] = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
        v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse((-250, -200, W + 250, H + 200), fill=255)
        v = v.filter(ImageFilter.GaussianBlur(170)); blk = Image.new('RGBA', (W, H), (0, 0, 0, 255)); blk.putalpha(ImageChops.invert(v).point(lambda q: int(q * 0.45)))
        _base['v'] = blk
    return _base['b']

def draw_bg3(t, th, sc):
    cv = black_base().copy()
    col = PACC[th] if sc.get('lay') == 'card' else ACC.get(sc.get('mood', 'n'), ACC['n'])
    gx = {'L1': 1470, 'L2': 450, 'L3': 960, 'L4': 1480, 'L5': 440, 'F2': 1480, 'F3': 440, 'D1': 1470, 'D2': 450, 'R1': 1470, 'R2': 450, 'N1': 960, 'T1': 1470, 'T2': 450}.get(sc.get('lay'), 960)
    r = (t - sc['t0']) / max(1, sc['t1'] - sc['t0'])
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    place(ov, glow(col), gx + 90 * math.sin(t * 0.45), 620 + 50 * math.cos(t * 0.55), scale=2.0, alpha=1.0)
    place(ov, glow(PACC[th]), 960 + 620 * math.sin(t * 0.21 + th), 220 + 60 * math.cos(t * 0.33), scale=1.5, alpha=0.75)
    place(ov, glow(col), 300 + 200 * math.cos(t * 0.27), 900 + 40 * math.sin(t * 0.4), scale=1.1, alpha=0.45)
    rr = random.Random(sc['n'] * 7 + 3)
    d0 = ImageDraw.Draw(ov)
    for i in range(18):
        px = (rr.random() * W + 14 * t * (0.4 + rr.random())) % W; py = (rr.random() * H - 22 * t * (0.4 + rr.random())) % H
        rad = 2 + 3 * rr.random(); d0.ellipse((px - rad, py - rad, px + rad, py + rad), fill=col + (int(60 + 50 * math.sin(t + i)),))
    d = ImageDraw.Draw(ov)
    d.line((140, 1000, W - 140, 1000), fill=col + (60,), width=2)
    d.rectangle((140, 998, 140 + int((W - 280) * min(1, max(0, (t - TH_T0[th]) / (TH_T1[th] - TH_T0[th])))), 1002), fill=col + (170,))
    cv.alpha_composite(ov); cv.alpha_composite(_base['v'])
    return cv

def draw_bg2(t, th, sc=None):
    if sc is not None and not sc.get('bgtile'): return draw_bg3(t, th, sc)
    if sc is not None and sc.get('bgtile'):
        b = img_bg(sc['bgtile']); r = min(1, max(0, (t - sc['t0']) / max(1, sc['t1'] - sc['t0'])))
        z = 1.0 + 0.08 * r
        cw, ch = int(1920 / z * 1.14 / 1.14 * 1.0), int(1080 / z)
        ox = int((b.width - cw) * (0.2 + 0.6 * r)); oy = int((b.height - ch) / 2)
        cv = b.crop((ox, oy, ox + cw, oy + ch)).resize((W, H), Image.BILINEAR)
        cv.alpha_composite(tint(th).point(lambda v: v) if False else Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 0)), tint(th), 0.5))
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        rr = random.Random(sc['n'])
        for i in range(22):
            px = (rr.random() * W + t * 14) % W; py = (rr.random() * H - t * 20) % H
            d.ellipse((px - 3, py - 3, px + 3, py + 3), fill=(255, 255, 255, 110))
        cv.alpha_composite(ov)
        return cv
    cv = draw_bg(t)
    cv.alpha_composite(tint(th))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    pr = min(1, max(0, (t - TH_T0[th]) / (TH_T1[th] - TH_T0[th])))
    rnd = random.Random(th * 31 + 5)
    if th == 0:
        for i in range(30):
            px = rnd.random() * W; py = (rnd.random() * H - t * (30 + 40 * rnd.random())) % H; r = 3 + 4 * rnd.random()
            d.ellipse((px - r, py - r, px + r, py + r), fill=(255, 90, 120, 150))
    elif th == 1:
        lit = max(1, int(round(10 - 9 * pr)))
        col = (int(60 + 195 * (1 - lit / 10)), int(255 * (lit / 10) + 40), 60, 230)
        for i in range(10):
            x = 560 + i * 82
            d.rounded_rectangle((x, 1030, x + 70, 1062), 8, fill=col if i < lit else (255, 255, 255, 40), outline=(255, 255, 255, 140), width=2)
        d.rounded_rectangle((1384, 1038, 1396, 1054), 4, fill=(255, 255, 255, 140))
    elif th == 2:
        for i in range(48):
            x = 20 + i * 40; on = (i + int(t * 5)) % 2
            c = (255, 214, 10, 230) if on else (255, 45, 200, 230)
            d.ellipse((x, 8, x + 14, 22), fill=c); d.ellipse((x, H - 22, x + 14, H - 8), fill=c)
    elif th == 3:
        for y in range(0, H, 40): d.line((960, y, 960, y + 20), fill=(255, 255, 255, 90), width=4)
    elif th == 4:
        B = bokeh()
        for i in range(8):
            px = (rnd.random() * W + t * (14 + 14 * rnd.random())) % (W + 300) - 150; py = rnd.random() * H + 30 * math.sin(t * 0.5 + i)
            place(ov, B['b'], px, py, scale=0.6 + rnd.random())
    elif th == 5:
        y = int((t * 220) % (H + 200)) - 100
        d.rectangle((0, y, W, y + 6), fill=(120, 200, 255, 90)); d.rectangle((0, y + 6, W, y + 90), fill=(120, 200, 255, 22))
        for yy in range(0, H, 6): d.line((0, yy, W, yy), fill=(0, 0, 0, 28))
    elif th == 6:
        place(ov, bokeh()['s'], 1500, 760 - 520 * pr, scale=1.5)
    elif th == 7:
        L = 60
        for (x, y, sx, sy) in ((30, 30, 1, 1), (W - 30, 30, -1, 1), (30, H - 30, 1, -1), (W - 30, H - 30, -1, -1)):
            d.line((x, y, x + sx * 120, y), fill=(0, 255, 180, 200), width=5); d.line((x, y, x, y + sy * 120), fill=(0, 255, 180, 200), width=5)
    else:
        for i in range(70):
            px = rnd.random() * W; py = rnd.random() * H * 0.8; ph = rnd.random() * 6
            a = int(70 + 170 * (0.5 + 0.5 * math.sin(t * 2 + ph))); r = 1.5 + 2.5 * rnd.random()
            d.ellipse((px - r, py - r, px + r, py + r), fill=(255, 255, 255, a))
    if sc is not None:
        v = sc['n'] % 3
        o2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(o2)
        if v == 1:       # diagonal light bands sweeping
            for i in range(5):
                x = ((t * 90 + i * 520) % (W + 900)) - 450
                d2.polygon([(x, 0), (x + 120, 0), (x - 260, H), (x - 380, H)], fill=(255, 255, 255, 16))
        elif v == 2:     # pulsing rings from the centre
            for i in range(4):
                r = ((t * 120 + i * 190) % 760) + 40
                d2.ellipse((960 - r, 560 - r, 960 + r, 560 + r), outline=(255, 255, 255, int(46 * (1 - r / 800))), width=4)
        ov.alpha_composite(o2)
    cv.alpha_composite(ov)
    return cv

# ---------------------------------------------------------------- scene plan
def fit(txt, size, maxw, lo=56):
    while size > lo and E.twidth(txt, size) > maxw: size -= 4
    return size

SC = []; SFX = []
def edge_x(target, scale, poses, m=22):
    '''presenter x as near the screen edge as target, but with every pose of the scene (hands too) inside the frame'''
    lo, hi = -9999, 9999
    for _, p in poses:
        im, (gx, _, _) = E.host_img(p, 1, E.mouth_frame(0, True)); b = im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox(); k = scale * E.HSC
        lo = max(lo, m + (gx - b[0]) * k); hi = min(hi, W - m - (b[2] - gx) * k)
    return max(lo, min(hi, target))
def big_back(fn, cx, k=1.17, ncy=686):
    '''draw a content panel (centre cx, 659) and show it k times larger, centred on ncx, ncy'''
    ncx = 960 if cx == 960 else 1235 if cx > 960 else 685
    def f(cv, t):
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(ov, t)
        ov = ov.transform((W, H), Image.AFFINE, (1 / k, 0, cx - ncx / k, 0, 1 / k, 659 - ncy / k), Image.BICUBIC)
        cv.alpha_composite(ov)
    return f
# round frame (user rule 2026-12-23): about 5% of the picture time, about 3 s each (never over 4 s), at least 30 s apart, only pictures listed in ROUND
ROUND_SHARE, ROUND_MAX, ROUND_GAP = 0.05, 4.0, 30.0
_rnd = dict(used=0.0, last=-99.0, total=0.0)
def round_ok(tile, start, secs):
    if tile not in ROUND or not 2.0 <= secs <= ROUND_MAX or start < 10.0 or start - _rnd['last'] < ROUND_GAP: return False
    if _rnd['used'] + secs > max(ROUND_SHARE * _rnd['total'], 4.0): return False
    _rnd['used'] += secs; _rnd['last'] = start; return True

TWO_D = {'station', 'evap', 'teashop', 'lease', 'income', 'tiger', 'forest', 'forest_density', 'noshot', 'bushrun', 'fog', 'quiet', 'forward'}
import outfits as _OF
HOSTS = []; SOLO = set()   # scenes, and the ones shown full screen without the presenter
def sc_name(li): return str(INFO[li][2].get('name', ''))
def full_band(cv):
    '''soft dark band behind the small heading of a full-screen 2D scene'''
    if 'fb' not in _base:
        a = np.zeros((230, W, 4), np.uint8); a[..., :3] = (6, 8, 22); a[..., 3] = (200 * np.clip(1 - np.arange(230) / 230, 0, 1) ** .8).astype(np.uint8)[:, None]; _base['fb'] = Image.fromarray(a, 'RGBA')
    cv.alpha_composite(_base['fb'], (0, 0))
def build():
    for _l, (_n, _z) in CINE_SC.items():
        if not _n.startswith('cine_'): raise SystemExit(f'PROBLEM: the cinematic clip of line {_l} must be named cine_...')
        INFO[_l] = ('clip3d', 'L1', dict(name=_n))
    for _l in INFO: DS.stop_basic(INFO, _l)
    # 1. group lines into scenes
    items = []       # dict(lines=[i..], t0, t1)
    i = 0
    while i < len(LN):
        L = LN[i]
        if PART_CARDS and i in CH:
            items.append(dict(lines=[i], t0=L['t0'], t1=L['t1'], card=True)); i += 1; continue
        if i in CINE_SC:
            z = CINE_SC[i][1]; items.append(dict(lines=list(range(i, z + 1)), t0=L['t0'], t1=LN[z]['t1'], card=False, cine=True)); i = z + 1; continue
        g = dict(lines=[i], t0=L['t0'], t1=L['t1'], card=False)
        if L['t1'] - L['t0'] < 2.9 and i + 1 < len(LN) and (i + 1) not in CH and i + 1 in HD and i != 0 and (i + 1) not in INFO and i not in INFO:
            g['lines'].append(i + 1); g['t1'] = LN[i + 1]['t1']; i += 1
        items.append(g); i += 1
    # 2. assign
    for k, g in enumerate(items):
        g['th'] = theme_of(g['lines'][0]); g['n'] = k
        g['special'] = None
        if g['card']: continue
    for g in items:
        g['tiles'] = [] if g['card'] else [] if g.get('cine') else [t for l in g['lines'] for t in TM.get(l, [])]
    _rnd['total'] = sum(g['t1'] - g['t0'] for g in items if g['tiles'] and g['lines'][0] not in INFO)
    # presenter time and clothes
    for g in items:
        li = g['lines'][0]; kind = INFO[li][0] if li in INFO else None; nm = str(INFO[li][2].get('name', '')) if kind == 'clip3d' else ''
        words = ' '.join(str(w) for w in HD.get(li, ('', ''))[:2]).upper(); last = g['t1'] > TOT - 12 and HT.SECTION != 'first'
        k = None if g['card'] or g.get('cine') else ('info' if nm.startswith(('wb_', 'map_', 'obj_')) or kind not in TWO_D | {'clip3d'} else '2d') if kind else 'pic' if g['tiles'] else None
        HOSTS.append(dict(n=g['n'], t0=g['t0'], t1=g['t1'], kind=k, best_full=nm.startswith('obj_'), cine=bool(g.get('cine')), force=li in HOST_OFF or bool(g.get('cine')), keep=li in HOST_ON or li in WID or nm.startswith(('k_sub', 'hook')) or last
                          or (g['t0'] < 10 and HT.SECTION != 'rest' and not CINE) or 'WELCOME' in words or 'COMMENT' in words or bool({'shake', 'punch'} & set(CAM.get(li) or ()))))
    SOLO.update(h['n'] for h in HOSTS if h['cine'])                 # never with him, also in HOSTTIME=old
    SOLO.update(HT.soft(HOSTS))                                     # about 10 s after the new opening, also in HOSTTIME=old
    if HT.MODE == 'new': SOLO.update(HT.choose(HOSTS, TOT))
    wear = _OF.plan(OUTFIT, [(c, LN[c]['t0']) for c in CH], [(h['t0'], h['t1']) for h in HOSTS if h['n'] not in SOLO], TOT)
    # 4. build scene specs
    lay_prev = None; pose_prev = None; ci = 0; zc = 0; sc_i = 0; pic_hist = []; PIC_T = [0.0, 0.0]; PIC_K = {}
    for g in items:
        t0, t1 = g['t0'], g['t1']; dur = t1 - t0; th = g['th']
        sc = dict(n=g['n'], t0=t0, t1=t1, th=th, pics=[], texts=[], host=None, special=g['special'], lines=g['lines'],
                  wear=wear[max([l for l in wear if l <= g['lines'][0]], default=min(wear))])
        if not g.get('cine'): SFX.append((t0, 'whoosh' if not g['card'] else 'chime'))
        if g['card']:
            pn = CH.index(g['lines'][0]) + 1
            sc['host'] = dict(x=300, scale=0.62, bottom=H - 40, poses=[(0, 'present')], expr='happy')
            sc['texts'] = [lambda cv, t, pn=pn, T0=t0: tx(cv, f'PART {pn}', 150, YL, 1120, 400, t, T0 + 0.35, 'slam'),
                           lambda cv, t, s=PT[g['lines'][0]], T0=t0: tx(cv, s, fit(s, 84, 1150), WH, 1120, 600, t, T0 + 0.9, 'wipe'),
                           lambda cv, t, T0=t0: tx(cv, '- - - - - - -', 60, CY, 1120, 740, t, T0 + 1.4, 'pop')]
            sc['lay'] = 'card'; sc['cam'] = CAM.get(g['lines'][0])
            SFX.append((t0, 'hit'))
            SC.append(sc); lay_prev = 'card'; continue
        h = HD.get(g['lines'][0], ('', None, 'n'))
        main, sub, mood = h
        if len(g['lines']) > 1:
            h2 = HD.get(g['lines'][1])
            if h2: sub = h2[0]
        lines0 = g['lines'][0]
        poses = POSE[mood]; p1 = poses[sc_i % len(poses)]
        if p1 == pose_prev: p1 = poses[(sc_i + 1) % len(poses)]
        if p1 == pose_prev: p1 = 'explain' if pose_prev != 'explain' else 'present'
        pl = [(0, p1)]
        if dur > 4.6:
            p2 = poses[(sc_i + 1) % len(poses)]
            if p2 == p1: p2 = 'explain' if p1 != 'explain' else 'point'
            pl.append((min(3.0, dur / 2 + 0.2), p2)); pose_prev = p2
        else: pose_prev = p1
        expr = EXPR[mood]
        sc['mood'] = mood
        sc_i += 1
        col = MAINC[ci % 4]; ci += 1
        ms = MSTYLE[ci % len(MSTYLE)]
        has_pic = bool(g.get('tiles'))
        # special scenes
        if g['special'] == 'check':
            labs = [('1', 'BRAIN'), ('2', 'WILLPOWER'), ('3', 'MENU')]
            sc['host'] = dict(x=960, scale=0.42, bottom=H - 40, poses=[(0, 'count'), (1.8, 'thumbs')], expr='happy')
            sc['texts'] = [lambda cv, t, T0=t0: tx(cv, '3 BIG THINGS', 112, WH, 960, 150, t, T0 + 0.3, 'letters')]
            def chk(cv, t, t0=t0, labs=labs):
                for i, (num, lab) in enumerate(labs):
                    r = t - (t0 + 0.7 + i * 0.6)
                    if r > 0:
                        s = eout_back(r / 0.4); c = [CY, MG, YL][i]
                        card = Image.new('RGBA', (400, 290), (0, 0, 0, 0)); dd = ImageDraw.Draw(card)
                        dd.rounded_rectangle((8, 8, 392, 282), 30, fill=(18, 22, 60, 235), outline=c + (255,), width=6)
                        dd.ellipse((150, 24, 250, 124), fill=c + (255,)); dd.text((200, 74), num, font=fnt(80), fill=NV + (255,), anchor='mm')
                        dd.text((200, 205), lab, font=fnt(fit(lab, 70, 360)), fill=WH + (255,), anchor='mm')
                        place(cv, card, [480, 960, 1440][i], 370, scale=max(0.02, s))
                        rec('text', [480, 960, 1440][i] - 190, 240, [480, 960, 1440][i] + 190, 510)
                        SFX_ADD = None
            sc['back'] = chk
            for i in range(3): SFX.append((t0 + 0.7 + i * 0.6, 'tick'))
            sc['lay'] = 'check'; SC.append(sc); lay_prev = 'check'; continue
        if g['special'] == 'num':
            val = int(main); lab = sub
            sc['host'] = dict(x=420, scale=0.8, bottom=H - 40, poses=pl, expr=expr)
            def ring(cv, t, t0=t0, val=val, lab=lab):
                r = t - (t0 + 0.2); k = ease(r / 1.3); v = int(round(val * k))
                cx, cy = 1290, 450
                rg = Image.new('RGBA', (640, 640), (0, 0, 0, 0)); rd = ImageDraw.Draw(rg)
                pulse = 1 + 0.03 * math.sin(t * 5)
                rd.ellipse((30, 30, 610, 610), outline=CY + (255,), width=18)
                rd.arc((30, 30, 610, 610), -90, -90 + 360 * k, fill=MG + (255,), width=26)
                gl = rg.filter(ImageFilter.GaussianBlur(18))
                place(cv, gl, cx, cy, scale=pulse); place(cv, rg, cx, cy, scale=pulse)
                tx(cv, str(v), 330, WH, cx, cy - 10, t, t0 + 0.2, 'fade', True, box=False)
                tx(cv, lab, fit(lab, 70, 900), CY, cx, cy + 395, t, t0 + 1.4, 'pop', box=False)
                rec('text', cx - 330, cy - 330, cx + 330, cy + 330)
            sc['back'] = ring
            SFX.append((t0 + 0.2, 'rise')); SFX.append((t0 + 1.5, 'hit'))
            sc['lay'] = 'num'; SC.append(sc); lay_prev = 'num'; continue
        # layouts
        lays = ['L1', 'L2', 'L3'] if has_pic else ['L4', 'L5']
        lay = lays[sc_i % len(lays)]
        if lay == lay_prev: lay = lays[(sc_i + 1) % len(lays)]
        if has_pic and sc['n'] % 7 == 3: lay = 'L3' if lay_prev != 'L3' else 'L1'
        if g['lines'][0] in INFO: lay = INFO[g['lines'][0]][1]
        elif g['lines'][0] in WID and has_pic: lay = ('L1', 'L2')[g['n'] % 2]
        elif PLACEMENT == 'new' and has_pic:
            lay = PL.choose(g['n'], len(g['tiles']), dur, t0, pic_hist, opening=not HOOK_CLIP, full_t=PIC_T[0], tot_t=PIC_T[1], mood=mood, kt=PIC_K,
                          vs=any(w in (main + ' ' + sub).upper() for w in (' VS', 'VS ', 'VERSUS', 'BEFORE', 'AFTER', 'OLD', 'NEW')))
        solo = g['n'] in SOLO
        if solo: lay = ('S2' if INFO[lines0][0] == 'clip3d' and anim2d.clip_width(sc_name(lines0)) >= 1600 else 'S1') if lines0 in INFO else 'F1'
        if g.get('cine'): lay = 'S3'
        if (not solo and PLACEMENT == 'new' and has_pic and g['lines'][0] not in INFO and g['lines'][0] not in WID and len(g['tiles']) == 1 and round_ok(g['tiles'][0], t0, dur)):
            lay = 'R1' if g['n'] % 2 == 0 else 'R2'      # rare round layout
        if has_pic and g['lines'][0] not in INFO:
            pic_hist.append(lay); PIC_T[1] += dur; PIC_K[PL.KIND(lay)] = PIC_K.get(PL.KIND(lay), 0.0) + dur
            if lay in PL.FULL_LAYS: PIC_T[0] += dur
        lay_prev = lay
        sc['lay'] = lay
        sc['cam'] = CAM.get(g['lines'][0])
        # texts
        sub_t = t0 + (1.3 if dur > 3.4 else 0.9)
        if lay == 'S3': pass      # cinematic scene: its few words are in the clip
        elif lay in ('S1', 'S2'):   # full screen without the presenter: small heading at the top, everything else for the content
            sc['texts'].append(lambda cv, t, m=main, c=col, st=ms, T0=t0, q=(84, 66) if lay == 'S2' else (76, 52): tx(cv, m, fit(m, q[0], 1500), c, 960, q[1], t, T0 + 0.3, st))
            SFX.append((t0 + 0.3, 'pop'))
            if sub:
                sc['texts'].append(lambda cv, t, s=sub, ST=sub_t, cc=(CY if col != CY else YL), q=((60, 146) if lay == 'S2' else (56, 122)) if E.MIX else (50, 140) if lay == 'S2' else (44, 114): tx(cv, s, fit(s, q[0], 1400), cc, 960, q[1], t, ST, 'wipe', box=False))
                SFX.append((sub_t, 'pop'))
        elif lay == 'N1':   # news bar: heading + sub heading inside the dark lower-third bar, left side
            size = fit(main, 100, 1180)
            sc['texts'].append(lambda cv, t, m=main, s=size, c=col, st=ms, T0=t0, nx=PL.news_text_x(g['n']): tx(cv, m, s, c, nx, 868, t, T0 + 0.3, st))
            SFX.append((t0 + 0.3, 'pop'))
            if sub:
                sc['texts'].append(lambda cv, t, s=sub, ST=sub_t, cc=(CY if col != CY else YL), nx=PL.news_text_x(g['n']): tx(cv, s, fit(s, 54, 1180), cc, nx, 952, t, ST, 'wipe', box=False))
                SFX.append((sub_t, 'pop'))
        elif lay in PL.TOP_TEXT_LAYS:
            mcx = 960 if lay != 'L3' else 880
            size = fit(main, 140, 1500 if lay != 'L3' else 1300)
            sc['texts'].append(lambda cv, t, m=main, s=size, c=col, x=mcx, st=ms, T0=t0: tx(cv, m, s, c, x, 160, t, T0 + 0.3, st))
            SFX.append((t0 + 0.3, 'pop'))
            if sub:
                if lay == 'L3':
                    sc['texts'].append(lambda cv, t, s=sub, ST=sub_t: sticker(cv, s, fit(s, 56, 520, 36), MG, WH, 330, 600, t, ST, -4))
                else:
                    sc['texts'].append(lambda cv, t, s=sub, ST=sub_t, cc=(CY if col != CY else YL): tx(cv, s, fit(s, 70, 1400), cc, 960, 278 if E.MIX else 266, t, ST, 'wipe', box=True))
                SFX.append((sub_t, 'pop'))
        else:
            tcx = 620 if lay in ('L4', 'F2') else 1300
            mw = 960
            if E.twidth(main, 110) > mw and ' ' in main:
                w = main.split(' '); best = min(range(1, len(w)), key=lambda k: abs(len(' '.join(w[:k])) - len(' '.join(w[k:]))))
                lines = [' '.join(w[:best]), ' '.join(w[best:])]
            else: lines = [main]
            size = fit(max(lines, key=len), 180 if len(lines) == 1 else 144, mw)
            y = 380 if len(lines) == 1 else 330
            for j, ln_ in enumerate(lines):
                sc['texts'].append(lambda cv, t, m=ln_, s=size, c=col, x=tcx, yy=y + j * (size * 1.05), st=ms, dl=j * 0.35, T0=t0: tx(cv, m, s, c, x, yy, t, T0 + 0.3 + dl, st))
            SFX.append((t0 + 0.3, 'pop'))
            if sub:
                yy = y + (len(lines) - 1) * size * 1.05 + 190
                sc['texts'].append(lambda cv, t, s=sub, x=tcx, yy=yy, ST=sub_t, cc=(MG if col != MG else CY): sticker(cv, s, fit(s, 72, 900, 36), cc, WH, x, yy, t, ST, -3))
                SFX.append((sub_t, 'pop'))
        # host
        if solo: pass
        elif lay == 'L1': sc['host'] = dict(x=edge_x(230, .58, pl), scale=0.58, bottom=H - 40, poses=pl, expr=expr)
        elif lay == 'L2': sc['host'] = dict(x=edge_x(1690, .58, pl), scale=0.58, bottom=H - 40, poses=pl, expr=expr)
        elif lay == 'L3': sc['host'] = dict(x=1640, scale=0.55, bottom=H - 40, poses=pl, expr=expr)
        elif lay in PL.NEW_LAYS: sc['host'] = PL.host_for(lay, g['n'], pl, expr)
        elif lay == 'L4': sc['host'] = dict(x=1480, scale=0.92, top=100, poses=pl, expr=expr)
        else: sc['host'] = dict(x=edge_x(330, .92, pl), scale=0.92, top=100, poses=pl, expr=expr)
        if g['lines'][0] in INFO:
            kind = INFO[g['lines'][0]][0]; icx = 960 if solo else 1290 if lay == 'L1' else 640
            sc['kind'] = kind; sc['clip'] = str(INFO[g['lines'][0]][2].get('name', '')) if kind == 'clip3d' else ''
            fn = getattr(I, kind); kw = INFO[g['lines'][0]][2] if len(INFO[g['lines'][0]]) > 2 else {}
            sc['back'] = big_back(lambda cv, t, fn=fn, T0=t0, T1=t1, x=icx, kw=kw: fn(cv, t, T0, T1, x, 660, **kw), icx, *((1.47, 592) if solo else ()))
            if lay == 'S2':
                def full2d(cv, t, T0=t0, T1=t1, kw=kw): anim2d.clip3d(cv, t, T0, T1, 960, 540, **dict(kw, full=True)); full_band(cv)
                sc['back'] = full2d
            if lay == 'S3': sc['back'] = lambda cv, t, T0=t0, T1=t1, kw=kw: anim2d.clip3d(cv, t, T0, T1, 960, 540, **dict(kw, full=True))
            _m = anim2d.object_meta(sc['clip']) if sc['clip'] else None
            if _m: SFX.extend([(t0 + a, 'tick') for a in _m['at'] if t0 + a < t1]); SFX.append((t0 + min(_m['end'], dur - .3), 'hit'))
            if lay == 'S3': pass      # its sounds come from tools/cine.py sound
            elif kind == 'clip3d' and not str(INFO[g['lines'][0]][2].get('name', '')).startswith(('wb_', 'k2_', 'obj_')): SFX.extend([(t0 + 0.2, 'whoosh2'), (t0 + 0.6, 'rise')])
            elif kind == 'forest_density': SFX.extend([(t0 + 0.4, 'rise'), (t0 + 1.4, 'whoosh2'), (t0 + 2.4, 'hit'), (t0 + 3.4, 'tick')])
            elif kind == 'tn_zoom': SFX.extend([(t0 + 0.2, 'whoosh'), (t0 + 3.4, 'chime'), (t0 + 4.4, 'whoosh2'), (t0 + 7.8, 'pop'), (t0 + 10.0, 'chime')])
            elif kind in ('globe_land', 'usmap'): SFX.append((t0 + 0.2, 'whoosh')); SFX.append((t0 + 1.4, 'chime')); SFX.append((t0 + 1.9, 'pop'))
            else: SFX.append((t0 + 0.2, 'tick'))
        if sc.get('cam') and ('shake' in sc['cam'] or 'punch' in sc['cam']): SFX.append((t0 + (0.0 if 'shake' in sc['cam'] else 0.0), 'hit'))
        # pictures
        tl = g.get('tiles', [])
        if tl and lay in PL.NEW_LAYS:
            sc['pics'] = PL.pictures(lay, tl, t0, t1, dur, g['n'], zc, SHP, ENT)
            for pp in sc['pics']: SFX.append((pp['t0'], 'whoosh2'))
            zc += len(tl)
        elif tl:
            slice_ = min(6.2, (dur - 0.25) / len(tl))
            for j, tk in enumerate(tl):
                st, ar = SHP[(zc + j + sc['n']) % len(SHP)]
                if lay == 'L3' and st in ('phone', 'tv') and not ar: st, ar = 'neon', 1.6
                if g['lines'][0] not in WID and round_ok(tk, t0 + 0.25 + j * slice_, slice_): st, ar = 'circle', 1.0
                cx = {'L1': 1240, 'L2': 680, 'L3': 830}[lay] if ar else {'L1': 1360, 'L2': 560, 'L3': 960}[lay]
                hh = 610 if ar else {'phone': 620, 'circle': 540}.get(st, 560)
                ent = ENT[(zc + j) % len(ENT)]
                sc['pics'].append(dict(tile=tk, t0=t0 + 0.25 + j * slice_, t1=t0 + 0.25 + (j + 1) * slice_, style=st, ar=ar, cx=cx + (0 if j % 2 == 0 else 20),
                                       cy=675, h=hh, zoom='in' if (zc + j) % 2 == 0 else 'out', enter=ent, rot=[-3, 2, 0, 3][(zc + j) % 4] if not ar else [-2, 1.5, 0, 2][(zc + j) % 4]))
                SFX.append((t0 + 0.25 + j * slice_, 'whoosh2'))
            zc += len(tl)
        if False and g['lines'][0] in CALL and tl:
            big, small = CALL[g['lines'][0]]; ccx = {'L1': 840, 'L2': 1090, 'L3': 560}[lay]
            sc['texts'].append(lambda cv, t, b=big, s_=small, X=ccx, ST=t0 + 1.0: sticker(cv, f'{b}  {s_}', 50, YL, NV, X, 935, t, ST, -4))
            SFX.append((t0 + 1.0, 'pop'))
        if tl and g['lines'][0] in WID and lay in ('L1', 'L2', 'L3'):
            X0 = {'L1': 1385, 'L2': 535, 'L3': 900}[lay]
            sc['pics'] = []
            pair = PARTNER.get(g['lines'][0]); tk0 = tl[0]
            if pair == tk0: pair = None   # never the same picture twice on screen
            if pair:
                specs = [(tk0, 'neon', X0 - 150, 565, -2.0, 390), (pair, 'card', X0 + 150, 800, 2.5, 390)]
            else:
                specs = [(tk0, 'neon', X0, 675, 0, 590)]
            for jj, (tk, st_, px, py, rt, hh_) in enumerate(specs):
                sc['pics'].append(dict(tile=tk, t0=t0 + 0.25 + jj * 0.35, t1=t1 - 0.1, style=st_, ar=1.5, cx=px, cy=py, h=hh_, zoom='in' if jj == 0 else 'out',
                                       enter=['pop', 'slide_up'][jj % 2], rot=rt))
            wx = {'L1': 720, 'L2': 1200, 'L3': 250}[lay]
            sc['texts'].append(lambda cv, t, k=WID[g['lines'][0]], T0=t0, x=wx: I.widget(cv, t, T0, k, x, 640))
            SFX.append((t0 + 0.9, 'pop')); SFX.append((t0 + 1.5, 'tick'))
        SC.append(sc)
    # zoom direction: exactly half of all pictures zoom IN and half zoom OUT (alternating in time order, user rule 2026-12-20)
    _zi = 0
    for sc in SC:
        for pp in sc['pics']:
            pp['zoom'] = 'in' if _zi % 2 == 0 else 'out'; _zi += 1
    k_ = 0
    for sc in SC:
        if sc['pics'] and sc['lay'] in ('L1', 'L2', 'L3'):
            k_ += 1
            if k_ % 4 == 0: sc['bgtile'] = sc['pics'][0]['tile']
    # transitions
    ti = 0
    for k, sc in enumerate(SC):
        if k == 0: sc['trans'] = 'cut'; continue
        if sc['lay'] == 'S3': sc['trans'] = 'cut'                       # a cinematic scene cuts in and fades out
        elif SC[k - 1]['lay'] == 'S3': sc['trans'] = 'fade'
        elif sc['lay'] == 'card': sc['trans'] = 'flash'
        elif SC[k - 1]['lay'] == 'card': sc['trans'] = 'wipe'
        else:
            sc['trans'] = TRANSK[ti % len(TRANSK)]
            if sc['trans'] == 'flash': ti += 1; sc['trans'] = TRANSK[ti % len(TRANSK)]
            ti += 1
build()
BO = [s['t0'] for s in SC]

def source_tag(cv, txt, sc, k):
    """small 'Source: ...' label on the content side, above the bottom margin"""
    f = fnt(28); txt = ('ஆதாரம்: ' if E.MIX else 'Source: ') + txt; w = E.twidth(txt, 28); x = (sc.get('host') or {}).get('x', 0); cx = 960 if not sc.get('host') else 1290 if x < 800 else 640 if x > 1100 else 1480
    im = Image.new('RGBA', (int(w) + 40, 36), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, 35), 11, fill=(8, 10, 28, 215)); E.draw_mid(d, (im.width / 2, 17), txt, 25, (225, 230, 245, 255)) if E.has_ta(txt) else d.text((im.width / 2, 18), txt, font=f, fill=(225, 230, 245, 255), anchor='mm')
    if k < 1: im.putalpha(im.getchannel('A').point(lambda a: int(a * k)))
    cv.alpha_composite(im, (int(cx - im.width / 2), H - 38 - 36))


def scene_draw(sc, cv, t, fr, outgoing=False):
    t0 = sc['t0']; E.set_outfit(sc.get('wear'))
    if sc.get('back'): sc['back'](cv, t)
    for p in sc['pics']: draw_pic(cv, p, t, outgoing)
    if sc.get('host'): draw_host(cv, sc['host'], t, fr, t0, outgoing)
    for fn in sc['texts']: fn(cv, t)
    if SRC.get(sc['lines'][0]) and t - t0 > 0.5 and not outgoing: source_tag(cv, SRC[sc['lines'][0]], sc, min(1, (t - t0 - 0.5) / 0.4))

_idx = [0]
def opening_frame(fr, t):
    """first 10 s: 2 pictures, then 1 picture, then full screen (see opening.py)"""
    n = OP.phase(t)
    base = next((s for s in SC if t < s['t1']), SC[-1])
    li = base['lines'][0]
    main, sub = HD.get(li, ('', '', 'n'))[:2]
    o = OP.scene(n, OP.tiles(TM, OPENING), 0.0, 10.0, PL)
    cv = draw_bg2(t, base['th'], dict(base, bgtile=None))
    for p in o['pics']: draw_pic(cv, p, t, False)
    E.set_outfit(base.get('wear')); draw_host(cv, o['host'], t, fr, OP.PHASES[n][0], False)
    x, y, mw = o['head']
    at = max(base['t0'], OP.PHASES[n][0] if n == 2 else 0.0)
    if main: tx(cv, main, fit(main, 120, mw), YL, x, y, t, at + 0.1, 'pop')
    if sub: tx(cv, sub, fit(sub, 62, mw), CY, x, y + 106, t, at + 0.6, 'wipe', box=True)
    return I.camfx(cv, t, dict(base, lay=o['lay'])).convert('RGB')

def render_frame(fr):
    t = fr / FPS
    if not HOOK_CLIP and t < 10.0: return opening_frame(fr, t)
    idx = _idx[0]
    if not (SC[idx]['t0'] <= t < SC[idx]['t1']) :
        idx = next((i for i, s in enumerate(SC) if t < s['t1']), len(SC) - 1)
    _idx[0] = idx
    sc = SC[idx]
    cv = draw_bg2(t, sc['th'], sc)
    scene_draw(sc, cv, t, fr)
    if idx > 0 and t - sc['t0'] < 0.35 and sc['trans'] != 'cut':
        pv = draw_bg2(t, SC[idx - 1]['th'], SC[idx - 1])
        scene_draw(SC[idx - 1], pv, t, fr, outgoing=True)
        cv = transition(pv, cv, sc['trans'], (t - sc['t0']) / 0.35)
    cv = I.camfx(cv, t, sc)
    return cv.convert('RGB')

def render(a, b, out):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(render_frame(f).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'still':
        for ts in sys.argv[2:]: render_frame(int(float(ts) * FPS)).save(f'/home/claude/sx/st_{ts}.png')
    elif cmd == 'seg': render(int(float(sys.argv[2]) * FPS), int(float(sys.argv[3]) * FPS), sys.argv[4])
    elif cmd == 'info':
        print(len(SC), 'scenes'); from collections import Counter
        print(Counter(s['lay'] for s in SC)); print(sum(len(s['pics']) for s in SC), 'pics')
        pt = sum(p['t1'] - p['t0'] for s in SC for p in s['pics']); print('coverage', round(pt / TOT * 100, 1))
        print('CHAPTERS (add 1.5 s after the disclaimer card): 0:00 ' + ' | '.join(['Start'] + ['%d:%02d %s' % (LN[c]['t0'] // 60, LN[c]['t0'] % 60, PT.get(c, '?')) for c in CH]))
        for c in CH:
            if not PART_CARDS and not HD.get(c, ('',))[0]: print('WARNING: topic-change line', c, 'has no heading in HD (it is a normal scene now, not a card)')
        print(Counter(s['trans'] for s in SC))
        import re                                 # on-screen words may ask, tell or show a cost, but never order the viewer (user rule 2026-12-24)
        def _texts(v):
            if isinstance(v, str): yield v
            elif isinstance(v, dict):
                for q in v.values(): yield from _texts(q)
            elif isinstance(v, (list, tuple, set)):
                for q in v: yield from _texts(q)
        for _l in sorted(set(HD) | set(INFO)):
            for _t in _texts((HD.get(_l, ()), INFO.get(_l, ()))):
                _u = _t.upper().strip()
                if (re.match(r"(?:DON'T |ALWAYS |JUST )?(?:BUY|SELL|INVEST|SKIP|PICK|CHOOSE)\b", _u) and not re.search(r"\?| OR | VS ", _u)) or re.search(r"\bMUST BUY\b|\bBEST CHOICE\b|\bYOU SHOULD\b", _u):
                    print('WARNING: line', _l, 'orders the viewer on screen:', _t, '- make it a question, a story or a result (BUY OR RENT?, ARVIND BOUGHT AN EV, WINNER: EV)')
                if re.search('(வாங்குங்க|வாங்கிடுங்க|வித்துடுங்க|முதலீடு பண்ணுங்க|போட்டு வைங்க)(?!.*\\?)', _t): print('WARNING: line', _l, 'orders the viewer on screen:', _t)
        _w = [w for _l in HD for _t in HD[_l][:2] if _t for w in re.findall(r'[^\W\d_]+(?:[\u0b80-\u0bff]+)?', _t) if len(w) > 1]
        _ta = sum(1 for w in _w if E.has_ta(w)) / max(1, len(_w)) * 100
        print('on-screen words:', 'Tamil + English mix, headings %.0f%% Tamil (aim about 75%%)' % _ta if E.MIX else 'English')
        if E.MIX and not 60 <= _ta <= 92: print('WARNING: the headings are', 'too much English: only words everybody says in English stay English' if _ta < 60 else 'almost only Tamil: words like EMI, LOAN, PETROL stay in English letters')
        if E.MIX:
            for _l in HD:
                if HD[_l][0] and fit(HD[_l][0], 120, 1500) < 88: print('WARNING: line', _l, 'heading is too long and gets small, use fewer words:', HD[_l][0])
                if HD[_l][1] and fit(HD[_l][1], 62, 1300) < 54: print('WARNING: line', _l, 'sub heading is too long and gets small:', HD[_l][1])
        if not E.MIX and _ta > 0: print('WARNING: Tamil words in the headings but TEXT=english: put TEXT=mix in front if he chose the mix')
        for _l in HD:
            for _t in HD[_l][:2]:
                _m = re.search('லோன்|பெட்ரோல்|பேங்க்|சேலரி|ப்ராஃபிட்|டேக்ஸ்|இஎம்ஐ|பட்ஜெட்', _t or '')
                if _m: print('WARNING: line', _l, 'has an English word in Tamil letters:', _m[0])
        for s in SC:
            _f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clips', str(s.get('clip') or '-'), 'text.txt')
            if os.path.exists(_f) and open(_f).read().strip() != E.TEXT: print('WARNING:', s['clip'], 'was rendered with TEXT=' + open(_f).read().strip() + ', this video is TEXT=' + E.TEXT + ': render it again')
        print('placement:', PLACEMENT)
        two = TWO_D
        t2 = sum(s['t1'] - s['t0'] for s in SC if s.get('kind') in two or (s.get('kind') == 'clip3d' and s['clip'] != 'hook' and not s['clip'].startswith(('wb_', 'map_', '3d_', 'obj_', 'cine_'))))
        _ci = [s for s in SC if s['lay'] == 'S3']; _cs = sum(s['t1'] - s['t0'] for s in _ci); NORMAL = max(1, TOT - _cs)      # the scene mix is counted without the cinematic scenes
        need = 30 if os.environ.get('PROFILE') == 'money' else 35
        print('2D ANIMATION SHARE', round(t2 / NORMAL * 100, 1), '% (need', need, '%)', 'OK' if t2 / NORMAL * 100 >= need else 'TOO LOW')
        for _l in HT.cine_report(_ci, TOT): print(_l)
        for _l in PL.variety_report(SC, HOOK_CLIP, new=PLACEMENT == 'new'): print(_l)
        if HT.MODE == 'new':
            for _l in HT.report(HOSTS, SOLO, TOT): print(_l)
            for s in SC:
                if s['lay'] == 'S1' and s.get('kind') == 'clip3d' and not s['clip'].startswith(('wb_', 'map_', 'obj_')): print('note: line', s['lines'][0], s['clip'], 'has small frames, shown as a big panel; render it again with HOSTTIME=new for full screen')
        else: print('presenter time: old (in every scene)')
        if CHAR == 'M3':
            _w = [(s['t0'], s['wear']) for k, s in enumerate(SC) if k == 0 or s['wear'] != SC[k - 1]['wear']]
            print('clothes:', ', '.join('%d:%02d %s' % (a // 60, a % 60, b) for a, b in _w))
            _t = {}
            for s in SC:
                if s['n'] not in SOLO: _t[s['wear']] = _t.get(s['wear'], 0) + s['t1'] - s['t0']
            print('share of his time: ' + ', '.join('%s %.0f%%' % (a, b / sum(_t.values()) * 100) for a, b in _t.items()))
            if HT.SECTION != 'first' and TOT > 240 and max(_t.values()) / sum(_t.values()) > .33: print('WARNING: one outfit takes more than about 30% of his time: add an OUTFIT entry where a new sub-topic starts')
            if len(_w) > 6 or any(b[0] - a[0] < 30 for a, b in zip(_w, _w[1:])): print('WARNING: clothes change too often (3 to 5 times in a full video, at topic changes)')
        _ob = [(s['clip'], (anim2d.object_meta(s['clip']) or {}).get('type'), s) for s in SC if str(s.get('clip', '')).startswith('obj_')]
        if _ob: print('infographic designs:', ', '.join('%d:%02d %s' % (s['t0'] // 60, s['t0'] % 60, k) for _, k, s in _ob))
        for _l in DS.report(SC, lambda c: (anim2d.object_meta(c) or {}).get('type')): print(_l)
        for n_, k, s in _ob:
            e = (anim2d.object_meta(n_) or {}).get('end', 0)
            if e + 1.2 > s['t1'] - s['t0']: print('WARNING:', n_, 'shows its total at %.1f s but the scene is only %.1f s' % (e, s['t1'] - s['t0']))
        print('round frame: %.1f s = %.1f%% of picture time (max 5%%)' % (_rnd['used'], _rnd['used'] / max(.1, _rnd['total']) * 100))
        if not HOOK_CLIP:
            SFX.extend([(3.0, 'pop'), (6.0, 'hit')])
            print('opening pictures (0-3 two, 3-6 one, 6-10 full):', OP.tiles(TM, OPENING))
        json.dump(SFX, open('/home/claude/sx/sfx.json', 'w'))
        # music ranges: look up each MUSIC line's own scene start/end time so it can fade in/out under just that scene
        mranges = []
        for li, (mood, lvl) in MUSIC.items():
            for sc in SC:
                if li in sc['lines']: mranges.append((sc['t0'], sc['t1'], mood, lvl)); break
        json.dump(mranges, open('/home/claude/sx/music.json', 'w'))
