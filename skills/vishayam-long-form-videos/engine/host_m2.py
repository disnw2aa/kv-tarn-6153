"""M2 (male, olive jacket) rig: same interface as host.py -> compose(pose, eye, mouth) -> (RGBA, (gcx, gcy, gw))."""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm2')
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

_al = {}
def _align(pose):
    """returns affine warp (2x3) mapping scaled A01 canvas layer -> pose image, refined by ECC on the face"""
    if pose in _al: return _al[pose]
    c = load(); base, (sc, s, tx, ty) = c['P'][pose]
    ox, oy = tx - 0 * s, ty
    ref = c['F']['A01']
    nf = ref.resize((int(CV[0] * s), int(CV[1] * s)), Image.LANCZOS)
    o = (int(round(tx + (0 - (OFF[0] + 92)) * s)), int(round(ty + (0 - (OFF[1] + 110)) * s)))
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0)); lay.paste(nf, o)
    g1 = _white(base).astype(np.float32); g2 = _white(lay).astype(np.float32)
    # region: brows to chin
    x0 = int(o[0] + (OFF[0] + 105) * s); x1 = int(o[0] + (OFF[0] + 250) * s); y0 = int(o[1] + (OFF[1] + 135) * s); y1 = int(o[1] + (OFF[1] + 262) * s)
    mask = np.zeros(g1.shape, np.uint8); mask[y0:y1, x0:x1] = 255
    W = np.eye(2, 3, dtype=np.float32)
    try:
        cc, W = cv2.findTransformECC(cv2.GaussianBlur(g1, (0, 0), 1.2), cv2.GaussianBlur(g2, (0, 0), 1.2), W, cv2.MOTION_AFFINE,
                                     (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-5), mask, 5)
    except cv2.error:
        cc = 0; W = np.eye(2, 3, dtype=np.float32)
    _al[pose] = (W, o, s, cc); return _al[pose]


def _headframe(eye, mouth):
    """head frame for an (eye, mouth) combo: A-set mouth frame as base, B-set eyes patched in via diff mask (same registered set => clean)"""
    from scipy import ndimage as nd
    c = load(); F = c['F']; mk = MOUTH.get(mouth, 'A10'); ek = EYE.get(eye, 'B01')
    base = F[mk].convert('RGBA')
    if ek != 'B01':
        a0 = np.array(F['A01'].convert('RGB')).astype(np.float32); b = np.array(F[ek].convert('RGB')).astype(np.float32)
        d = np.abs(a0 - b).sum(2) > 40; reg = np.zeros(d.shape, bool); reg[OFF[1] + 135: OFF[1] + 195, OFF[0] + 100: OFF[0] + 250] = True
        d = nd.binary_fill_holes(nd.binary_dilation(d & reg, iterations=4)) & reg
        m = Image.fromarray((d * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
        lay = F[ek].convert('RGBA'); lay.putalpha(m); base = Image.alpha_composite(base, lay)
    return base

def compose(pose, eye, mouth):
    pose = {'point': 'present', 'think': 'idea', 'arms': 'explain', 'phone': 'count'}.get(pose, pose)
    c = load(); base, _ = c['P'][pose]; W, o, s, cc = _align(pose)
    X, Y = OFF
    hf = _headframe(eye, mouth)
    nf = hf.resize((int(CV[0] * s), int(CV[1] * s)), Image.LANCZOS)
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0)); lay.paste(nf, o)
    la = np.array(lay)
    wp = cv2.warpAffine(la, W, base.size, flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    # cut line at the neck (canvas y) mapped into pose space, feathered
    ycut = o[1] + (Y + 262) * s
    yy = np.arange(base.size[1])[:, None]
    ramp = np.clip((ycut - yy) / (14 * s * 2), 0, 1).astype(np.float32)
    # grow the head silhouette slightly so no pose-hair leaks
    al = wp[..., 3].astype(np.float32) / 255
    al = cv2.dilate(al, np.ones((3, 3), np.uint8)) if False else al
    wp = wp.astype(np.float32); wp[..., 3] = (al * ramp * 255)
    top = Image.fromarray(wp.astype(np.uint8), 'RGBA')
    out = Image.alpha_composite(base, top)
    tx, ty = c['P'][pose][1][2], c['P'][pose][1][3]
    return out, (tx + (176 - 92) * s, ty + (175 - 110) * s, 160 * s * 0.8)
