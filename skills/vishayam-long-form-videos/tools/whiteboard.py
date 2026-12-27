#!/usr/bin/env python3
"""Hand-written board infographics (white / green / black) with drawings and soft sounds.

  python tools/whiteboard.py render board.json [...]          -> engine/clips/<name>/0000.jpg ... (play with clip3d)
  python tools/whiteboard.py mix voice.wav out.wav board.json@START [...]   -> adds the soft board sounds

board.json: {"name":"wb_costs","board":"green","seconds":6,"note":"EXAMPLE NUMBERS","items":[
  {"type":"text","text":"MILK","x":420,"y":270,"size":90,"color":"chalk","at":1.0,"dur":0.5},
  {"type":"underline","x":420,"y":400,"w":600,"color":"chalk","at":2,"dur":0.3},
  {"type":"oval","x":1060,"y":745,"rx":520,"ry":160,"color":"red","at":4,"dur":0.7},
  {"type":"box","x":390,"y":600,"w":700,"h":320,"color":"yellow","at":4,"dur":0.8},
  {"type":"draw","icon":"milkcan","x":230,"y":265,"color":"cyan","at":1.1,"dur":0.5}]}
Coordinates are on a 1920x1080 board. "at" = seconds from the start of the scene (use the CTC word time).
icons: stall teaglass milkcan cup cylinder house moneybag coins
"""
import sys, os, json, math, random, subprocess, tempfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1920, 1080, 24
COL = dict(black=(28,30,38), blue=(20,80,200), red=(214,40,45), green=(16,140,70), chalk=(240,240,232),
           yellow=(255,224,90), pink=(255,150,170), cyan=(110,225,255), lime=(140,255,150))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mixtext as MT
BOARD = dict(white=((244,246,244),4,(170,176,186)), green=((34,84,62),10,(140,96,52)), black=((20,24,34),7,(70,78,100)))
DARK_INK, LIGHT_INK = {'black','blue','red','green'}, {'chalk','yellow','pink','cyan','lime'}

def font(c, s):
    return ImageFont.truetype(f"{ROOT}/assets/fonts/kalam-{'latin-ext' if c == '₹' else 'latin'}-700-normal.woff", s)

def runs(text):
    out = []
    for c in text:
        ta = bool(MT.TAMIL.match(c)) or (c == ' ' and bool(out) and out[-1][1])
        if out and out[-1][1] == ta: out[-1][0] += c
        else: out.append([c, ta])
    return out

def textlayer(text, size, col):
    if MT.TAMIL.search(text):                                  # Tamil handwriting font for the Tamil part, Kalam for the rest
        hand = ImageFont.truetype(f'{ROOT}/engine/tamil-hand.ttf', int(size * .98)); st = max(1, int(size * .028)); R = runs(text)
        wd = int(sum(hand.getlength(t) if ta else sum(font(c, size).getlength(c) for c in t) for t, ta in R)) + 40
        g = Image.new('RGBA', (wd, int(size * 1.75))); d = ImageDraw.Draw(g); x = 20
        for t, ta in R:
            if ta: d.text((x, size * 1.1), t, font=hand, fill=col + (255,), anchor='ls', stroke_width=st, stroke_fill=col + (255,)); x += hand.getlength(t)
            else:
                for c in t: d.text((x, size * 1.1), c, font=font(c, size), fill=col + (255,), anchor='ls'); x += font(c, size).getlength(c)
        return g
    wd = int(sum(font(c, size).getlength(c) for c in text)) + 40
    g = Image.new('RGBA', (wd, int(size * 1.6))); d = ImageDraw.Draw(g); x = 20
    for c in text:
        d.text((x, size * 1.1), c, font=font(c, size), fill=col + (255,), anchor='ls'); x += font(c, size).getlength(c)
    return g

def arc(cx, cy, rx, ry, a0, a1, n=24):
    return [(cx + rx*math.cos(math.radians(a0+(a1-a0)*i/n)), cy + ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def box(x0, y0, x1, y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]

def icon(name):
    if name == 'teaglass':
        return [[(0,110),(30,350),(150,350),(180,110)], arc(90,110,90,18,0,360), arc(90,175,81,14,0,180),
                [(60,70),(45,35),(75,0)], [(120,70),(105,35),(135,0)]]
    if name == 'stall':
        return [[(0,110),(40,0),(300,0),(340,110)], sum((arc(42+85*i,110,42,30,180,0,10) for i in range(4)), []),
                [(30,140),(30,400)], [(310,140),(310,400)], box(10,270,330,400), box(130,205,200,270), arc(215,230,22,22,-90,90,10)]
    if name == 'milkcan':
        return [[(25,0),(75,0),(75,25),(95,50),(95,105),(5,105),(5,50),(25,25),(25,0)], [(25,25),(75,25)]]
    if name == 'cup':
        return [[(5,30),(20,100),(70,100),(85,30),(5,30)], arc(84,56,20,18,-80,110,10), [(35,18),(28,2)], [(58,18),(52,2)]]
    if name == 'cylinder':
        return [box(12,28,88,102), arc(50,28,38,14,180,360,12), box(34,0,66,16), [(22,104),(22,112),(78,112),(78,104)]]
    if name == 'house':
        return [[(0,48),(52,4),(104,48)], [(12,38),(12,104),(92,104),(92,38)], box(40,62,66,104)]
    if name == 'moneybag':
        return [[(100,70),(40,140),(10,230),(40,300),(110,320),(200,310),(250,250),(225,150),(165,70)],
                [(95,70),(70,15),(130,35),(190,10),(165,70),(95,70)], [(105,160),(170,160)], [(105,190),(170,190)],
                [(105,160),(150,165),(150,215),(105,225),(165,285)]]
    if name == 'coins':
        out = []
        for c, n in enumerate((2,4,6)):
            for i in range(n):
                cx, cy = 48 + c*115, 134 - i*24
                out += [arc(cx,cy,48,14,0,360,18), [(cx-48,cy),(cx-48,cy+20)], [(cx+48,cy),(cx+48,cy+20)]]
        return out
    raise SystemExit(f'unknown icon {name}')

def scribble(pts, jit, rnd):
    out = []
    for (x0,y0), (x1,y1) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x1-x0, y1-y0) / 14))
        for i in range(n):
            k = i / n; out.append((x0+(x1-x0)*k+rnd.uniform(-jit,jit), y0+(y1-y0)*k+rnd.uniform(-jit,jit)))
    out.append(pts[-1]); return out

def build(spec):
    """-> list of (kind, at, dur, data, colour, bbox, item)"""
    rnd = random.Random(5); out = []
    white = spec['board'] == 'white'
    for it in spec['items']:
        c = it['color']
        if c not in (DARK_INK if white else LIGHT_INK):
            raise SystemExit(f"{spec['name']}: colour '{c}' cannot be read on a {spec['board']} board")
        col = COL[c]; at, dur, t = it['at'], it['dur'], it['type']
        if t == 'text':
            low = 100 if MT.MIX else 80                            # the Tamil mix needs bigger letters on a phone
            if it['size'] < low: raise SystemExit(f"{spec['name']}: text '{it['text']}' is smaller than {low}")
            g = textlayer(it['text'], it['size'], col); b = g.getbbox()
            out.append(('text', at, dur, (g, it['x'], it['y']), col, (it['x']+b[0], it['y']+b[1], it['x']+b[2], it['y']+b[3]), it))
            continue
        x, y = it['x'], it['y']
        if t == 'underline': strokes, wd, jit = [[(x,y),(x+it['w'],y-8)]], 9, 2.5
        elif t == 'oval':
            strokes, wd, jit = [[(x+it['rx']*math.cos(a)*(1+.005*a), y+it['ry']*math.sin(a)) for a in np.linspace(3.5,10.4,40)]], 11, 2
        elif t == 'box': strokes, wd, jit = [box(x,y,x+it['w'],y+it['h'])], 11, 4
        elif t == 'draw':
            k = it.get('scale', 1); wd, jit = 6, 1.2
            strokes = [[(x+a*k, y+b*k) for a, b in s] for s in icon(it['icon'])]
        else: raise SystemExit(f'unknown item type {t}')
        pts = [p for s in strokes for p in s]
        bb = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
        lens = [sum(math.dist(a,b) for a, b in zip(s, s[1:])) for s in strokes]; when = at
        for s, l in zip(strokes, lens):
            d = dur * l / sum(lens); out.append(('line', when, d, (scribble(s,jit,rnd), wd), col, bb, it)); when += d
    return out

def check(spec, items):
    name = spec['name']; seen = []
    for k, at, dur, data, col, bb, it in items:
        if it in [s[0] for s in seen]: continue
        if bb[0] < 40 or bb[1] < 40 or bb[2] > W-40 or bb[3] > H-40:
            raise SystemExit(f"{name}: {it.get('text') or it.get('icon') or it['type']} goes outside the board")
        if at + dur > spec['seconds']: raise SystemExit(f'{name}: something is still being written when the scene ends')
        seen.append((it, bb))
    solid = [(it, bb) for it, bb in seen if it['type'] in ('text','draw')]
    for i, (a, p) in enumerate(solid):
        for b, q in solid[i+1:]:
            if p[0] < q[2] and q[0] < p[2] and p[1] < q[3] and q[1] < p[3]:
                raise SystemExit(f"{name}: '{a.get('text') or a.get('icon')}' overlaps '{b.get('text') or b.get('icon')}'")

def background(kind):
    base, amp, fr = BOARD[kind]
    n = np.random.default_rng(5).standard_normal((H//4, W//4)).astype(np.float32)
    n = cv2.resize(cv2.GaussianBlur(n, (0,0), 6), (W, H)); n /= np.abs(n).max()
    im = np.clip(np.array(base) + n[..., None]*amp, 0, 255).astype(np.uint8)
    cv2.rectangle(im, (14,14), (W-15,H-15), fr, 28)
    cv2.rectangle(im, (30,30), (W-31,H-31), tuple(int(v*.6) for v in fr), 4)
    return Image.fromarray(im)

def pen(im, x, y, col):
    d = ImageDraw.Draw(im)
    d.line((x+8,y-10,x+28,y-34), fill=col, width=12)
    d.line((x+28,y-34,x+120,y-140), fill=(60,64,74), width=34)
    d.line((x+40,y-48,x+105,y-123), fill=col, width=36)

def render(path):
    spec = json.load(open(path, encoding='utf-8')); MT.check(json.dumps(spec, ensure_ascii=False), path); items = build(spec); check(spec, items)
    out = f"{ROOT}/engine/clips/{spec['name']}"; os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.endswith('.jpg'): os.remove(f'{out}/{f}')
    MT.mark(out); bg = background(spec['board'])
    if MT.MIX and spec.get('note') == 'EXAMPLE NUMBERS': spec['note'] = 'உதாரண கணக்கு'
    for f in range(int(spec['seconds']*FPS)):
        t = f / FPS; im = bg.copy(); d = ImageDraw.Draw(im); tip = None
        for k, at, dur, data, col, bb, it in items:
            p = (t - at) / dur
            if p <= 0: continue
            p = min(p, 1)
            if k == 'text':
                g, x, y = data; cut = max(1, int(g.width*p)); part = g.crop((0,0,cut,g.height))
                im.paste(part, (x,y), part)
                if p < 1: tip = (x+cut, y+g.height*.55+math.sin(t*38)*g.height*.18, col)
            else:
                pts, wd = data; n = max(2, int(len(pts)*p)); d.line(pts[:n], fill=col, width=wd, joint='curve')
                if p < 1: tip = (*pts[n-1], col)
        if tip: pen(im, *tip)
        if spec.get('note'):
            if MT.TAMIL.search(spec['note']): g = textlayer(spec['note'], 36, (130,136,150)); im.paste(g, (W-60-g.width, H-104), g)
            else: d.text((W-70, H-60), spec['note'], font=font('A', 34), fill=(130,136,150), anchor='rs')
        im.resize((1068,588), Image.LANCZOS).save(f'{out}/{f:04d}.jpg', quality=93)
    print(spec['name'], 'ok ->', out)

def mix(voice, out, specs):
    import mido
    ev = []
    def N(ch, n, t, d, v): ev.append((t,1,ch,n,v)); ev.append((t+d,0,ch,n,0))
    INST = dict(white=(108, [72,76,79,81,84]), green=(12, [67,69,72,74,76]), black=(11, [69,72,76,79,81]))
    END = dict(white=(3, [84,88,91]), green=(5, [67,71,74,79,83,86]), black=(4, [81,84,88,93,96]))
    chan = dict(white=0, green=1, black=2)
    for s in specs:
        path, start = s.rsplit('@', 1); spec = json.load(open(path, encoding='utf-8')); b = spec['board']; start = float(start)
        texts = [i for i in spec['items'] if i['type'] == 'text']
        for k, it in enumerate(texts):
            for j in range(3): N(chan[b], INST[b][1][(k+j) % 5], start+it['at']+j*min(.28, it['dur']/3), .5, 62-j*5)
        if texts:
            done = start + max(i['at']+i['dur'] for i in texts)
            for j, n in enumerate(END[b][1]): N(END[b][0], n, done+j*.09, 1.0, 70)
    ev.sort(key=lambda e: (e[0], e[1]))
    m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr); last = 0
    for ch, p in enumerate((108,12,11,8,9,46)): tr.append(mido.Message('program_change', channel=ch, program=p, time=0))
    for t, on, ch, n, v in ev:
        tick = int(t*960); tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=n, velocity=v, time=tick-last)); last = tick
    tmp = tempfile.mkdtemp(); m.save(f'{tmp}/b.mid')
    subprocess.run(['fluidsynth','-ni','-q','-g','0.45','-r','44100','-F',f'{tmp}/b.wav',
                    '/usr/share/sounds/sf2/FluidR3_GM.sf2',f'{tmp}/b.mid'], check=True)
    peak = subprocess.run(['ffmpeg','-i',f'{tmp}/b.wav','-af','volumedetect','-f','null','-'], capture_output=True, text=True).stderr
    gain = -28 - float(peak.split('max_volume:')[1].split()[0])     # soft: peak at -28 dBFS
    subprocess.run(['ffmpeg','-y','-v','error','-i',voice,'-i',f'{tmp}/b.wav','-filter_complex',
                    f'[1]volume={gain}dB[s];[0][s]amix=inputs=2:duration=first:normalize=0', out], check=True)
    print('board sounds mixed ->', out)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'render': [render(p) for p in a[1:]]
    elif len(a) > 3 and a[0] == 'mix': mix(a[1], a[2], a[3:])
    else: print(__doc__)
