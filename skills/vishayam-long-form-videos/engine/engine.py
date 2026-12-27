import math, wave, sys, os, random, json, subprocess
from functools import lru_cache
import numpy as np
from PIL import features, Image, ImageDraw, ImageFont, ImageFilter, ImageChops
from host import prep, compose
CHAR = os.environ.get('CHAR', 'M3')      # M3 is the standard presenter; H1, M2, F1, M3, or a newer character that ships its own host_<name>.py (characters/ in the GitHub repo)
HSC = 1.0
_rig = None
if CHAR == 'F1':
    from host_f import prep, compose
    HSC = 1206 / 710.0
elif CHAR == 'M2':
    from host_m2 import prep, compose
    HSC = 1206 / 707.0                    # F1 sprites are 710 px tall, H1 sprites 1206 px
elif CHAR == 'M3':
    from host_m3 import prep, compose     # M3: glasses, curly hair, olive bomber, maroon tee (sprites in engine/m3/)
    import host_m3 as _rig
    HSC = 1206 / 1620.0                   # M3 standing poses are about 1505 px tall (+ headroom for raised hands)
elif CHAR != 'H1':
    import importlib
    _rig = importlib.import_module('host_' + CHAR.lower()); prep, compose = _rig.prep, _rig.compose
    HSC = getattr(_rig, 'HSC', 1206 / 1620.0)

W, H, FPS = 1920, 1080, 24
AUD = '/home/claude/work/engine/full.wav'
FP = '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'
TAMIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tamil.ttf')
TEXT = os.environ.get('TEXT', 'english')      # mix = Tamil + English words on screen, english = as always (user rule 2026-12-27)
MIX = TEXT == 'mix'
if TEXT not in ('mix', 'english'): raise SystemExit('TEXT is mix or english')
if MIX and not features.check('raqm'): raise SystemExit('Tamil letters need Pillow with raqm: pip install -U pillow')
CY = (0, 229, 255); MG = (255, 45, 200); YL = (255, 214, 10); WH = (255, 255, 255)
RD = (255, 70, 90); GR = (60, 255, 160); NV = (9, 12, 38)
REC = []          # layout rectangles (for the overlap check)


def _pic_seed(tile):
    """stable 0..1 value per picture tile id (not Python's hash(), which is randomized per run),
    so each picture's motion is fixed but different from its neighbours across renders"""
    import hashlib
    h = hashlib.md5(('picwobble_' + str(tile)).encode()).hexdigest()
    return int(h[:8], 16) / 0xFFFFFFFF
RECON = False


def rec(kind, x0, y0, x1, y1):
    if RECON:
        REC.append((kind, int(x0), int(y0), int(x1), int(y1)))


@lru_cache(None)
def fnt(s, ta=False):
    # FreeSansBold has no Tamil glyphs; Tamil letters use Anek Tamil (tamil.ttf in this folder)
    return ImageFont.truetype(TAMIL if ta else FP, int(s))


def has_ta(t):
    return any('\u0b80' <= c <= '\u0bff' for c in t)


def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)


def eout_back(x, k=1.70158):
    x = max(0, min(1, x)); x -= 1
    return 1 + (k + 1) * x ** 3 + k * x ** 2


def eout(x):
    x = max(0, min(1, x)); return 1 - (1 - x) ** 3


# ------------------------------------------------------------------ audio envelope -> mouth
def load_env():
    with wave.open(AUD) as wf:
        sr = wf.getframerate(); raw = wf.readframes(wf.getnframes())
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = sr // FPS; m = len(x) // hop
    rms = np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1))
    ref = np.percentile(rms, 95) + 1e-6
    e = np.clip(rms / ref, 0, 1.5)
    return np.convolve(e, [.25, .5, .25], mode='same')


ENV = load_env()
NFR = len(ENV)


def _mouth_states():
    e = np.convolve(ENV, np.ones(3) / 3, mode='same')
    st = []; cur = 0; hold = 99; pend = None; pc = 0
    for v in e:
        up = {0: 0.22, 1: 0.80, 2: 9}[cur]; dn = {0: -1, 1: 0.16, 2: 0.55}[cur]
        cand = cur + 1 if v > up else (cur - 1 if v < dn else cur)
        if cand != cur and hold >= 3:
            if v > 0.9 and cur == 0: cand = 1
            cur = cand; hold = 0
        hold += 1; st.append(cur)
    return st


MST = []


def mouth_state(fr):
    return MST[min(fr, len(MST) - 1)]


def blinking(fr):
    p = fr % 83
    return p in (0, 1, 2)


P, E_, M_ = prep()
_hc = {}


def set_outfit(name):
    if name and hasattr(_rig, 'set_outfit'): _rig.set_outfit(name)


def host_img(pose, eye, mouth):
    k = (pose, eye, mouth, getattr(_rig, 'OUTFIT', ''))
    if k not in _hc:
        if CHAR not in ('H1', 'F1', 'M2') and len(_hc) > 60: _hc.clear()   # M3 blends mouths: keep the cache small
        _hc[k] = compose(pose, eye, mouth)
    return _hc[k]


def _mouth_seq(happy):
    e = np.convolve(ENV, np.ones(3) / 3, mode='same')
    out = []; cur = 10 if happy else 1; hold = 9
    for i, v in enumerate(e):
        if v < 0.17: tgt = 10 if happy else 1
        elif v < 0.36: tgt = 2
        else:
            var = [3, 7, 5, 11, 3, 4, 12] if happy else [3, 7, 5, 12, 3, 4]
            if v > 0.85: var = [4, 3, 4, 7]
            tgt = var[(i // 3) % len(var)]
        if tgt != cur and hold >= 2: cur = tgt; hold = 0
        hold += 1; out.append(cur)
    return out


_MS = {}


def mouth_frame(fr, happy):
    if happy not in _MS: _MS[happy] = _mouth_seq(happy)
    q = _MS[happy]; return q[min(fr, len(q) - 1)]


def _eye_events():
    rnd = random.Random(11); ev = {}
    t = 1.0
    while t < 800:                                         # blinks: half, closed, closed, half
        f0 = int(t * FPS)
        for k, e in enumerate((2, 3, 3, 2)): ev[f0 + k] = ('blink', e)
        t += rnd.uniform(2.4, 4.6)
    t = 2.0
    while t < 0:                                         # quick glance sideways
        f0 = int(t * FPS); e = rnd.choice((5, 6))
        for k in range(9): ev.setdefault(f0 + k, ('gaze', e))
        t += rnd.uniform(4.0, 7.0)
    t = 3.5
    while t < 800:                                         # small brow raise
        f0 = int(t * FPS)
        for k in range(8): ev.setdefault(f0 + k, ('brow', 9))
        t += rnd.uniform(5.0, 9.0)
    return ev


EYEV = _eye_events()
BASE_EYE = {'neutral': 1, 'talking': 1, 'happy': 1, 'surprised': 4, 'thinking': 1, 'serious': 11}


def eye_frame(fr, expr):
    e = BASE_EYE.get(expr, 1)
    ev = EYEV.get(fr)
    if ev:
        kind, idx = ev
        if kind == 'blink': return idx
        if kind == 'gaze': pass
        if kind == 'brow' and expr in ('neutral', 'talking', 'happy'): return idx
    return e


if CHAR not in ('H1', 'F1', 'M2'):
    # M3 and newer characters: smooth continuous lip-sync from the voice (loudness + pitch + formants)
    import importlib as _il
    _m3_mix = _il.import_module('host_' + CHAR.lower()).mouth_mix
    def mouth_frame(fr, happy): return _m3_mix(fr, AUD)
    def _blinks():                                        # a blink every 2 to 3.4 s, now and then a double one; only for rigs that have eyelids (BLINK)
        ev = {}; rnd = random.Random(5); t = 1.4; seq = getattr(_rig, 'BLINK', ())
        while seq and t < 3600:
            for t2 in (t, t + .35) if rnd.random() < .12 else (t,):
                for k, e in enumerate(seq): ev[int(t2 * FPS) + k] = e
            t += rnd.uniform(2.0, 3.4)
        return ev
    _BL = _blinks()
    def eye_frame(fr, expr): return _BL.get(fr, 1)


# ------------------------------------------------------------------ helpers
def paste(cv, im, x, y):
    x = int(x); y = int(y)
    if x >= W or y >= H or x + im.width <= 0 or y + im.height <= 0: return
    sx = max(0, -x); sy = max(0, -y)
    ex = min(im.width, W - x); ey = min(im.height, H - y)
    sub = im.crop((sx, sy, ex, ey))
    cv.alpha_composite(sub, (x + sx, y + sy))


def xform(im, scale=1.0, rot=0.0, alpha=1.0, xs=1.0):
    if scale != 1.0 or xs != 1.0:
        im = im.resize((max(2, int(im.width * scale * xs)), max(2, int(im.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.05:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 0.999:
        a = im.split()[3].point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    return im


def place(cv, im, cx, cy, **kw):
    im = xform(im, **kw)
    paste(cv, im, cx - im.width / 2, cy - im.height / 2)
    return im.width, im.height


# ------------------------------------------------------------------ background (Neon Tech)
_bg = {}


def bg_static():
    if 'a' in _bg: return _bg['a']
    ys = np.linspace(0, 1, H)[:, None]
    xs = np.linspace(0, 1, W)[None, :]
    r = 9 + 22 * ys * xs; g = 12 + 6 * ys; b = 38 + 34 * (1 - ys) * (1 - xs) + 20 * ys
    arr = np.stack([r + 0 * xs, g + 0 * xs, b + 0 * xs], axis=2).astype(np.uint8)
    im = Image.fromarray(arr).convert('RGBA')
    _bg['a'] = im
    # glow orbs
    for nm, col in (('c', CY), ('m', MG)):
        o = Image.new('RGBA', (700, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        d.ellipse((150, 150, 550, 550), fill=col + (110,))
        _bg['o' + nm] = o.filter(ImageFilter.GaussianBlur(110))
    # vignette
    v = Image.new('L', (W, H), 0); d = ImageDraw.Draw(v)
    d.ellipse((-300, -250, W + 300, H + 250), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    blk = Image.new('RGBA', (W, H), (0, 0, 8, 255)); blk.putalpha(ImageChops.invert(v).point(lambda p: int(p * 0.55)))
    _bg['vig'] = blk
    return im


def draw_bg(t, mood=0, tint=None):
    base = bg_static().copy()
    cv = base
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # moving grid (perspective floor lines + vertical lines)
    hz = 560
    off = (t * 0.35) % 1
    for i in range(16):
        f = (i + off) / 16.0
        y = hz + (H - hz) * (f ** 2.0)
        d.line((0, y, W, y), fill=CY + (int(30 + 40 * f),), width=2)
    for i in range(-14, 15):
        xb = W / 2 + i * 150
        d.line((W / 2 + i * 22, hz, xb * 1.0 + (xb - W / 2) * 1.2, H), fill=CY + (36,), width=2)
    # floating glow orbs
    place(ov, _bg['oc'], 300 + 260 * math.sin(t * 0.37), 260 + 90 * math.cos(t * 0.5))
    place(ov, _bg['om'], 1550 + 200 * math.cos(t * 0.31), 760 + 100 * math.sin(t * 0.43))
    # drifting particles
    rnd = random.Random(7)
    for i in range(26):
        px = (rnd.random() * W + t * (10 + 18 * rnd.random())) % W
        py = (rnd.random() * H - t * (14 + 22 * rnd.random())) % H
        r = 2 + 3 * rnd.random()
        d.ellipse((px - r, py - r, px + r, py + r), fill=(0, 229, 255, 120))
    cv.alpha_composite(ov)
    cv.alpha_composite(_bg['vig'])
    return cv


# ------------------------------------------------------------------ text
def _runs(txt, size):
    """split into (str, font) runs: Tamil letters use Anek Tamil, everything else (digits, rupee, latin) the main font"""
    out = []
    for ch in txt:
        ta = has_ta(ch)
        if ch == ' ' and out: ta = out[-1][2]
        if out and out[-1][2] == ta: out[-1][0] += ch
        else: out.append([ch, None, ta])
    return [(t_, fnt(size, ta)) for t_, _, ta in out]


def twidth(txt, size):
    """real width of a heading as tx() and sticker() draw it (Tamil is drawn at 0.9 of the size)"""
    return sum(f_.getlength(t_) for t_, f_ in _runs(txt, int(size * 0.9))) if has_ta(txt) else fnt(size).getlength(txt)


def draw_mid(d, xy, txt, size, fill):
    """Tamil + English text centred on xy"""
    runs = _runs(txt, size); x = xy[0] - sum(f_.getlength(t_) for t_, f_ in runs) / 2; y = xy[1] + size * 0.30
    for t_, f_ in runs: d.text((x, y), t_, font=f_, fill=fill, anchor='ls'); x += f_.getlength(t_)


@lru_cache(None)
def text_img(txt, size, col, glow, stroke):
    mixed = has_ta(txt)
    pad = 40 if glow else 8
    if mixed:
        runs = _runs(txt, size)
        wtot = int(sum(f_.getlength(t_) for t_, f_ in runs)) + 2 * stroke + 4
        asc = max(f_.getmetrics()[0] for _, f_ in runs); dsc = max(f_.getmetrics()[1] for _, f_ in runs)
        w = wtot + pad * 2; h = asc + dsc + pad * 2 + 2 * stroke
        def put(d, sw, sf, fill):
            x = pad + stroke + 2
            for t_, f_ in runs:
                d.text((x, pad + stroke + asc), t_, font=f_, fill=fill, stroke_width=sw, stroke_fill=sf, anchor='ls'); x += f_.getlength(t_)
    else:
        f = fnt(size)
        bb = f.getbbox(txt, stroke_width=stroke)
        w = bb[2] - bb[0] + pad * 2; h = bb[3] - bb[1] + pad * 2
        def put(d, sw, sf, fill):
            d.text((pad - bb[0], pad - bb[1]), txt, font=f, fill=fill, stroke_width=sw, stroke_fill=sf)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if glow:
        g = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        put(ImageDraw.Draw(g), stroke + 2, col + (255,), col + (255,))
        g = g.filter(ImageFilter.GaussianBlur(9))
        g.putalpha(g.split()[3].point(lambda v: min(255, int(v * 0.9))))
        im.alpha_composite(g)
    if glow:
        # crisp heading: dark outline under a solid coloured fill (no white wash from the glow)
        put(ImageDraw.Draw(im), max(stroke, 5), (8, 10, 30, 255), (8, 10, 30, 255))
        put(ImageDraw.Draw(im), 0, col + (255,), col + (255,))
    else:
        put(ImageDraw.Draw(im), stroke, (8, 10, 30, 255), col + (255,))
    return im


def tx(cv, txt, size, col, cx, cy, t, t0, style='pop', glow=True, rot=0, stroke=0, hold=None, box=True):
    """animated text, t absolute, t0 absolute start"""
    r = t - t0
    if r < 0: return
    if has_ta(txt):
        # Tamil clusters must not be split per character; keep headings inside the frame
        if style in ('letters', 'type'): style = 'pop'
        size = int(size * 0.9); wd = sum(f_.getlength(t_) for t_, f_ in _runs(txt, size))
        if wd > 1560: size = int(size * 1560 / wd)
    im = text_img(txt, size, col, glow, stroke)
    w, h = im.width, im.height
    if style == 'pop':
        s = eout_back(r / 0.35); a = min(1, r / 0.12)
        place(cv, im, cx, cy, scale=max(0.01, s), rot=rot, alpha=a)
    elif style == 'slam':
        s = 1 + 1.6 * max(0, 1 - r / 0.18); a = min(1, r / 0.08)
        place(cv, im, cx, cy, scale=s, rot=rot, alpha=a)
    elif style in ('slide_l', 'slide_r', 'slide_up'):
        k = 1 - eout(r / 0.45)
        dx = {'slide_l': -700, 'slide_r': 700, 'slide_up': 0}[style] * k
        dy = 160 * k if style == 'slide_up' else 0
        place(cv, im, cx + dx, cy + dy, rot=rot, alpha=min(1, r / 0.2))
    elif style == 'wipe':
        k = ease(r / 0.6); ww = int(w * k)
        if ww > 1: paste(cv, im.crop((0, 0, ww, h)), cx - w / 2, cy - h / 2)
    elif style == 'type':
        n = len(txt); k = min(n, int(r * 22) + 1)
        sub = text_img(txt[:k], size, col, glow, stroke)
        paste(cv, sub, cx - w / 2 + (sub.width - w) * 0 + 0, cy - h / 2) if False else paste(cv, sub, cx - w / 2 + 0, cy - sub.height / 2)
    elif style == 'letters':
        f = fnt(size); x = cx - f.getlength(txt) / 2
        for i, ch in enumerate(txt):
            adv = f.getlength(ch)
            rr = (r - i * 0.06) / 0.3
            if rr > 0 and ch != ' ':
                ci = text_img(ch, size, col, glow, stroke)
                place(cv, ci, x + adv / 2, cy + 40 * (1 - eout(rr)), scale=max(0.05, eout_back(rr)), alpha=min(1, rr * 3))
            x += adv
    else:
        place(cv, im, cx, cy, rot=rot, alpha=min(1, r / 0.3))
    if box:
        if RECON and has_ta(txt):                              # the line height of the Tamil font holds much empty space: measure the letters
            _, y0, _, y1 = text_img(txt, size, col, False, 0).getbbox(); m = (h - text_img(txt, size, col, False, 0).height) / 2
            rec('text', cx - w / 2 + 30, cy - h / 2 + m + y0, cx + w / 2 - 30, cy - h / 2 + m + y1)
        else: rec('text', cx - w / 2 + 30, cy - h / 2 + 30, cx + w / 2 - 30, cy + h / 2 - 30)


@lru_cache(None)
def sticker_img(txt, size, fill, ink):
    if has_ta(txt):
        sz = int(size * 0.9); w = int(twidth(txt, size)) + 60; h = int(sz * 1.3) + 34
        im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((14, 14, w + 14, h + 14), 22, fill=(0, 0, 0, 120)); d.rounded_rectangle((8, 8, w + 6, h + 6), 22, fill=fill + (255,), outline=WH, width=4)
        draw_mid(d, (8 + w / 2, 8 + h / 2 - sz * 0.03), txt, sz, ink + (255,)); return im
    f = fnt(size); bb = f.getbbox(txt)
    w = bb[2] - bb[0] + 60; h = bb[3] - bb[1] + 44
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 14, w + 14, h + 14), 22, fill=(0, 0, 0, 120))
    d.rounded_rectangle((8, 8, w + 6, h + 6), 22, fill=fill + (255,), outline=WH, width=4)
    d.text((8 + 30 - bb[0], 8 + 22 - bb[1]), txt, font=f, fill=ink + (255,))
    return im


def sticker(cv, txt, size, fill, ink, cx, cy, t, t0, rot=-4, style='pop'):
    r = t - t0
    if r < 0: return
    im = sticker_img(txt, size, fill, ink)
    bob = 6 * math.sin(t * 2.2 + cx)
    s = eout_back(r / 0.35)
    w, h = place(cv, im, cx, cy + bob, scale=max(0.01, s), rot=rot + 1.5 * math.sin(t * 1.7))
    rec('text', cx - im.width / 2 + 10, cy - im.height / 2 + 10, cx + im.width / 2 - 10, cy + im.height / 2 - 10)


# ------------------------------------------------------------------ pictures
TILES = {}


def tile(k):
    if k not in TILES:
        im = Image.open(f'/home/claude/work/engine/tiles2/{k}_master.png').convert('RGB')
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.0, 60, 3))
        TILES[k] = im
    return TILES[k]


FOCUS = {'a01': (.5, .6), 'a02': (.5, .5), 'a03': (.5, .45), 'a04': (.5, .4), 'a05': (.5, .5), 'a06': (.5, .45),
         'a07': (.55, .55), 'a08': (.5, .5), 'a09': (.5, .45), 'a10': (.5, .55)}


def inner(k, w, h, s, pan, focus=None):
    """picture scaled by s inside w x h window, aimed at focus point (focus=(fx, fy) overrides the default: used for
    'second shot' details of the same picture), slow pan"""
    im = tile(k); iw, ih = im.size
    sc = max(w / iw, h / ih)
    cw = w / s / sc; ch = h / s / sc
    fx, fy = focus if focus else FOCUS.get(k, (.5, .5))
    cx = iw * fx + pan * iw * 0.04; cy = ih * fy
    x0 = min(max(cx - cw / 2, 0), iw - cw); y0 = min(max(cy - ch / 2, 0), ih - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((int(w), int(h)), Image.BILINEAR).convert('RGBA')


@lru_cache(None)
def rmask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m


@lru_cache(None)
def glow_rect(w, h, col, r=26):
    g = Image.new('RGBA', (w + 160, h + 160), (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle((80, 80, w + 80, h + 80), r, outline=col + (255,), width=14)
    return g.filter(ImageFilter.GaussianBlur(22))


@lru_cache(None)
def shadow(w, h):
    g = Image.new('RGBA', (w + 120, h + 120), (0, 0, 0, 0))
    ImageDraw.Draw(g).rectangle((60, 70, w + 60, h + 70), fill=(0, 0, 0, 150))
    return g.filter(ImageFilter.GaussianBlur(26))


_FO = {}


def _full_overlay(style):
    """dark overlay for a full-bleed picture: top band (heading) + edge vignette; full_l / full_r add a side shadow"""
    if style in _FO: return _FO[style]
    ys = np.linspace(0, 1, H)[:, None]; xs = np.linspace(0, 1, W)[None, :]
    a = 0.55 * np.clip(1 - ys / 0.34, 0, 1) ** 1.5                       # top band
    a = a + 0.30 * np.clip((np.abs(xs - 0.5) * 2) ** 3 + (np.abs(ys - 0.5) * 2) ** 3, 0, 1)   # vignette
    if style == 'full_l': a = a + 0.62 * np.clip(1 - xs / 0.62, 0, 1) ** 1.2 + 0 * ys
    if style == 'full_r': a = a + 0.62 * np.clip((xs - 0.38) / 0.62, 0, 1) ** 1.2 + 0 * ys
    if style == 'full_n':       # NEWS: no top band; a dark lower-third bar (y 800-1000) with a yellow accent on its left edge
        a = 0.30 * np.clip((np.abs(xs - 0.5) * 2) ** 3 + (np.abs(ys - 0.5) * 2) ** 3, 0, 1) + 0 * ys + 0 * xs
    a = np.clip(a, 0, 0.88)
    o = np.zeros((H, W, 4), np.uint8); o[..., 3] = (a * 255).astype(np.uint8); o[..., :3] = (6, 8, 22)
    if style == 'full_n':
        o[800:1000, :, :3] = (10, 12, 40); o[800:1000, :, 3] = 232
        o[800:1000, 0:28, :3] = (255, 214, 0); o[800:1000, 0:28, 3] = 255
    _FO[style] = Image.fromarray(o, 'RGBA'); return _FO[style]


def build_frame(k, style, ph, s, pan, ar=None, focus=None):
    """returns RGBA frame of the picture (portrait height ph) in the given style; inner zoom s (1 = none)"""
    tw, th = tile(k).size
    pw = int(ph * ar) if ar else int(ph * tw / th)
    if style in ('full', 'full_l', 'full_r', 'full_n'):
        # NEW placement (2026-12-20): full-bleed picture 1920x1080 with a dark top band for the heading; full_l / full_r add
        # a side shadow so text / presenter on that side stay readable
        pic = inner(k, W, H, s, pan, focus)
        ov = _full_overlay(style)
        pic.alpha_composite(ov); return pic
    if style == 'neon' or style == 'neon_m':
        col = CY if style == 'neon' else MG
        pic = inner(k, pw, ph, s, pan, focus)
        out = Image.new('RGBA', (pw + 28, ph + 28), (0, 0, 0, 0))
        gl = glow_rect(pw + 20, ph + 20, col)
        base = Image.new('RGBA', (pw + 28 + 160, ph + 28 + 160), (0, 0, 0, 0)); base.alpha_composite(gl, (-66, -66 + 0) if False else (0, 0))
        out = Image.new('RGBA', (pw + 188, ph + 188), (0, 0, 0, 0)); out.alpha_composite(gl, (0, 0))
        d = ImageDraw.Draw(out)
        d.rounded_rectangle((80, 80, pw + 100, ph + 100), 26, outline=col + (255,), width=8)
        out.paste(pic, (90, 90), rmask(pw, ph, 18))
        return out
    if style == 'tv':
        pic = inner(k, pw, ph, s, pan, focus)
        sc = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(sc)
        for y in range(0, ph, 5): d.line((0, y, pw, y), fill=(0, 0, 0, 38))
        pic.alpha_composite(sc)
        pad = 26
        out = Image.new('RGBA', (pw + pad * 2 + 20, ph + pad * 2 + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
        d.rounded_rectangle((10, 10, pw + pad * 2 + 10, ph + pad * 2 + 10), 34, fill=(24, 26, 40, 255), outline=(90, 100, 130, 255), width=5)
        out.paste(pic, (10 + pad, 10 + pad), rmask(pw, ph, 14))
        d.ellipse((pw // 2 - 8 + pad, ph + pad * 2 + 30, pw // 2 + 8 + pad, ph + pad * 2 + 46), fill=RD + (255,))
        d.rectangle((pw // 2 - 90 + pad, ph + pad * 2 + 52, pw // 2 + 90 + pad, ph + pad * 2 + 62), fill=(60, 66, 90, 255))
        return out
    if style == 'card':
        pic = inner(k, pw, ph, 1.0, 0, focus)
        out = Image.new('RGBA', (pw + 40 + 120, ph + 40 + 120), (0, 0, 0, 0)); out.alpha_composite(shadow(pw + 40, ph + 40), (0, 0))
        d = ImageDraw.Draw(out); d.rounded_rectangle((60, 60, pw + 100, ph + 100), 16, fill=(255, 255, 255, 255))
        out.paste(pic, (80, 80)); return out
    if style == 'film':
        pic = inner(k, pw, ph, s, pan, focus)
        pad = 54
        out = Image.new('RGBA', (pw + pad * 2, ph), (14, 14, 20, 255)); d = ImageDraw.Draw(out)
        for y in range(10, ph, 46):
            d.rounded_rectangle((12, y, 38, y + 26), 6, fill=(235, 235, 240, 255)); d.rounded_rectangle((pw + pad * 2 - 38, y, pw + pad * 2 - 12, y + 26), 6, fill=(235, 235, 240, 255))
        out.paste(pic, (pad, 0)); return out
    if style in ('polaroid', 'sticky'):
        pic = inner(k, pw, ph, 1.0, 0, focus)
        bw = 22; bh = 90
        col = (250, 250, 246, 255) if style == 'polaroid' else (255, 224, 90, 255)
        out = Image.new('RGBA', (pw + bw * 2 + 120, ph + bw + bh + 120), (0, 0, 0, 0))
        out.alpha_composite(shadow(pw + bw * 2, ph + bw + bh), (0, 0))
        d = ImageDraw.Draw(out); d.rectangle((60, 60, pw + bw * 2 + 60, ph + bw + bh + 60), fill=col)
        out.paste(pic, (60 + bw, 60 + bw))
        tp = Image.new('RGBA', (170, 54), (255, 240, 150, 200)); tp = tp.rotate(-4, expand=True)
        out.alpha_composite(tp, (out.width // 2 - 85, 28)); return out
    if style == 'phone':
        pic = inner(k, pw, ph, s, pan, focus)
        pad = 26
        out = Image.new('RGBA', (pw + pad * 2 + 20, ph + pad * 2 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
        d.rounded_rectangle((10, 10, pw + pad * 2 + 10, ph + pad * 2 + 10), 58, fill=(12, 12, 18, 255), outline=(110, 120, 150, 255), width=5)
        out.paste(pic, (10 + pad, 10 + pad), rmask(pw, ph, 40))
        d.rounded_rectangle((pw // 2 - 50 + pad, 10 + pad + 10, pw // 2 + 50 + pad, 10 + pad + 32), 11, fill=(12, 12, 18, 255))
        # reel UI (heart, comment)
        hx = pw + pad - 6; hy = ph // 2 + 60
        d.ellipse((hx - 46, hy - 24, hx - 12, hy + 10), fill=MG + (255,)); d.ellipse((hx - 18, hy - 24, hx + 16, hy + 10), fill=MG + (255,))
        d.polygon([(hx - 48, hy - 2), (hx + 18, hy - 2), (hx - 15, hy + 36)], fill=MG + (255,))
        d.ellipse((hx - 42, hy + 66, hx + 6, hy + 110), fill=WH + (255,))
        return out
    if style == 'circle':
        dm = pw
        pic = inner(k, dm, dm, max(s, 1.0) * 1.0, pan, focus)
        out = Image.new('RGBA', (dm + 60, dm + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
        gl = Image.new('RGBA', (dm + 60, dm + 60), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((10, 10, dm + 50, dm + 50), outline=MG + (255,), width=16)
        out.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10)))
        m = Image.new('L', (dm, dm), 0); ImageDraw.Draw(m).ellipse((0, 0, dm - 1, dm - 1), fill=255)
        out.paste(pic, (30, 30), m); ImageDraw.Draw(out).ellipse((22, 22, dm + 38, dm + 38), outline=WH + (255,), width=8)
        return out
    if style == 'panel':
        pic = inner(k, pw, ph, s, pan, focus)
        out = Image.new('RGBA', (pw + 70, ph + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
        d.rectangle((26, 26, pw + 60, ph + 60), fill=YL + (255,))
        for yy in range(30, ph + 60, 14):
            for xx in range(30 + (yy // 14 % 2) * 7, pw + 60, 14): d.ellipse((xx, yy, xx + 4, yy + 4), fill=(255, 140, 0, 255))
        d.rectangle((4, 4, pw + 36, ph + 36), fill=(0, 0, 0, 255))
        out.paste(pic, (12, 12)); return out
    raise ValueError(style)


def draw_pic(cv, p, t, outgoing=False):
    """p: dict(tile, t0, t1, style, cx, cy, h, zoom('in'|'out'), enter, rot)"""
    r = t - p['t0']
    if r < 0: return
    dur = p['t1'] - p['t0']
    q = ease(min(1, r / dur))
    zseed = _pic_seed(p['tile'])
    zrange = 0.0 if zseed < 0.30 else (0.08 if zseed < 0.53 else 0.10)  # 30% of pictures: NO zoom (stay at 100%); about 23% zoom 8%, about 47% zoom 10% (in 100-110, out 110-100)
    z = 1.0 + zrange * (q if p['zoom'] == 'in' else 1 - q)
    inner_styles = ('neon', 'neon_m', 'tv', 'film', 'phone', 'circle', 'panel', 'full', 'full_l', 'full_r', 'full_n')
    full = p['style'] in ('full', 'full_l', 'full_r', 'full_n')
    if full:   # full-bleed: same slow move (max 10%), never floats or rotates
        z = 1.0 + (0.0 if zrange == 0.0 else 0.10) * (q if p['zoom'] == 'in' else 1 - q)
    if p['style'] in inner_styles:
        fr = build_frame(p['tile'], p['style'], p['h'], z, (q - 0.5) * p.get('gain', 1.0), p.get('ar'), p.get('focus'))
        cs = 1.0
    else:
        fr = build_frame(p['tile'], p['style'], p['h'], 1.0, 0, p.get('ar'), p.get('focus'))
        cs = z / 1.09
    # idle motion: some pictures hold still, some drift gently, each at its own pace -
    # using r (time since THIS picture appeared) so it never carries a global, in-sync wobble
    seed = _pic_seed(p['tile'])
    still = seed < 0.4 or full                          # ~40% of pictures (and every full-bleed one): no float/rotate at all
    rot_amp = 0.0 if still else (0.5 + 1.3 * seed)       # 0.5-1.8 deg, varies per picture
    flo_amp = 0.0 if still else (3 + 8 * seed)           # 3-11 px, varies per picture
    rot_freq = 0.45 + 0.5 * seed
    flo_freq = 0.6 + 0.5 * (1 - seed)
    # entrance
    e = p['enter']; er = min(1, r / 0.55)
    dx = dy = 0; sc = 1.0; al = 1.0; xs = 1.0; rot = p.get('rot', 0) + rot_amp * math.sin(r * rot_freq)
    if e == 'slide_r': dx = 900 * (1 - eout(er))
    elif e == 'slide_l': dx = -900 * (1 - eout(er))
    elif e == 'slide_up': dy = 800 * (1 - eout(er))
    elif e == 'slide_down': dy = -800 * (1 - eout(er))
    elif e == 'pop': sc = max(0.02, eout_back(er))
    elif e == 'drop': dy = -700 * (1 - eout(min(1, er * 1.1))) + (-40 * math.sin(max(0, er - 0.7) * 10) * (1 - er) if er > 0.7 else 0)
    elif e == 'flip': xs = max(0.03, abs(math.cos((1 - eout(er)) * math.pi / 2)))
    elif e == 'tape_slap': sc = 1.6 - 0.6 * eout_back(er, 3.0); al = min(1, er * 4); rot += 8 * (1 - er)
    elif e == 'spin_pop': sc = max(0.02, eout_back(er)); rot += 360 * (1 - eout(er)) * 0.5
    elif e == 'iris': al = min(1, er * 3); sc = 0.6 + 0.4 * eout(er)
    elif e == 'fade': al = er
    elif e == 'kb': pass   # no entrance, just the slow move
    if not outgoing and t > p['t1'] - 0.25:      # exit: shrink + fade
        k = min(1, (t - (p['t1'] - 0.25)) / 0.25); sc *= 1 - (0.0 if full else 0.08) * k; al *= 1 - 0.7 * k
    flo = flo_amp * math.sin(r * flo_freq + p['cx'])
    iw, ih = place(cv, fr, p['cx'] + dx, p['cy'] + dy + flo, scale=sc * cs, rot=rot, alpha=al, xs=xs)
    if full: return   # a full-bleed picture is the background: not a layout rectangle
    rec('pic', p['cx'] - fr.width * cs / 2 + 40, p['cy'] - fr.height * cs / 2 + 40, p['cx'] + fr.width * cs / 2 - 40, p['cy'] + fr.height * cs / 2 - 40)


# ------------------------------------------------------------------ host
def draw_host(cv, h, t, fr, t0, outgoing=False):
    """h: dict(x, scale, top (y of sprite top) or bottom, poses=[(t_rel, pose)], expr, enter)"""
    r = t - t0
    pose = h['poses'][0][1]
    last = 0.0
    for tr, pn in h['poses']:
        if r >= tr: pose = pn; last = tr
    pr = r - last
    expr = h.get('expr', 'neutral')
    happy = expr in ('happy', 'surprised')
    img, (gcx, gcy, gw) = host_img(pose, eye_frame(fr, expr), mouth_frame(fr, happy))
    s = h['scale'] * HSC
    pop = 1 + 0.045 * max(0, 1 - pr / 0.22) if last > 0 else 1
    breath = 1 + 0.006 * math.sin(t * 2.1)
    e = h.get('enter', 'slide')
    k = 1 if outgoing else eout(r / 0.5)
    ox = 0
    if e == 'slide': ox = (600 if h['x'] > W / 2 else -600) * (1 - k)
    sw = int(img.width * s * pop); sh = int(img.height * s * pop * breath)
    im = img.resize((sw, sh), Image.BILINEAR)
    x = h['x'] + ox - gcx * s * pop
    if 'top' in h: y = h['top']
    else: y = h['bottom'] - sh
    sway = 5 * math.sin(t * 1.1)
    paste(cv, im, x + sway, y)
    # contact shadow glow under the feet when visible
    rec('host', x + sway + gcx * s * pop - gw * s * 1.4, y + gcy * s * pop - gw * s * 1.2, x + sway + gcx * s * pop + gw * s * 1.4, y + sh * (0.62 if h['scale'] > 0.8 else 1.0))



def transition(a, b, kind, p):
    """a,b RGBA frames; p 0..1"""
    p = ease(p)
    if kind == 'fade': return Image.blend(a, b, p)
    if kind == 'cut': return b if p > 0.01 else a
    if kind in ('push_l', 'push_u'):
        o = Image.new('RGBA', (W, H))
        if kind == 'push_l':
            dx = int(W * p); o.paste(a, (-dx, 0)); o.paste(b, (W - dx, 0))
        else:
            dy = int(H * p); o.paste(a, (0, -dy)); o.paste(b, (0, H - dy))
        return o
    if kind in ('wipe', 'wipe_d'):
        o = a.copy()
        if kind == 'wipe':
            x = int(W * p); o.paste(b.crop((0, 0, x, H)), (0, 0)); ImageDraw.Draw(o).rectangle((x - 6, 0, x + 6, H), fill=CY + (255,))
        else:
            y = int(H * p); o.paste(b.crop((0, 0, W, y)), (0, 0)); ImageDraw.Draw(o).rectangle((0, y - 6, W, y + 6), fill=MG + (255,))
        return o
    if kind == 'flash':
        if p < 0.5:
            o = a.copy(); o.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * p * 2)))); return o
        o = b.copy(); o.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (1 - p) * 2)))); return o
    if kind == 'glitch':
        o = (a if p < 0.5 else b).copy()
        rnd = random.Random(int(p * 100))
        for _ in range(9):
            y = rnd.randint(0, H - 60); hh = rnd.randint(14, 80); dx = rnd.randint(-120, 120)
            strip = o.crop((0, y, W, y + hh)); o.paste(strip, (dx, y))
        r, g, bl, al = o.split(); r = ImageChops.offset(r, 14, 0); bl = ImageChops.offset(bl, -14, 0)
        return Image.merge('RGBA', (r, g, bl, al))
    if kind == 'zoom':
        s = 1 + 1.2 * p
        z = a.resize((int(W * s), int(H * s)), Image.BILINEAR).crop((int((W * s - W) / 2), int((H * s - H) / 2), int((W * s - W) / 2) + W, int((H * s - H) / 2) + H))
        return Image.blend(z, b, min(1, p * 1.4)) if p < 0.72 else b
    return b


