"""M3 rig (male: glasses, curly hair, olive bomber jacket, maroon tee). Same interface as host_m2.py:
prep() -> (P, F, F);  compose(pose, eye, mouth) -> (RGBA PIL, (gcx, gcy, gw)).
Sprites in engine/m3/ (from characters/ in the GitHub repo): face/A01..A20.png (registered mouth set, A01 = base face),
poses/<name>.png (RGBA, own head already removed on talking poses), fit.json (head -> pose affine, silent flag).
Mouth: smooth continuous lip-sync. mouth may be an int (engine code) or a tuple (cellA, cellB, weight) from
mouth_mix(frame). eye: 1 = open, 2..5 = steps of a blink (LIDS). The eyes only blink, they never look around (user rule 2026-12-26).
set_outfit(name) changes his clothes (outfits.py).
Silent poses (walk_side1, walk_side2, lean, glance, laugh) keep their own drawn face: use them only where he is not speaking."""
import os, json, math
import numpy as np, cv2
from PIL import Image
import outfits
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm3')
META = json.load(open(f'{D}/fit.json'))
SCALE = META.pop('_scale', {'pose': 1.0, 'face': 1.0})   # small pack: files saved smaller, scaled back up at load
MOUTHSET = open(f'{D}/mouthset.txt').read().strip() if os.path.exists(f'{D}/mouthset.txt') else 'v1'
ALIAS = {'shrug': 'offer', 'think': 'idea', 'arms2': 'arms', 'present2': 'present', 'happy': 'cheer'}
POSES = [k for k in META if not META[k]['silent']]
SILENT = [k for k in META if META[k]['silent']]
SHORT = {}
_c = {}
BLINK = (2, 3, 3, 4, 5)                                  # eye codes of one blink, one per frame
LIDS = {2: .45, 3: 1.0, 4: .6, 5: .2}
OUTFIT = 'olive'
def set_outfit(name):
    global OUTFIT
    if name not in outfits.LOOKS: raise SystemExit(f'unknown outfit {name}: ' + ', '.join(outfits.LOOKS))
    OUTFIT = name

_dress = {}
def _refs():
    if 'ref' not in _dress:
        a = np.array(_load()['P']['explain']); _dress['ref'] = outfits.recolor(a[..., :3], a[..., 3], 'olive')[1]
    return _dress['ref']
def body(pose):
    c = _load(); k = (OUTFIT, pose)
    if outfits.LOOKS[OUTFIT] is None: return c['P'][pose]
    if k not in _dress:
        a = np.array(c['P'][pose]); a[..., :3] = outfits.recolor(a[..., :3].copy(), a[..., 3], OUTFIT, top=int(a.shape[0] * (.04 if pose == 'lean' else .2)) if META[pose]['silent'] else 0, ref=_refs())[0]
        _dress[k] = Image.fromarray(a, 'RGBA')
    return _dress[k]
def base_face(eye):
    f = _load()['RA'][1]; p = LIDS.get(eye, 0) if f.shape[1] == 624 else 0; k = ('face', OUTFIT, p)
    if k not in _dress:
        if outfits.LOOKS[OUTFIT] is not None:             # only the bit of collar and tee under the chin
            rgb = np.clip(f, 0, 255).astype(np.uint8)[..., ::-1].copy(); f = outfits.recolor(rgb, np.full(rgb.shape[:2], 255), OUTFIT, top=int(rgb.shape[0] * .69), ref=_refs(), face=True)[0][..., ::-1].astype(np.float32)
        _dress[k] = outfits.lid(f, p)
    return _dress[k]

def _load():
    if _c: return _c
    def _rd(p):
        im = cv2.imread(p, cv2.IMREAD_COLOR); f = 1.0 / SCALE['face']
        return (cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_LANCZOS4) if f != 1 else im).astype(np.float32)
    RA = {i: _rd(f'{D}/face/A{i:02d}.png') for i in range(1, 21)}
    h, w = RA[1].shape[:2]; Y, X = np.mgrid[0:h, 0:w]; s = w / 1040.0
    def ell(cx, cy, rx, ry, sig):
        m = (((X - cx * s) / (rx * s)) ** 2 + ((Y - cy * s) / (ry * s)) ** 2 <= 1).astype(np.float32)
        return cv2.GaussianBlur(m, (0, 0), sig * s)[..., None]
    MM = ell(522, 635, 170, 118, 16)
    ring = (MM[..., 0] > 0.08) & (MM[..., 0] < 0.6)
    OFF = {k: (RA[1][ring] - v[ring]).mean(0) for k, v in RA.items()}
    g = cv2.cvtColor(RA[1].astype(np.uint8), cv2.COLOR_BGR2GRAY); fg = (g < 240).astype(np.uint8)
    inv = (1 - fg).astype(np.uint8); m2 = np.zeros((h + 2, w + 2), np.uint8); cv2.floodFill(inv, m2, (2, 2), 2)
    fgm = (inv != 2).astype(np.float32)
    cut = np.zeros_like(fgm); cut[:int(700 * s)] = 1
    cut = np.maximum(cut, ((abs(X - 522 * s) < 150 * s) & (Y < 790 * s)).astype(np.float32))
    A = cv2.GaussianBlur(np.clip(fgm * cv2.GaussianBlur(cut, (0, 0), 8 * s), 0, 1), (0, 0), 1.0)
    def _pp(k):
        im = Image.open(f'{D}/poses/{k}.png').convert('RGBA'); f = 1.0 / SCALE['pose']
        return im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS) if f != 1 else im
    P = {k: _pp(k) for k in META}
    _c.update(RA=RA, MM=MM, OFF=OFF, A=A, P=P, s=s); return _c

def prep():
    c = _load(); return c['P'], c['RA'], c['RA']

# engine's old integer mouth codes -> M3 cells (no wide-open, no full-teeth shapes)
INT2CELL = {1: 14, 10: 14, 2: 2, 3: 3, 4: 3, 5: 4, 7: 6, 9: 10, 11: 10, 12: 3}

def head(mouth, eye=1):
    c = _load(); RA, MM, OFF = c['RA'], c['MM'], c['OFF']
    if isinstance(mouth, tuple):
        a, b, w = mouth; m = (RA[a] + OFF[a]) * (1 - w) + (RA[b] + OFF[b]) * w
    else:
        k = INT2CELL.get(mouth, mouth if mouth in RA else 14); m = RA[k] + OFF[k]
    out = base_face(eye) * (1 - MM) + m * MM
    return np.clip(out, 0, 255).astype(np.uint8), c['A']

def compose(pose, eye=1, mouth=14, rot=0.0, dy=0.0):
    """rot (degrees) and dy (px, head canvas) give a small head tilt / nod around the neck; 0 = still"""
    c = _load(); pose = ALIAS.get(pose, pose)
    if pose not in META: pose = 'explain'
    base = body(pose); meta = META[pose]
    if meta['silent']:
        return base, (base.width / 2, base.height * 0.08, base.width * 0.25)
    F = np.array(meta['F'], np.float32)
    if rot or dy:
        s0 = c['s']; R = cv2.getRotationMatrix2D((522 * s0, 760 * s0), rot, 1.0); R[1, 2] += dy * s0
        F = (np.vstack([F, [0, 0, 1]]) @ np.vstack([R, [0, 0, 1]]))[:2].astype(np.float32)
    hd, ha = head(mouth, eye)
    W_, H_ = base.size
    hw = cv2.warpAffine(hd, F, (W_, H_), flags=cv2.INTER_AREA)
    aw = cv2.warpAffine(ha, F, (W_, H_))
    b = np.array(base).astype(np.float32); ba = b[..., 3] / 255
    outa = np.maximum(ba, aw)
    rgb = (b[..., :3] * (ba * (1 - aw))[..., None] + hw[..., ::-1] * aw[..., None]) / np.maximum(outa, 1e-3)[..., None]
    img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), outa * 255]).astype(np.uint8), 'RGBA')
    s = c['s']; ctr = cv2.transform(np.array([[[522 * s, 470 * s]]], np.float32), F)[0, 0]
    gw = 300 * s * math.sqrt(abs(np.linalg.det(F[:, :2])))
    return img, (float(ctr[0]), float(ctr[1]), float(gw))

# ---------------- smooth lip-sync from the voice (loudness + pitch + formants) ----------------
_MIX = {}
def build_mix(wav, fps=24):
    """per-frame (cellA, cellB, w): continuous mouth opening that follows each syllable, never wide open"""
    import parselmouth, soundfile as sf
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    x, sr = sf.read(wav); x = x.astype(np.float64)
    if x.ndim > 1: x = x.mean(1)
    snd = parselmouth.Sound(x, sr); dt = 0.01; T = np.arange(0, len(x) / sr, dt)
    it = snd.to_intensity(time_step=dt, minimum_pitch=75)
    I = np.nan_to_num(np.array([it.get_value(t) for t in T]))
    pit = snd.to_pitch_ac(time_step=dt, pitch_floor=70, pitch_ceiling=400)
    F0 = np.nan_to_num(np.array([pit.get_value_at_time(t) for t in T]))
    fm = snd.to_formant_burg(time_step=dt, max_number_of_formants=5, maximum_formant=5000, window_length=0.025)
    F1 = np.nan_to_num(np.array([fm.get_value_at_time(1, t) for t in T])); F2 = np.nan_to_num(np.array([fm.get_value_at_time(2, t) for t in T]))
    from scipy.signal import stft
    f, tt, Z = stft(x, sr, nperseg=512, noverlap=512 - int(sr * dt)); Pw = np.abs(Z) ** 2
    hi = np.interp(T, tt, Pw[f >= 3500].sum(0) / (Pw.sum(0) + 1e-12))
    n = len(T); Is = uniform_filter1d(I, 3)
    peak = np.maximum(maximum_filter1d(Is, 41), 70)
    raw = np.clip((Is - (peak - 20)) / 20, 0, 1) ** 1.6
    f1 = np.clip((F1 - 250) / 400, 0, 1); f1[F0 <= 0] = 0.3
    o = raw * (0.7 + 0.5 * f1); o[(F0 <= 0) & (hi > 0.35) & (I > 55)] = 0.28
    s = np.zeros(n)
    for k in range(1, n):
        cc = 0.6 if o[k] > s[k - 1] else 0.5; s[k] = s[k - 1] + cc * (o[k] - s[k - 1])
    fam = np.zeros(n, int); v = (F0 > 0) & (I > 58)
    fam[v & (F2 > 1750)] = 1; fam[v & (F2 < 1100) & (F1 < 560)] = 2
    nf = int(np.ceil(T[-1] * fps)) + 1; O = np.zeros(nf); Fm = []
    for j in range(nf):
        idx = (T >= j / fps) & (T < (j + 1) / fps); O[j] = s[idx].mean() if idx.any() else 0
        w2 = fam[(T >= (j - 1) / fps) & (T < (j + 2) / fps)]; Fm.append(int(np.bincount(w2, minlength=3).argmax()) if len(w2) else 0)
    O = np.r_[O[1:], 0]; Fm = Fm[1:] + [0]                       # mouth 1 frame ahead of the sound
    O = np.convolve(np.r_[O[0], O, O[-1]], [0.2, 0.6, 0.2], 'valid')
    for j in range(1, nf - 2):
        if Fm[j] != Fm[j - 1] and not (Fm[j] == Fm[j + 1] == Fm[j + 2]): Fm[j] = Fm[j - 1]
    LEV = np.clip(O * 2.4, 0, 2.3)
    if MOUTHSET == 'v2':   # natural mouth sheet (2026-12-18 prompt 1): finer steps, never wide, never full teeth
        CELLS = {0: [14, 2, 3, 5, 4], 1: [14, 2, 9, 10], 2: [14, 8, 6, 7]}
    else:                  # v1 sheet (M3): wide / teeth cells are never used
        CELLS = {0: [14, 2, 3, 4], 1: [14, 2, 10, 10], 2: [14, 8, 6, 6]}
    out = []
    for j in range(nf):
        cl = CELLS[Fm[j]]; top = len(cl) - 1; l = LEV[j] * top / 3.0; a = int(l); b = min(a + 1, top); w = round((l - a) * 4) / 4   # quantised: cache-friendly
        if w >= 1: a, w = b, 0.0
        out.append((cl[a], cl[b], w) if w > 0 and cl[a] != cl[b] else cl[a])
    return out

def mouth_mix(fr, wav=None):
    wav = wav or os.environ.get('M3_WAV', '/home/claude/work/engine/full.wav')
    if wav not in _MIX: _MIX[wav] = build_mix(wav)
    q = _MIX[wav]; return q[min(fr, len(q) - 1)] if fr >= 0 else 14
