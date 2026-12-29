#!/usr/bin/env python3
"""Cinematic opening and cinematic scenes later in the video: still pictures become moving shots (depth camera, water, rain, steam, lamps, dust ...), big words and soft sounds.
Everything comes from ONE plan file made fresh from the script (how to write it: references/CINEMATIC_OPENING.md).
A plan with "start" is a scene in the middle of the video (references/CINEMATIC_SCENES.md): same times as the section's lines.json, 10 to 22 s.
   python tools/cine.py cut SHEET.png PREFIX pics/            cut a sheet at its white gaps -> pics/PREFIX1.png ... (row by row)
   python tools/cine.py prep pics/*.png                       sharpen + depth map for each picture (about 8 s each)
   python tools/cine.py check plan.json                       times, shot lengths, words, repeats: fix every FIX, read every LOOK
   python tools/cine.py end plan.json                         the exact second where the opening ends (the normal engine starts there)
   python tools/cine.py still plan.json [t1 t2 ...]           contact sheet stills.jpg (no times = start, middle and end of every shot)
   python tools/cine.py sound plan.json out.wav [--fx-only]   voice + soft sounds (or the sounds alone, to mix into the full audio)
   python tools/cine.py render plan.json out.mp4 [--jobs 2]   1920x1080, 24 fps, with the sound
   python tools/cine.py frames plan.json engine/clips/cine_NAME [--jobs 2]   a scene as a clip for plan.py (CINE_SC)"""
import base64, glob, json, math, os, re, subprocess, sys, tempfile
import numpy as np, cv2
cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.join(HERE, '..', 'kit2d'); ENG = os.path.join(HERE, '..', 'engine')
FPS, W, H = 24, 1920, 1080
COL = {'yellow': '#ffe100', 'white': '#ffffff', 'red': '#ff3b30', 'green': '#4be37a'}
MODEL = '/home/claude/models/depth.onnx'
URL = 'https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx'
FX = {'water', 'sway', 'rain', 'lamp', 'fog', 'flare', 'blink', 'flash', 'shake', 'dim', 'rays', 'bubbles', 'dust', 'fire', 'warmin'}
SND = {'sea', 'under', 'rain', 'wind', 'roar', 'low', 'crowd', 'hum', 'night'}
HIT = {'thunder', 'hit', 'whoosh', 'click', 'chuff', 'horn', 'tone', 'coin', 'heart'}


# ---------- plan ----------
class Plan:
    def __init__(s, path):
        s.dir = os.path.dirname(os.path.abspath(path)); s.p = json.load(open(path, encoding='utf-8'))
        s.lines = json.load(open(s.f(s.p['align']), encoding='utf-8'))['lines'] if s.p.get('align') else []
        s.end = round(s.t(s.p['end']) * FPS) / FPS; s.scene = 'start' in s.p; s.start = round(s.t(s.p['start']) * FPS) / FPS if s.scene else 0.0; s.shots = s.p['shots']
        for q in s.shots: q['t'] = s.t(q['t'])
        if s.scene and abs(s.shots[0]['t'] - s.start) <= .05: s.shots[0]['t'] = s.start           # the start is rounded to a frame
        for i, q in enumerate(s.shots): q['t1'] = s.shots[i + 1]['t'] if i + 1 < len(s.shots) else s.end
        s.texts = s.p.get('texts', [])
        for q in s.texts: q['t'] = [s.t(v) for v in q['t']]

    def f(s, n): return n if os.path.isabs(n) else os.path.join(s.dir, n)

    def t(s, v):
        """seconds, or a place in the script: "L4" = start of line 4 (from 0), "L4w2" = its word 2, "L4e" = its end, each with +0.3 / -0.1"""
        if isinstance(v, (int, float)): return float(v)
        m = re.fullmatch(r'L(\d+)(?:w(\d+)|(e))?([+-][\d.]+)?', v.strip())
        if not m: raise SystemExit(f'time not understood: {v}')
        l = s.lines[int(m[1])]; b = l['words'][int(m[2])]['t0'] if m[2] else l['t1'] if m[3] else l['t0']
        return b + float(m[4] or 0)


# ---------- pictures ----------
def runs(m, least):
    o, s = [], None
    for i, v in enumerate(list(m) + [False]):
        if v and s is None: s = i
        if not v and s is not None:
            if i - s > least: o.append((s, i))
            s = None
    return o


def cut(sheet, pre, out):
    os.makedirs(out, exist_ok=True); im = cv2.imread(sheet); w = im.min(2) > 230; h0, w0 = w.shape
    row = w.mean(1) > .97; cells = []
    for y0, y1 in runs(~row, h0 * .06):
        cells += [(y0, y1, a, b) for a, b in runs(~(w[y0:y1].mean(0) > .97), w0 * .1)]
    for i, (y0, y1, a, b) in enumerate(cells, 1):
        c = im[y0 + 3:y1 - 3, a + 3:b - 3]; cv2.imwrite(os.path.join(out, f'{pre}{i}.png'), c); print(f'{pre}{i}: {c.shape[1]}x{c.shape[0]} ({c.shape[1] / c.shape[0]:.2f}:1)')
    print(len(cells), 'pictures: compare with the number in the prompt and look at each one')


def prep(files):
    import onnxruntime as ort
    from PIL import Image
    if not os.path.exists(MODEL) or os.path.getsize(MODEL) < 9e6: subprocess.run(['curl', '-fsSL', '-o', MODEL, URL], check=True)
    argv, sys.argv = sys.argv, ['upscale.py']; sys.path.insert(0, HERE); import upscale; sys.argv = argv
    D = ort.InferenceSession(MODEL, providers=['CPUExecutionProvider']); nm = D.get_inputs()[0].name
    for f in files:
        if f.endswith('_u.png'): continue
        b = f[:-4]; im = Image.open(f).convert('RGB')
        if im.width < 2600: im = upscale.up(im)
        if im.width > 3400: im = im.resize((3400, round(im.height * 3400 / im.width)), Image.LANCZOS)
        im.save(b + '_u.png'); a = np.asarray(im); h, w = a.shape[:2]
        dh = 406 if w / h > 2.2 else 518; dw = round(w / h * dh / 14) * 14
        x = cv2.resize(a, (dw, dh), interpolation=cv2.INTER_AREA) / 255.; x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype('f')
        d = D.run(None, {nm: x})[0].squeeze().astype('f'); d = (d - d.min()) / (d.max() - d.min() + 1e-6)
        np.save(b + '_d.npy', cv2.GaussianBlur(cv2.dilate(d, np.ones((5, 5))), (0, 0), 2.5)); print(os.path.basename(b), f'{w}x{h}', flush=True)


# ---------- words ----------
def words(P):
    from playwright.sync_api import sync_playwright
    b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode(); out = []
    css = f'''<style>@font-face{{font-family:A;font-weight:800;size-adjust:92%;src:url(data:font/ttf;base64,{b64(os.path.join(KIT, "poppins-bold.ttf"))})}}
@font-face{{font-family:T;font-weight:800;src:url(data:font/ttf;base64,{b64(os.path.join(ENG, "tamil.ttf"))})}}body{{margin:0;background:transparent}}</style>'''
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome')); g = b.new_page(viewport=dict(width=2400, height=700))
        for q in P.texts:
            z = q.get('size', 120); base = f'position:absolute;left:50px;top:40px;white-space:nowrap;font:800 {z}px T,A;line-height:1.35;padding:20px 30px'
            c = COL.get(q.get('col', 'white'), q.get('col'))
            g.set_content(css + f'<div style="{base};color:#0a0a12;-webkit-text-stroke:{max(8, z * .15)}px #0a0a12;text-shadow:0 8px 22px #000c">{q["s"]}</div><div id=a style="{base};color:{c};-webkit-text-stroke:{z * .018}px currentColor">{q["s"]}</div>')
            g.evaluate('document.fonts.ready'); g.wait_for_timeout(120)
            out.append(cv2.imdecode(np.frombuffer(g.locator('#a').screenshot(omit_background=True), 'u1'), -1).astype('f'))
        b.close()
    return out


# ---------- picture motion ----------
gx, gy = np.meshgrid(np.arange(W, dtype='f'), np.arange(H, dtype='f')); U, V = (gx - W / 2) / H, (gy - H / 2) / H
VIG = 1 - .34 * np.clip(U * U * .8 + V * V * 1.5, 0, 1)
_r = np.random.RandomState(4)
N = sum(cv2.resize(_r.rand(k, k).astype('f'), (1024, 1024), interpolation=cv2.INTER_CUBIC) * w for k, w in ((6, .5), (13, .3), (30, .2)))
N = np.clip((N - N.mean()) * 2.6 + .5, 0, 1); N = cv2.resize(np.block([[N, N[:, ::-1]], [N[::-1], N[::-1, ::-1]]]), (1024, 1024)).astype('f')


def _streaks(n, L, th):
    a = np.zeros((1400, 2300), 'u1')
    for _ in range(n):
        x, y, l = _r.randint(0, 2300), _r.randint(-60, 1400), L * _r.uniform(.6, 1.3)
        cv2.line(a, (x, y), (int(x - .16 * l), int(y + l)), int(_r.uniform(50, 150)), th, cv2.LINE_AA)
    return cv2.GaussianBlur(a, (0, 0), .7).astype('f')


RAIN = None
_C = {}
st = lambda a, b, v: np.clip((v - a) / (b - a), 0, 1)
A3 = lambda c: np.array(c, 'f')


def load(P, n):
    if n not in _C:
        _C.clear(); im = cv2.imread(P.f(f'pics/{n}_u.png'))
        if im is None: raise SystemExit(f'pics/{n}_u.png is missing: run prep')
        h, w = im.shape[:2]; f = im.astype('f'); warm = np.clip((f[:, :, 2] - 205) / 40, 0, 1) * np.clip((f[:, :, 2] - f[:, :, 0] - 60) / 60, 0, 1)
        glow = cv2.resize(cv2.GaussianBlur(cv2.resize(warm, (w // 4, h // 4)), (0, 0), 16), (w, h))
        _C[n] = im, cv2.resize(np.load(P.f(f'pics/{n}_d.npy')), (w, h)), glow
    return _C[n]


def cam(K, f):
    for a, b in zip(K, K[1:]):
        if f <= b[0]:
            q = (f - a[0]) / (b[0] - a[0]); q = q * q * (3 - 2 * q) if len(K) > 2 else q
            return [a[i] + (b[i] - a[i]) * q for i in (1, 2, 3)]
    return K[-1][1:]


def region(q, x, y, d):
    """soft mask of an effect: box [x0,y0,x1,y1] in picture fractions with a soft edge, minus holes, optional nearest depth"""
    b = q.get('box', [-1, -1, 2, 2]); s = q.get('soft', .05); m = st(b[0], b[0] + s, x) * (1 - st(b[2] - s, b[2], x)) * st(b[1], b[1] + s, y) * (1 - st(b[3] - s, b[3], y))
    for h in q.get('holes', []): m = m * (1 - st(h[0] - .02, h[0] + .02, x) * (1 - st(h[2] - .02, h[2] + .02, x)) * st(h[1] - .02, h[1] + .02, y) * (1 - st(h[3] - .02, h[3] + .02, y)))
    if 'path' in q:                       # dry strip that widens to the bottom: [centre x, start y, half width at start, growth]
        c, y0, a, g = q['path']; m = m * st(0, .06, np.abs(x - c) - a - g * np.clip(y - y0, 0, 1))
    if 'far' in q: m = m * (1 - st(q['far'] - .1, q['far'] + .1, d))
    return m


def fog(o, t, cx, cy, rx, ry, g, vx, vy, col):
    m = np.exp(-((gx - cx) / rx) ** 2 - ((gy - cy) / ry) ** 2)
    n = cv2.remap(N, ((gx * .45 - vx * t) % 1023).astype('f'), ((gy * .45 - vy * t) % 1023).astype('f'), cv2.INTER_LINEAR)
    a = (m * np.clip(n * 1.5 - .35, 0, 1) * g)[..., None]; o *= 1 - a; o += a * A3(col)


def frame(P, TX, t):
    global RAIN
    q = [s for s in P.shots if s['t'] <= t + 1e-6][-1]; f = (t - q['t']) / (q['t1'] - q['t']); im, D, G = load(P, q['pic']); h, w = im.shape[:2]
    cx, cy, vh = cam(q['cam'], f); fx = q.get('fx', []); px, py = q.get('par', [36, 0]); kz = q.get('zoom', .07)
    cx += .0016 * math.sin(t * 1.7); cy += .002 * math.sin(t * 2.1 + 1); sh = 0
    for e in fx:
        if e['k'] == 'shake' and P.t(e['t'][0]) <= t < P.t(e['t'][1]): sh = e.get('a', 8) * min(1, (t - P.t(e['t'][0])) / .3)
    vh = min(vh, .985, .985 * w / h * H / W); vw = vh * h * W / H
    cxp = float(np.clip(cx * w, vw / 2 + 2, w - vw / 2 - 2)); cyp = float(np.clip(cy * h, vh * h / 2 + 1, h - vh * h / 2 - 1))
    x0 = cxp + U * vh * h + sh * math.sin(t * 47) * .6; y0 = cyp + V * vh * h + sh * math.sin(t * 39 + 2) * .6
    p, z = (f - .5) * 2 * h / 1080, f - .5; x, y = x0, y0
    for _ in range(2):
        d = cv2.remap(D, x.astype('f'), y.astype('f'), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - .4
        x = x0 + d * px * p * .5 - (x0 - cxp) * d * kz * z * 2; y = y0 + d * py * p * .5 - (y0 - cyp) * d * kz * z * 2
    fxn, fyn = x / w, y / h
    for e in fx:
        if e['k'] == 'water':
            m = region(e, fxn, fyn, d + .4); a, k1, k2, s = e.get('a', 6), e.get('wave', .012), e.get('wave', .012) * 2.6, e.get('speed', 2.6)
            y = y + m * a * (np.sin(x * k1 + t * s) + .6 * np.sin(x * k1 * 2.3 - t * s * 1.4 + y * k2)) + m * e.get('rise', 0) * f; x = x + m * a * .5 * np.sin(y * k2 * 1.5 + t * s * .9)
        elif e['k'] == 'sway': x = x + region(e, fxn, fyn, d + .4) * e.get('a', 7) * np.sin(t * e.get('speed', 3) + y * .004)
    x, y = x.astype('f'), y.astype('f'); o = cv2.remap(im, x, y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101).astype('f')
    dim, lamp = 1, 0
    for e in fx:
        if e['k'] == 'dim': dim *= 1 - (1 - e.get('to', .6)) * float(st(P.t(e['t'][0]), P.t(e['t'][1]), t))
        if e['k'] == 'lamp': lamp = e.get('g', 1)
    fl = .5 + .5 * math.sin(t * 9) * math.sin(t * 5.3 + 1) + .15 * math.sin(t * 23)
    o = 255 * np.clip(o / 255, 0, 1) ** (1 / q.get('gain', 1.05)) * dim
    if lamp: o += cv2.remap(G, x, y, cv2.INTER_LINEAR)[..., None] * A3([40, 120, 190]) * (.12 + .30 * fl) * dim * lamp
    S = lambda a, b: ((a * w - cxp) / (vh * h) * H + W / 2, (b * h - cyp) / (vh * h) * H + H / 2); r_ = h / 1080 / vh * 1080 / h
    for e in fx:
        k, g = e['k'], e.get('g', .6)
        if k == 'rays':
            n = cv2.remap(N, ((gx * .5 + gy * .32 - t * 34) % 1023).astype('f'), ((gx * .02 + t * 12) % 1023).astype('f'), cv2.INTER_LINEAR)
            o += (region(e, fxn, fyn, d + .4) * np.clip(n - .45, 0, 1) * 130 * g)[..., None] * A3(e.get('col', [.75, 1, .85]))
        elif k in ('bubbles', 'dust', 'fire'):
            up = {'bubbles': 45, 'dust': 9, 'fire': 150}[k]; c = A3({'bubbles': [230, 235, 225], 'dust': [170, 225, 255], 'fire': [40, 140, 255]}[k]); m = region(e, fxn, fyn, d + .4)
            for j in range(e.get('n', 60)):
                r = np.random.RandomState(500 + j); bx = int((r.uniform(0, W) + 26 * math.sin(t * r.uniform(.4, 1.5) + j) + (t * 14 if k == 'dust' else 0)) % W); by = int((r.uniform(0, H) - t * up * r.uniform(.5, 1.6)) % H)
                if m[by, bx] > .5: a = g * (.5 + .5 * math.sin(t * 2 + j)) if k != 'bubbles' else g; cv2.circle(o, (bx, by), int(r.uniform(1, 4)), tuple(float(v) for v in o[by, bx] * (1 - a) + c * a), -1, cv2.LINE_AA)
        elif k == 'rain':
            if RAIN is None: RAIN = [_streaks(650, 34, 1), _streaks(200, 85, 2), _streaks(26, 210, 4)]
            for i, (r, v) in enumerate(zip(RAIN, (900, 1500, 2600))): o += (np.roll(np.roll(r, int(t * v) % 1400, 0), -(int(t * v * .16) % 2300), 1)[:H, :W] * g * (.55, .6, .45)[i])[..., None] * A3([1, .94, .88])
        elif k == 'fog':
            a, b = S(*e['at']); rx, ry = e.get('size', [500, 230]); vx, vy = e.get('v', [60, 25]); fog(o, t, a, b, rx, ry, g, vx, vy, e.get('col', [225, 225, 225]))
        elif k in ('flare', 'blink'):
            a, b = S(*e['at']); rr = np.sqrt((gx - a) ** 2 + (gy - b) ** 2); c = A3(e.get('col', [110, 190, 255] if k == 'flare' else [20, 20, 255]))
            o += ((np.exp(-rr / 150) * .55 + np.exp(-rr / 520) * .32) * (.85 + .15 * fl) * g * 1.6 if k == 'flare' else np.exp(-rr / 60) * (.35 + .5 * (math.sin(t * 7) > 0)))[..., None] * c
        elif k == 'flash':
            for v in e['t']:
                v = P.t(v)
                if v <= t < v + .35: a = (1 - (t - v) / .35) * g * (.25 if int((t - v) * 24) == 2 else 1); o = o * (1 + 1.1 * a) + a * 38
        elif k == 'warmin' and t < q['t'] + .5: a = 1 - (t - q['t']) / .5; o = o * (1 - a * .35) + a * A3([150, 215, 255]) * .55
    o *= VIG[..., None]
    for s, e in zip(TX, P.texts):
        a, b = e['t']
        if not a <= t < b: continue
        md = e.get('mode', 'pop'); u = min(1, (t - a) / .22); sc = 1 + .28 * (1 - u) ** 2 - .03 * math.sin(u * math.pi) if md in ('pop', 'strike') else 1
        al = 1 if md == 'hold' else min(1, (t - a) / .5) * .85 if md == 'fade' else min(1, (t - a) / .1); m = cv2.resize(s, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR) if sc != 1 else s; hh, ww = m.shape[:2]
        if md == 'strike' and t > P.t(e['strike']):
            m = m.copy(); v = min(1, (t - P.t(e['strike'])) / .18); cv2.line(m, (40, hh // 2 + 8), (int(40 + (ww - 80) * v), hh // 2 + 8), (40, 40, 255, 255), 20, cv2.LINE_AA)
        xx, yy = int(e['at'][0] - ww / 2), int(e['at'][1] - hh / 2); xa, ya, xb, yb = max(0, xx), max(0, yy), min(W, xx + ww), min(H, yy + hh); m = m[ya - yy:yb - yy, xa - xx:xb - xx]
        k = m[..., 3:] / 255 * al; o[ya:yb, xa:xb] = o[ya:yb, xa:xb] * (1 - k) + m[..., :3] * k
    return np.clip(o, 0, 255).astype('u1')


# ---------- checks ----------
def check(P, TX=None):
    bad = 0
    def say(k, m):
        nonlocal bad; bad += k == 'FIX'; print(k, m)
    n = [q['pic'] for q in P.shots]; dark = []; L = [q['t1'] - q['t'] for q in P.shots]
    D_ = P.end - P.start; print(f'{len(L)} shots in {D_:.1f} s, {D_ / len(L):.1f} s each on average, {len(set(n))} pictures')
    if abs(P.shots[0]['t'] - P.start) > .05: say('FIX', f'the first shot must start at {P.start:.2f}')
    if P.scene:
        if not 8 <= D_ <= 25: say('FIX', f'{D_:.0f} s: a cinematic scene is 10 to 22 s')
        elif not 10 <= D_ <= 22: say('LOOK', f'{D_:.0f} s: 10 to 22 s is the rule')
    elif P.end > 62: say('FIX', f'{P.end:.0f} s: the cinematic opening is 40 to 45 s, 60 at most')
    elif P.end > 48.5: say('LOOK', f'{P.end:.0f} s: 40 to 45 s is the rule, longer only when the story needs it')
    for q, l in zip(P.shots, L):
        if l < .8: say('FIX', f'{q["pic"]} at {q["t"]:.1f}: only {l:.1f} s')
        if l > 5: say('FIX', f'{q["pic"]} at {q["t"]:.1f}: {l:.1f} s is too long, cut it in 2 shots or move the camera to another part')
        if len(q['cam']) < 2: say('FIX', f'{q["pic"]}: the camera needs a start and an end')
        if not os.path.exists(P.f(f'pics/{q["pic"]}_u.png')): say('FIX', f'pics/{q["pic"]}: run prep'); continue
        for e in q.get('fx', []):
            if e['k'] not in FX: say('FIX', f'unknown effect {e["k"]}')
        if not q.get('fx'): say('LOOK', f'{q["pic"]} at {q["t"]:.1f}: only the camera moves, is there really nothing that can move?')
        dark.append(load(P, q['pic'])[0].mean() < 62)
    r = 0
    for q, k in zip(P.shots, dark):
        r = r + q['t1'] - q['t'] if k else 0
        if r > 15: say('LOOK', f'dark pictures for {r:.0f} s until {q["t1"]:.0f} s: put a bright or warm shot in between'); r = 0
    for a in {a for a in n if n.count(a) > 2}: say('FIX', f'{a} is used {n.count(a)} times (2 at most)')
    for q in P.texts:
        a, b = q['t']; k = len(re.sub('<[^>]+>', '', q['s']).split())
        if b - a < .8 and q.get('mode') != 'hold' and not any(x is not q and x['s'] == q['s'] and abs(x['t'][0] - b) < .05 for x in P.texts): say('FIX', f'"{q["s"]}" is on screen only {b - a:.1f} s')
        if k > 4: say('FIX', f'"{q["s"]}": {k} words, 4 at most')
        if q.get('size', 120) < 38: say('FIX', f'"{q["s"]}": under 38 px')
        if a < P.start + .8: say('LOOK', f'"{q["s"]}" at {a:.1f} s: let the picture speak first')
    TX = TX or words(P)
    for s, q in zip(TX, P.texts):
        h, w = s.shape[:2]; x, y = q['at']
        if x - w / 2 < -20 or x + w / 2 > W + 20 or y - h / 2 < -20 or y + h / 2 > H - 25: say('FIX', f'"{q["s"]}" leaves the frame: {w}x{h} at {x},{y}')
    for q in P.p.get('sounds', []):
        if q['k'] not in SND | HIT: say('FIX', f'unknown sound {q["k"]}')
    for q in P.p.get('music', []):
        if not P.scene and P.t(q['t'][0]) < 10: say('FIX', 'no music in the first 10 s')
    print('0 problems' if not bad else f'{bad} to fix'); return bad


# ---------- sound ----------
def sound(P, out, only=False):
    import soundfile as sf
    from scipy.signal import butter, sosfilt, resample_poly
    sr = 48000; L = int((P.end - P.start) * sr); r0 = sf.info(P.f(P.p['voice'])).samplerate; v, _ = sf.read(P.f(P.p['voice']), start=int(P.start * r0), stop=int(P.end * r0) + 1); v = v if v.ndim == 1 else v.mean(1); v = resample_poly(v, sr, r0); v = np.pad(v, (0, max(0, L - len(v))))[:L]
    t = P.start + np.arange(L) / sr; r = np.random.RandomState(1); n, n2 = r.randn(L), r.randn(L); B = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x); nm = lambda x: x / np.sqrt((x ** 2).mean())
    bed = dict(sea=lambda: nm(B(n2, 250, 2600)) * (.65 + .35 * np.sin(t * 1.15)), under=lambda: nm(B(n, 60, 420)) * (1 + .3 * np.sin(t * 2.2)), rain=lambda: nm(B(n, 2200, 9000)), wind=lambda: nm(B(n, 220, 900)) * (.6 + .4 * np.sin(t * .9)),
               roar=lambda: nm(B(n, 60, 900)), low=lambda: nm(B(n2, 35, 130)), crowd=lambda: nm(B(n, 300, 1500)) * (.6 + .25 * np.sin(t * 7.1) * np.sin(t * 2.3)), hum=lambda: nm(np.sin(2 * np.pi * 50 * t) + .5 * np.sin(2 * np.pi * 100 * t) + .15 * n),
               night=lambda: nm(np.sin(2 * np.pi * 4100 * t) * (np.sin(2 * np.pi * 14 * t) > .2) * (np.sin(2 * np.pi * .9 * t) > 0)))
    m = np.zeros(L); made = {}
    def hit(a, d, x): return x * np.where(t >= a, np.exp(-np.clip(t - a, 0, 20) / d), 0) * np.clip((t - a) / .008, 0, 1)
    for q in P.p.get('sounds', []):
        k, g = q['k'], q['g']
        if k in SND:
            a, b = (P.t(z) for z in q['t']); g1 = q.get('g1', g); u = min(.4, (b - a) / 3)
            if k not in made: made[k] = bed[k]()
            m += made[k] * np.interp(t, [a, a + u, b - u, b], [0, g, g1, 0], 0, 0); continue
        for a in (q['t'] if isinstance(q['t'], list) else [q['t']]):
            a = P.t(a); z = np.clip(t - a, 0, 9)
            if k == 'whoosh': m += g * nm(B(n, 150, 1800)) * np.interp(t, [a - .4, a, a + .4], [0, 1, 0], 0, 0)
            elif k == 'horn': m += g * np.clip((t - a) / .25, 0, 1) * np.clip((a + 2.2 - t) / .8, 0, 1) * (np.sin(2 * np.pi * 147 * t) + .6 * np.sin(2 * np.pi * 220 * t))
            elif k == 'tone': m += g * ((t > a) & (t < a + .8)) * np.sin(2 * np.pi * 400 * t)
            else: m += g * hit(a, *{'thunder': (.55, nm(B(n2, 30, 260))), 'hit': (.22, np.sin(2 * np.pi * (52 + 40 * np.exp(-z / .05)) * z) * 1.4), 'click': (.03, nm(B(n, 900, 5000))), 'chuff': (.11, nm(B(n, 300, 1600))),
                                    'coin': (.25, np.sin(2 * np.pi * 2637 * z) + .6 * np.sin(2 * np.pi * 3951 * z)), 'heart': (.12, np.sin(2 * np.pi * 48 * z) * 1.4)}[k])
    CH = dict(low=(73.4, 110, 146.8, 174.6, 220), empty=(87.3, 130.8, 174.6, 220, 261.6), warm=(98, 146.8, 196, 246.9, 293.7), tense=(65.4, 98, 130.8, 155.6, 185))
    for q in P.p.get('music', []):
        a, b = (P.t(z) for z in q['t']); c = CH[q['mood']]
        m += q.get('g', .17) * np.clip((t - a) / 1.5, 0, 1) * np.clip((b - t) / 1.5, 0, 1) * sum(np.sin(2 * np.pi * f * t + i) * (1 + .3 * np.sin(t * (.5 + .13 * i))) for i, f in enumerate(c)) / len(c)
    VR = np.sqrt((v[np.abs(v) > .01] ** 2).mean()); w = sr // 2; talk = [i for i in range(0, L - w, w) if np.sqrt((v[i:i + w] ** 2).mean()) > VR * .5]
    top = max([(np.sqrt((m[i:i + w] ** 2).mean()), P.start + i / sr) for i in talk] or [(0, 0)]); print(f'sounds under the voice: at most {top[0] * 100:.0f}% of it (at {top[1]:.1f} s)')
    if top[0] > .4: print('FIX: a sound is too loud while he speaks (40% at most)')
    o = m * VR if only else v + m * VR; o *= min(1, .97 / max(1e-6, np.abs(o).max()))
    if P.scene and only: o = np.concatenate([np.zeros(int(P.start * sr), 'f'), o.astype('f')])      # silence in front, so it can be mixed onto the section's audio at 0
    sf.write(out, o, sr)


def main():
    a = sys.argv[1:]
    if len(a) < 2: raise SystemExit(__doc__)
    if a[0] == 'cut': return cut(*a[1:4])
    if a[0] == 'prep': return prep([f for g in a[1:] for f in sorted(glob.glob(g))])
    P = Plan(a[1])
    if a[0] == 'check': sys.exit(1 if check(P) else 0)
    if a[0] == 'end': return print(f'{P.end:.4f}')
    if a[0] == 'sound': return sound(P, a[2], '--fx-only' in a)
    if a[0] == 'part':
        TX = words(P); i0, i1 = int(a[3]), int(a[4])
        if os.path.isdir(a[2]):
            for i in range(i0, i1): cv2.imwrite(f'{a[2]}/{i - round(P.start * FPS):04d}.jpg', frame(P, TX, i / FPS), [cv2.IMWRITE_JPEG_QUALITY, 93])
            return
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', a[2]], stdin=subprocess.PIPE)
        for i in range(i0, i1): p.stdin.write(frame(P, TX, i / FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    TX = words(P)
    if a[0] == 'still':
        T = [P.t(float(x) if re.fullmatch(r'[\d.]+', x) else x) for x in a[2:]] or [q['t'] + (q['t1'] - q['t']) * k for q in P.shots for k in (.04, .5, .96)]; I = []
        for t in sorted(T): i = cv2.resize(frame(P, TX, t), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(i, f'{t:.2f}', (8, 350), 0, .8, (0, 255, 0), 2); I.append(i)
        while len(I) % 3: I.append(I[0] * 0)
        for k in range(0, len(I), 18): f = P.f(f'stills{k // 18 + 1}.jpg'); cv2.imwrite(f, np.vstack([np.hstack(I[r:r + 3]) for r in range(k, min(k + 18, len(I)), 3)])); print(f)
        return
    if a[0] not in ('render', 'frames'): raise SystemExit(__doc__)
    if check(P, TX): raise SystemExit('NOT RENDERED: fix the plan first')
    J = int(a[a.index('--jobs') + 1]) if '--jobs' in a else max(1, os.cpu_count() or 1); F0 = round(P.start * FPS); F = round(P.end * FPS) - F0; cutp = [F0 + round(F * i / J) for i in range(J + 1)]
    if a[0] == 'frames':
        if not P.scene or not os.path.basename(a[2].rstrip('/')).startswith('cine_'): raise SystemExit('frames: the plan needs "start" and the folder name must begin with cine_')
        os.makedirs(a[2], exist_ok=True)
        for f in glob.glob(f'{a[2]}/*.jpg'): os.remove(f)
        ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'part', a[1], a[2], str(cutp[i]), str(cutp[i + 1])]) for i in range(J)]
        if any([p.wait() for p in ps]): raise SystemExit('a part failed')
        open(f'{a[2]}/text.txt', 'w').write(os.environ.get('TEXT', 'english')); k = len(glob.glob(f'{a[2]}/*.jpg'))
        return print('done:', a[2], k, 'frames', 'OK' if k == F else f'EXPECTED {F}')
    d = tempfile.mkdtemp(dir=P.dir)
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'part', a[1], f'{d}/{i}.mp4', str(cutp[i]), str(cutp[i + 1])]) for i in range(J)]
    if any([p.wait() for p in ps]): raise SystemExit('a part failed, nothing was joined')
    open(f'{d}/l.txt', 'w').write(''.join(f"file '{i}.mp4'\n" for i in range(J))); sound(P, f'{d}/s.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/l.txt', '-i', f'{d}/s.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', a[2]], check=True)
    n = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', a[2]], capture_output=True, text=True).stdout.strip()
    print('done:', a[2], n, 'frames', 'OK' if n == str(F) else f'EXPECTED {F}')


if __name__ == '__main__': main()
