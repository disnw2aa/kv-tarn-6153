"""F1 (female presenter) rig: same interface as host.py -> compose(pose, eye, mouth) -> (RGBA, (gcx, gcy, gw))."""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'f1')
POSEFILE = {'explain': '101', 'idea': '102', 'phone': '103', 'arms': '104', 'think': '105', 'present': '106', 'point': '107',
            'count': '108', 'shrug': '201', 'thumbs': '110', 'chest': '202', 'stop': '203', 'cheer': '208', 'wave': '310', 'namaste': '210', 'clap': '205'}
POSES = list(POSEFILE)
EYE = {1: 'B01', 2: 'B02', 3: 'B03', 4: 'B04'}
MOUTH = {1: 'A10', 10: 'A10', 2: 'A02', 3: 'A03', 4: 'A04', 5: 'A14', 7: 'A09', 9: 'A12', 11: 'A11'}
CV = (460, 480); OFF = (70, 60)           # canvas for registered face frames
_c = {}
def _white(im):
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); return np.array(bg.convert('L')).astype(np.float32)
def _canvas(im, dx=0, dy=0):
    cv = Image.new('RGBA', CV, (0, 0, 0, 0)); cv.paste(im, (OFF[0] + dx, OFF[1] + dy)); return cv
def load():
    if _c: return _c
    ref = Image.open(f'{D}/A01.png').convert('RGBA'); refg = _white(_canvas(ref))
    win = cv2.createHanningWindow((CV[0], 110), cv2.CV_32F)
    F = {}
    for k in [f'A{i:02d}' for i in range(1, 21)] + [f'B{i:02d}' for i in range(1, 16)]:
        im = Image.open(f'{D}/{k}.png').convert('RGBA'); g = _white(_canvas(im))
        (sx, sy), _ = cv2.phaseCorrelate(refg[40:150], g[40:150], win)
        F[k] = _canvas(im, int(round(-sx)), int(round(-sy)))
    # template of the reference head (hair + face) for pose matching
    tm = cv2.GaussianBlur(refg, (0, 0), 1.5)[OFF[1] + 110: OFF[1] + 250, OFF[0] + 75: OFF[0] + 245].astype(np.uint8)
    P = {}
    for name, f in POSEFILE.items():
        p = Image.open(f'{D}/{f}.png').convert('RGBA'); pg = _white(p).astype(np.uint8)
        top = cv2.GaussianBlur(pg, (0, 0), 1.2)[: int(pg.shape[0] * 0.30)]
        best = (-1, 0, 0, 0)
        for s in np.arange(0.15, 0.80, 0.01):
            t = cv2.resize(tm, (int(tm.shape[1] * s), int(tm.shape[0] * s)), interpolation=cv2.INTER_AREA)
            if t.shape[0] >= top.shape[0] or t.shape[1] >= top.shape[1]: continue
            r = cv2.matchTemplate(top, t, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
            if mv > best[0]: best = (mv, s, ml[0], ml[1])
        P[name] = (p, best)
    _c.update(F=F, P=P); return _c
def prep(): c = load(); return c['P'], c['F'], c['F']
SHORT = {'think': 0.80, 'shrug': 1.0}
def compose(pose, eye, mouth):
    c = load(); base, (sc, s, tx, ty) = c['P'][pose]
    def to_pose(cx, cy): return tx + (cx - (OFF[0] + 75)) * s, ty + (cy - (OFF[1] + 110)) * s
    def put(face, ell, blur=1.3):
        nf = face.resize((int(CV[0] * s), int(CV[1] * s)), Image.LANCZOS)
        ox, oy = to_pose(0, 0); ox = int(round(ox)); oy = int(round(oy))
        m = Image.new('L', nf.size, 0); d = ImageDraw.Draw(m); d.ellipse([v * s for v in ell], fill=255)
        er = nf.split()[3].filter(ImageFilter.MinFilter(3))
        m = ImageChops.multiply(m, er).filter(ImageFilter.GaussianBlur(blur))
        # colour-match the patch to the pose's skin under it
        pa = np.array(nf).astype(np.float32); ma = np.array(m).astype(np.float32) / 255
        sub = np.array(base.crop((ox, oy, ox + nf.width, oy + nf.height)).convert('RGBA')).astype(np.float32)
        from scipy import ndimage as ndi
        core = ma > 0.5
        band_in = core & ~ndi.binary_erosion(core, iterations=3)
        band_out = ndi.binary_dilation(core, iterations=6) & ~ndi.binary_dilation(core, iterations=2) & (sub[..., 3] > 200)
        if band_in.sum() > 10 and band_out.sum() > 10:
            ratio = sub[band_out][:, :3].mean(0) / np.maximum(pa[band_in][:, :3].mean(0), 1)
            pa[..., :3] = np.clip(pa[..., :3] * np.clip(ratio, 0.9, 1.1), 0, 255)
        nf = Image.fromarray(pa.astype(np.uint8), 'RGBA'); nf.putalpha(m)
        lay = Image.new('RGBA', base.size, (0, 0, 0, 0)); lay.paste(nf, (ox, oy)); return lay
    X, Y = OFF
    bot = SHORT.get(pose, 1.0)
    face = (X + 92, Y + 134, X + 228, Y + 194)
    mth = (X + 130, Y + 212, X + 186, Y + 212 + int(30 * bot))
    out = Image.alpha_composite(base, put(c['F'][EYE.get(eye, 'B01')], face))
    out = Image.alpha_composite(out, put(c['F'][MOUTH.get(mouth, 'A03')], mth))
    gcx, gcy = to_pose(X + 160, Y + 175); gw = 160 * s * 0.8
    return out, (gcx, gcy, gw)
if __name__ == '__main__':
    c = load()
    for p, (_, b) in c['P'].items(): print(p, 'score %.2f scale %.2f' % (b[0], b[1]))
    names = ['explain', 'idea', 'phone', 'arms', 'think', 'present', 'point', 'count', 'thumbs', 'cheer']
    ts = [compose(p, 1, 10)[0] if i < 5 else compose(p, 1, 4)[0] for i, p in enumerate(names)]
    h = 640; ims = [t.resize((int(t.width * h / t.height), h), Image.LANCZOS) for t in ts]
    s = Image.new('RGB', (sum(i.width for i in ims) + 20 * 11, h + 20), (22, 26, 52)); x = 20
    for i in ims: s.paste(i, (x, 10), i); x += i.width + 20
    s.save('f1_rig_test.png'); s.crop((0, 0, s.width, 260)).save('f1_rig_head.png'); print(s.size)
