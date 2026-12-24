"""Contact sheet of every picture layout (old L1-L3 and new F1/F2/F3/D1/D2) so the placement can be looked at without
rendering a video (added 2026-12-20). Uses your real tiles in /home/claude/work/engine/tiles2/ if present, otherwise makes
4 coloured placeholder tiles; the presenter is a grey placeholder figure (the real sprites are not needed).
    python placement_preview.py [out.png]"""
import sys, os, types
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFont
import wave
TD = '/home/claude/work/engine/tiles2'; os.makedirs(TD, exist_ok=True)
if not os.path.exists('/home/claude/work/engine/full.wav'):
    w = wave.open('/home/claude/work/engine/full.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b'\x00\x00' * 72000); w.close()
tiles = sorted(f[:-11] for f in os.listdir(TD) if f.endswith('_master.png'))[:4]
if len(tiles) < 4:
    cols = [(220, 80, 60), (40, 140, 220), (80, 190, 110), (200, 120, 230)]
    for i in range(4):
        im = Image.new('RGB', (1024, 576), cols[i]); d = ImageDraw.Draw(im)
        for k in range(9): d.ellipse((60 + k * 105, 60 + (k % 3) * 160, 200 + k * 105, 200 + (k % 3) * 160), fill=tuple(min(255, c + 40) for c in cols[i]))
        d.rectangle((0, 0, 1023, 575), outline=(255, 255, 255), width=10)
        d.text((512, 288), f'PICTURE {i + 1}', fill=(255, 255, 255), font=ImageFont.truetype('/usr/share/fonts/truetype/freefont/FreeSansBold.ttf', 90), anchor='mm')
        im.save(f'{TD}/t{i + 1:02d}_master.png')
    tiles = ['t01', 't02', 't03', 't04']
# presenter stub (no sprites needed)
fig = Image.new('RGBA', (500, 1100), (0, 0, 0, 0)); fd = ImageDraw.Draw(fig)
fd.ellipse((150, 20, 350, 220), fill=(170, 170, 185, 255)); fd.rounded_rectangle((110, 230, 390, 700), 60, fill=(120, 130, 90, 255)); fd.rectangle((150, 690, 350, 1080), fill=(60, 66, 80, 255))
h = types.ModuleType('host'); h.prep = lambda *a, **k: ({}, {}, {}); h.compose = lambda *a, **k: (fig, (250, 120, 60)); sys.modules['host'] = h
import engine as E
import placement as PL
from engine import W, H
SHP = [('neon', 1.7), ('card', 1.6), ('tv', 1.6), ('neon_m', 1.7), ('film', 1.6), ('panel', 1.6), ('polaroid', 1.3), ('circle', 1.0)]
ENT = ['pop', 'drop', 'flip', 'tape_slap', 'spin_pop', 'iris', 'slide_up', 'slide_down']

def old_pics(lay, tk):
    st, ar = SHP[0]; cx = {'L1': 1290, 'L2': 640, 'L3': 900}[lay]
    return [dict(tile=tk, t0=0.25, t1=6.0, style=st, ar=ar, cx=cx, cy=665, h=500, zoom='in', enter='pop', rot=-2)]
old_host = {'L1': dict(x=420, scale=0.58, bottom=H - 40), 'L2': dict(x=1500, scale=0.58, bottom=H - 40), 'L3': dict(x=1640, scale=0.55, bottom=H - 40)}
cases = []
for lay in ('L1', 'L2', 'L3'): cases.append(('OLD WAY  ' + lay, lay, old_pics(lay, tiles[0]), old_host[lay], 'top'))
pl = [(0, 'explain')]
NIDX = iter([3] * 9 + [4] + [3] * 4)
for lay, nt in (('F1', 1), ('F2', 1), ('F3', 1), ('D1', 2), ('D2', 2), ('D1', 1), ('D2', 1), ('R1', 1), ('R2', 1), ('N1', 1), ('N1', 1), ('T1', 1), ('T2', 1)):
    ni = next(NIDX); pics = PL.pictures(lay, tiles[:nt], 0.0, 6.0, 6.0, ni, 0, SHP, ENT)
    side = lay in PL.SIDE_TEXT_LAYS
    cases.append((('NEW  ' if lay in ('N1','T1','T2') else 'ALREADY UPDATED  ') + f'{lay} ({nt} picture{"s" if nt > 1 else ""}{", detail inset" if lay.startswith("D") and nt == 1 else ""})', lay, pics, PL.host_for(lay, ni, pl, 'happy'), 'side' if side else 'news' if lay == 'N1' else 'top'))
sheet = Image.new('RGB', (4 * 640, 5 * 360 + 5 * 22), (20, 20, 28)); sd = ImageDraw.Draw(sheet)
for i, (name, lay, pics, host, tm) in enumerate(cases):
    nidx = 4 if host.get('x') == 1740 else 3
    host = dict(host); host.update(poses=pl, expr='happy')
    t = 3.4
    cv = E.draw_bg2(t, 0, None) if hasattr(E, 'draw_bg2') else E.draw_bg(t, 0)
    cv = cv.convert('RGBA') if hasattr(cv, 'convert') else cv
    for p in pics: E.draw_pic(cv, p, t)
    E.draw_host(cv, host, t, int(t * 24), 0.0)
    if tm == 'news':
        NX = PL.news_text_x(nidx); E.tx(cv, 'MAIN HEADING', 100, E.YL, NX, 868, t, 0.0, 'pop'); E.tx(cv, 'SUB HEADING LINE', 54, E.CY, NX, 952, t, 0.0, 'wipe', box=False)
    elif tm == 'top':
        E.tx(cv, 'MAIN HEADING', 140, E.YL, 960, 160, t, 0.0, 'pop'); E.tx(cv, 'SUB HEADING LINE', 70, E.CY, 960, 266, t, 0.0, 'wipe', box=True)
    else:
        x = 620 if lay == 'F2' else 1300
        E.tx(cv, 'MAIN HEADING', 130, E.YL, x, 380, t, 0.0, 'pop')
    x0 = (i % 4) * 640; y0 = (i // 4) * 382
    sheet.paste(cv.convert('RGB').resize((640, 360)), (x0, y0 + 22)); sd.text((x0 + 8, y0 + 5), name, fill=(255, 220, 90), font=ImageFont.load_default())
out = sys.argv[1] if len(sys.argv) > 1 else 'placement_preview.png'
sheet.save(out); print('saved', out)
