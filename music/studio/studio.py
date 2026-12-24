"""Small music studio: real recorded instruments (VSCO-2-CE, CC0) + MuseScore General sound bank (MIT) + own synthesised Indian drums and effects.
A piece = chords + written melodies + patterns; render() plays every instrument on its own stem, balances the stems by role, adds one concert-hall
reverb and masters to -16 LUFS. All tunes are original."""
import os, re, glob, subprocess, tempfile, itertools, random, json
import numpy as np, soundfile as sf
from numba import njit
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt
SR = 44100
SND = os.environ.get('SND_DIR', '/home/claude/snd')
VS = SND + '/vsco'; SF2 = '/usr/share/sounds/sf2/MuseScore_General_Full.sf2'
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def midi(n):
    m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', n)
    return NOTE[m[1]] + {'#': 1, 'b': -1, '': 0}[m[2]] + 12 * (int(m[3]) + 1)
def hz(m): return 440 * 2 ** ((m - 69) / 12)


# ---------- recorded instruments ----------
VSCO = {  # name: (folder, filename filter, kind)
    'violins': ('Strings/Violin Section/susVib', '', 'sus'), 'violas': ('Strings/Viola Section/susvib', '', 'sus'),
    'celli': ('Strings/Cello Section/susvib', '', 'sus'), 'bass': ('Strings/Solo Contrabass/SusVib', '', 'sus'),
    'violin': ('Strings/Solo Violin/Arco Vib', '', 'sus'), 'vln_trem': ('Strings/Violin Section/Trem', '', 'sus'),
    'vla_trem': ('Strings/Viola Section/trem', '', 'sus'), 'vc_trem': ('Strings/Cello Section/trem', '', 'sus'),
    'vln_spic': ('Strings/Violin Section/Spic', '', 'hit'), 'vla_spic': ('Strings/Viola Section/spic', '', 'hit'),
    'vc_spic': ('Strings/Cello Section/spic', '', 'hit'), 'cb_spic': ('Strings/Solo Contrabass/Spic', '', 'hit'),
    'vln_pizz': ('Strings/Violin Section/Pizz', '', 'hit'), 'vla_pizz': ('Strings/Viola Section/pizz', '', 'hit'),
    'vc_pizz': ('Strings/Cello Section/pizzT', '', 'hit'), 'cb_pizz': ('Strings/Solo Contrabass/Pizz', '', 'hit'),
    'harp': ('Strings/Harp', '', 'hit'), 'flute': ('Woodwinds/Flute/susvib', '', 'sus'), 'flute_st': ('Woodwinds/Flute/stac', '', 'hit'),
    'oboe': ('Woodwinds/Oboe/Vib', '', 'sus'), 'clarinet': ('Woodwinds/Clarinet/susLong', '', 'sus'), 'clar_st': ('Woodwinds/Clarinet/stac', '', 'hit'),
    'bassoon': ('Woodwinds/Bassoon/vib', '', 'sus'), 'bsn_st': ('Woodwinds/Bassoon/stac', '', 'hit'),
    'horns': ('Brass/F Horn/sus', '', 'sus'), 'horn_st': ('Brass/F Horn/stac', '', 'hit'), 'trumpet': ('Brass/Trumpet/susvib', '', 'sus'),
    'tpt_st': ('Brass/Trumpet/stac', '', 'hit'), 'trombone': ('Brass/Tenor Trombone/sus', '', 'sus'), 'tbn_st': ('Brass/Tenor Trombone/stac', '', 'hit'),
    'tuba': ('Brass/Tuba/sus', '', 'sus'), 'tuba_st': ('Brass/Tuba/stac', '', 'hit'),
    'glock': ('Percussion/Glock', '', 'hit'), 'marimba': ('Percussion/Marimba', '', 'hit')}
# plays when: sounding range that the real instrument has (midi)
_cache = {}


def rd(p):
    x, r = sf.read(p, dtype='float32', always_2d=True)
    if x.shape[1] == 1: x = np.repeat(x, 2, 1)
    if r != SR:
        n = int(len(x) * SR / r); t = np.arange(n) * r / SR; k = np.arange(len(x)); x = np.stack([np.interp(t, k, x[:, c]) for c in (0, 1)], 1).astype(np.float32)
    return x


def trim(x, th=.02):
    e = np.abs(x).max(1); pk = e.max() + 1e-9; i = np.argmax(e > pk * th)
    return x[max(0, i - 60):]


def spec_peak(x, f):
    """cents by which the sample is off from f, or None (checks harmonics 1-4)"""
    s = x[int(.15 * SR):int(1.6 * SR)].mean(1)
    if len(s) < 6000: s = x[:int(1.2 * SR)].mean(1)
    n = 1 << 18; S = np.abs(np.fft.rfft(s * np.hanning(len(s)), n)); df = SR / n; best = []
    for h in (1, 2, 3, 4):
        a, b = int(f * h * 2 ** (-.8 / 12) / df), int(f * h * 2 ** (.8 / 12) / df) + 1
        k = a + int(S[a:b].argmax()); best.append((S[k], 1200 * np.log2(k * df / (f * h))))
    return best, S, df


def load_inst(name):
    if name in _cache: return _cache[name]
    folder, _, kind = VSCO[name]; out = []
    for p in sorted(glob.glob(f'{VS}/{folder}/*.wav')):
        b = os.path.basename(p); m = re.search(r'_([A-G]#?)(-?\d)(?=[_.])', b)
        if not m: continue
        v = re.search(r'_v(\d)', b); l = int(v[1]) if v else {'ppp': 0, 'pp': 1, 'p': 2, 'mp': 3, 'mf': 4, 'f': 5, 'ff': 6}.get((re.search(r'_(p+|mp|mf|f+)(?=[_.])', b) or [0, 'mf'])[1], 4)
        x = trim(rd(p)); out.append([midi(m[1] + m[2]), l, x, 0.0])
    sh = 0 if name in ('violin', 'harp') else 12          # octave naming differs between folders (checked by spectrum)
    for o in out:
        o[0] += sh; best, S, df = spec_peak(o[2], hz(o[0])); w = np.array([a for a, _ in best]); c = np.array([c for _, c in best])
        cents = float(np.median(c[w > w.max() * .15])) if w.max() > 0 else 0
        o[3] = cents if abs(cents) < 45 else 0.0
    _cache[name] = (out, kind)
    return _cache[name]


@njit(cache=True, fastmath=True)
def play(src, ratio, n, loop_a, loop_b, xf):
    """resample (cubic) with a crossfaded sustain loop"""
    out = np.zeros((n, 2), np.float32); L = len(src); pos = 1.0
    for i in range(n):
        if loop_b > 0 and pos >= loop_b: pos -= (loop_b - loop_a)
        k = int(pos); f = pos - k
        if k + 2 >= L: break
        for c in range(2):
            y0, y1, y2, y3 = src[k - 1, c], src[k, c], src[k + 1, c], src[k + 2, c]
            v = y1 + .5 * f * (y2 - y0 + f * (2 * y0 - 5 * y1 + 4 * y2 - y3 + f * (3 * (y1 - y2) + y3 - y0)))
            if loop_b > 0 and pos > loop_b - xf:
                g = (pos - (loop_b - xf)) / xf; q = pos - (loop_b - loop_a); kk = int(q); ff = q - kk
                w = src[kk, c] * (1 - ff) + src[kk + 1, c] * ff; v = v * np.sqrt(1 - g) + w * np.sqrt(g)
            out[i, c] = v
        pos += ratio
    return out


def vsco_note(name, m, dur, vel, rng):
    smp, kind, *_ = load_inst(name)
    near = min(abs(s[0] - m) for s in smp); c = [s for s in smp if abs(s[0] - m) == near]
    if near > 9: raise ValueError(f'{name}: note {m} is {near} semitones from the nearest recording')
    ls = sorted({s[1] for s in c}); l = ls[min(len(ls) - 1, int(vel * len(ls)))]; s = rng.choice([s for s in c if s[1] == l]); x = s[2]
    r = 2 ** ((m - s[0]) / 12 - s[3] / 1200); rel = .28 if kind == 'sus' else .9
    n = int((dur + rel) * SR); la = lb = 0; xf = 1
    if kind == 'sus':
        e = np.abs(x).max(1); w = 2048; env = np.array([e[i:i + w].mean() for i in range(0, len(e) - w, w)]); ok = np.where(env > env.max() * .35)[0]
        end = (ok[-1] * w) if len(ok) else len(x) - 100
        if n * r > end - 10 and end > SR * .9: la = int(end * .42); lb = int(end * .94); xf = int((lb - la) * .45)
    y = play(x, r, n, la, lb, xf)
    pk = np.sqrt((x[:int(1.2 * SR)] ** 2).mean()) + 1e-6
    y = y / pk * .1 * (.12 + .88 * vel ** 1.6)
    t = np.arange(n) / SR; g = np.clip((dur + rel - t) / rel, 0, 1) ** 1.6 if kind == 'sus' else np.clip((dur + rel - t) / .5, 0, 1)
    if kind == 'sus': g = g * np.clip(t / .035, 0, 1) * (.8 + .2 * np.sin(np.pi * np.clip(t / max(dur, .1), 0, 1)))      # small swell inside the note
    return y * g[:, None].astype(np.float32)


# ---------- synthesised drums and effects ----------
def _st(x): return np.repeat(x[:, None], 2, 1).astype(np.float32)
def modal(f0, modes, n, bend=0, click=.0, seed=0):
    t = np.arange(n) / SR; y = np.zeros(n); f = f0 * (1 + bend * np.exp(-t * 14))
    ph = 2 * np.pi * np.cumsum(f) / SR
    for k, a, d in modes: y += a * np.sin(ph * k) * np.exp(-t * d)
    r = np.random.RandomState(seed); y += click * r.randn(n) * np.exp(-t * 420)
    return y * np.clip(t / .0008, 0, 1)
def tabla(k, vel):
    n = int(.9 * SR); d = 293.66
    if k == 'na': y = modal(d, [(1, .25, 14), (2, .8, 9), (3, .7, 11), (4, .28, 16), (5, .15, 22)], n, .004, .5)
    elif k == 'tin': y = modal(d, [(1, .9, 6), (2, .45, 9), (3, .15, 14)], n, .004, .22)
    elif k == 'te': y = modal(d * 1.5, [(1, .3, 60), (1.6, .3, 70), (2.3, .25, 80)], n, 0, 1.0)
    elif k == 'ge': y = modal(82 * (1 + .1 * vel), [(1, 1, 5.5), (2, .28, 9), (3.05, .1, 15)], n, -.28, .25)
    elif k == 'ke': y = modal(190, [(1, .5, 55), (1.7, .4, 65), (2.9, .3, 75)], n, 0, .9)
    elif k == 'dha': y = tabla('na', vel)[:, 0] * .75 + tabla('ge', vel)[:, 0] * .8; return _st(y)
    return _st(y * vel)
def fx(k, dur, vel):
    n = int(dur * SR); t = np.arange(n) / SR; r = np.random.RandomState(3)
    if k == 'sub': y = np.sin(2 * np.pi * np.cumsum(34 + 40 * np.exp(-t * 7)) / SR) * np.exp(-t * 1.9) + .12 * sosfilt(butter(2, 300, 'low', fs=SR, output='sos'), r.randn(n)) * np.exp(-t * 9); return _st(y * vel)
    if k == 'rise':
        x = r.randn(n, 2); out = np.zeros((n, 2)); B = 2048; w = np.hanning(B * 2)
        for i in range(0, n - B * 2, B):
            p = i / n; f = 250 * (28 ** p); s = np.fft.rfft(x[i:i + 2 * B] * w[:, None], axis=0); q = np.fft.rfftfreq(2 * B, 1 / SR); s *= np.exp(-(np.log2((q + 1) / f) / .55) ** 2)[:, None]; out[i:i + 2 * B] += np.fft.irfft(s, axis=0) * p ** 2.2
        out[-900:] *= np.linspace(1, 0, 900)[:, None]; return (out * vel * 3).astype(np.float32)
    if k == 'tick': y = np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 160) + .5 * np.sin(2 * np.pi * 3900 * t) * np.exp(-t * 230); return _st(y * vel)
    if k == 'heart': y = np.sin(2 * np.pi * np.cumsum(48 + 22 * np.exp(-t * 25)) / SR) * np.exp(-t * 11); return _st(y * vel)
D = 'VSCO 1 Percussion/'
HITS = {'taiko': D + 'drums/other/ethnic/giant/hand/EthnicLargeHand_hit_%s_*.wav', 'conga_hi': D + 'drums/other/ethnic/congo/open/ethnicHighOpen_hit_*.wav',
        'conga_lo': D + 'drums/other/ethnic/congo/open/ethnicLowOpen_hit_f_*.wav', 'conga_mute': D + 'drums/other/ethnic/congo/muted/*.wav',
        'bdrum': D + 'drums/bass/bdrum_%s_*.wav', 'snare': D + 'drums/snare/drum1/*.wav', 'cym_hit': D + 'varMetal/Cymbals/susp/susp_hit_softmall_ff.wav',
        'cym_swell': D + 'varMetal/Cymbals/susp/susp_hit_softmall_roll2_cresc.wav', 'clash': D + 'varMetal/Cymbals/clash/*.wav', 'gong': D + 'varMetal/Gong/gong_hit_mf*.wav',
        'triangle': D + 'varMetal/triangle/1/*.wav', 'stick': D + 'drums/other/ethnic/giant/sticks/*.wav', 'timp_roll': 'Percussion/Timpani/Rolls/*.wav'}
_hit = {}
def hit(name, vel, rng):
    if name.startswith('tb_'): return tabla(name[3:], .35 + .65 * vel)
    if name in ('sub', 'tick', 'heart'): return fx(name, {'sub': 2.6, 'tick': .12, 'heart': .5}[name], vel)
    pat = HITS[name]
    if '%s' in pat: pat = pat % ('ff' if vel > .75 else 'f' if vel > .5 else 'mp')
    if pat not in _hit:
        fs = sorted(glob.glob(f'{VS}/{pat}'))
        if not fs: raise ValueError('no recording: ' + pat)
        _hit[pat] = [trim(rd(f)[:SR * 7]) for f in fs[:12]]
    x = rng.choice(_hit[pat]); pk = np.abs(x).max() + 1e-9
    if name == 'cym_swell': pass
    return x / pk * .5 * (.1 + .9 * vel ** 1.4)
_timp = None
def timp(m, vel, rng):
    global _timp
    if _timp is None:
        _timp = []
        for k in range(1, 6):
            for v in (1, 3, 4):
                for p in glob.glob(f'{VS}/Percussion/Timpani/Timpani{k}_Hit_v{v}_rr*_Sum.wav'):
                    x = trim(rd(p)); s = x[int(.08 * SR):int(1.3 * SR)].mean(1); S = np.abs(np.fft.rfft(s * np.hanning(len(s)), 1 << 18)); q = np.fft.rfftfreq(1 << 18, 1 / SR); b = (q > 60) & (q < 260)
                    _timp.append((69 + 12 * np.log2(q[b][S[b].argmax()] / 440), v, x))
    v = 4 if vel > .75 else 3 if vel > .4 else 1; c = [z for z in _timp if z[1] == v] or _timp; best = min(abs(z[0] - m) for z in c); z = rng.choice([z for z in c if abs(z[0] - m) < best + .6])
    y = play(z[2], 2 ** ((m - z[0]) / 12), int(2.6 * SR), 0, 0, 1); return y / (np.abs(y).max() + 1e-9) * .5 * (.12 + .88 * vel ** 1.4)


# ---------- sound bank stems ----------
GM = dict(piano=0, epiano=4, celesta=8, musicbox=10, vibes=11, xylo=13, santoor=15, nylon=24, steel=25, muted_gtr=28, abass=32, fbass=35, sbass=38, choir=52, oohs=53, panflute=75, bansuri=77, warmpad=89, polypad=90, halo=94, sweep=95,
          crystal=98, atmos=99, sitar=104, shehnai=111, tinkle=112, koto=107, accordion=21, dulcimer=15, clav=7, whistle=78, synstr=50, mutetpt=59, kalimba=108)
KIT = dict(kick=36, snr=38, rim=37, clap=39, hat=42, ohat=46, crash=49, ride=51, tamb=54, shaker=70, cabasa=69, cong_h=63, cong_l=64, bong_h=60, bong_l=61, wood=76, wood_l=77, tri=81, bell=80, tom_l=45, tom_m=47, tom_h=50, castanet=85, snap=26 + 14, guiro=73)


def gm_stem(ev, prog, total, drum=False, bank=0, bends=None):
    import mido
    m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); ch = 9 if drum else 0
    q = [(0, -2, mido.Message('program_change', channel=ch, program=prog))] + [(0, -1, mido.Message('control_change', channel=ch, control=c, value=0)) for c in (91, 93)]
    for t, n, d, v in ev:
        vv = max(1, min(127, int(18 + 109 * v))); q += [(t, 1, mido.Message('note_on', channel=ch, note=n, velocity=vv)), (t + d, 0, mido.Message('note_off', channel=ch, note=n, velocity=0))]
    q.sort(key=lambda e: (e[0], e[1])); last = 0
    for t, _, msg in q: k = int(max(0, t) * 960); msg.time = max(0, k - last); last = max(last, k); tr.append(msg)
    tr.append(mido.MetaMessage('end_of_track', time=960 * 4))
    with tempfile.TemporaryDirectory() as td:
        m.save(td + '/a.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.5', '-R', '0', '-C', '0', '-r', str(SR), '-O', 'float', '-T', 'wav', '-F', td + '/a.wav', SF2, td + '/a.mid'], check=True, capture_output=True)
        x = rd(td + '/a.wav')
    out = np.zeros((int(total * SR), 2), np.float32); k = min(len(x), len(out)); out[:k] = x[:k]; return out


# ---------- harmony ----------
QUAL = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'm7': (0, 3, 7, 10), 'maj7': (0, 4, 7, 11), 'add9': (0, 4, 7, 14), 'madd9': (0, 3, 7, 14), 'sus4': (0, 5, 7), 'sus2': (0, 2, 7), '6': (0, 4, 7, 9), 'm6': (0, 3, 7, 9),
        'dim': (0, 3, 6), 'dim7': (0, 3, 6, 9), 'm7b5': (0, 3, 6, 10), 'aug': (0, 4, 8), '7sus4': (0, 5, 7, 10), '5': (0, 7), 'mM7': (0, 3, 7, 11), '9': (0, 4, 7, 10, 14), 'm9': (0, 3, 7, 10, 14), 'maj9': (0, 4, 7, 11, 14)}
def parse_chord(s):
    m = re.fullmatch(r'([A-G][#b]?)([^/]*)(?:/([A-G][#b]?))?', s); r = midi(m[1] + '0') % 12
    return dict(name=s, root=r, pcs=[(r + i) % 12 for i in QUAL[m[2]]], bass=midi(m[3] + '0') % 12 if m[3] else r)


class Piece:
    def __init__(s, title, mood, bpm, chords, bar=4, swing=0, seed=1):
        s.title, s.mood, s.bpm, s.bar, s.swing = title, mood, bpm, bar, swing; s.rng = random.Random(seed); s.ev = {}; s.role = {}; s.auto = {}; s.ch = []; b = 0
        for c in chords.split():
            n, _, d = c.partition('@'); d = float(d or bar); s.ch.append((b, d, parse_chord(n))); b += d
        s.beats = b; s.outro = None
    def chord_at(s, b): return next(c for a, d, c in reversed(s.ch) if a <= b + 1e-6)
    def add(s, inst, b, d, m, v): s.ev.setdefault(inst, []).append((b, d, m, max(.03, min(1, v))))
    def mix(s, **k):       # inst=(level dB, pan -1..1, reverb 0..1)
        s.role.update(k); return s
    def fade(s, inst, *pts): s.auto[inst] = pts; return s
    def mel(s, inst, notes, bar=1, v=.7, v2=None, tr=0, leg=1.0, double=None):
        """notes 'A4:1.5 r:.5 C5'; a note without :len keeps the last length; > after a note = accent, ~ = leaning grace from the scale step below"""
        b = (bar - 1) * s.bar; b0 = b; L = 1.0; toks = [t for t in notes.split() if t != '|']; tot = 0; l = 1.0
        for t in toks: l = float(t.split(':')[1]) if ':' in t else l; tot += l
        for t in toks:
            n, _, d = t.partition(':'); L = float(d) if d else L; acc = n.endswith('>'); n = n.rstrip('>'); gr = n.endswith('~'); n = n.rstrip('~')
            if n != 'r':
                k = v if v2 is None else v + (v2 - v) * (b - b0) / max(1e-9, tot); k += .12 * acc + .04 * (1 if (b % s.bar) < .01 else 0)
                if gr: s.add(inst, b - .0, .13, midi(n) + tr - (1 if (midi(n) + tr - 1) % 12 in s.chord_at(b)['pcs'] else 2), k * .7); s.add(inst, b + .12, L * leg - .12, midi(n) + tr, k)
                else: s.add(inst, b, L * leg, midi(n) + tr, k)
            b += L
        return b
    def span(s, bars):
        a, z = (bars if isinstance(bars, tuple) else (bars, bars)); a = (a - 1) * s.bar; z = z * s.bar
        return [(max(b, a), min(b + d, z) - max(b, a), c) for b, d, c in s.ch if b < z - 1e-6 and b + d > a + 1e-6]
    def voice(s, c, lo, hi, n, prev):
        pool = [m for m in range(lo, hi + 1) if m % 12 in c['pcs']]; best = None
        for co in itertools.combinations(pool, min(n, len(pool))):
            p = {m % 12 for m in co}; third = c['pcs'][1] if len(c['pcs']) > 2 else c['pcs'][0]
            k = 4 * (len(set(c['pcs'][:4])) - len(p)) + 7 * (third not in p) + sum(6 for a, b in zip(co, co[1:]) if b - a < 3 and a < 60) + sum(12 for a, b in zip(co, co[1:]) if b - a == 1) + (2 if co[-1] - co[0] > 19 else 0)
            k += sum(abs(a - b) for a, b in zip(co, prev)) * .5 if prev and len(prev) == len(co) else abs(np.mean(co) - (lo + hi) / 2) * .3
            if best is None or k < best[0]: best = (k, co)
        return best[1]
    def pad(s, inst, bars, lo, hi, n=3, v=.5, v2=None, gap=0.0):
        prev = None; sp = s.span(bars); a, z = sp[0][0], sp[-1][0] + sp[-1][1]
        for b, d, c in sp:
            prev = s.voice(c, midi(lo), midi(hi), n, prev); k = v if v2 is None else v + (v2 - v) * (b - a) / max(1, z - a)
            for m in prev: s.add(inst, b, d - gap, m, k)
    def stab(s, inst, bars, lo, hi, rhythm, n=3, v=.6, d=.3):
        """rhythm = beats inside a bar"""
        prev = None; a, z = bars if isinstance(bars, tuple) else (bars, bars)
        for bar in range(a, z + 1):
            for r in rhythm:
                b = (bar - 1) * s.bar + r; prev = s.voice(s.chord_at(b), midi(lo), midi(hi), n, prev)
                for m in prev: s.add(inst, b, d, m, v)
    def arp(s, inst, bars, lo, pat, step=.5, v=.5, v2=None, d=None, acc=None):
        """pat = chord-tone numbers from lo upwards; '-' rests"""
        a, z = bars if isinstance(bars, tuple) else (bars, bars); b = (a - 1) * s.bar; e = z * s.bar; i = 0; b0 = b; pat = pat.split()
        per = max(1, round(s.bar / step))
        while b < e - 1e-6:
            c = s.chord_at(b); pool = [m for m in range(midi(lo), midi(lo) + 60) if m % 12 in c['pcs']]; p = pat[(i % per) % len(pat) if len(pat) <= per else i % len(pat)]
            k = v if v2 is None else v + (v2 - v) * (b - b0) / (e - b0)
            if p != '-': s.add(inst, b + (s.swing if (i % 2 and step == .5) else 0), d or step * 1.05, pool[int(p)], k + (acc or .08) * (1 if abs((b % s.bar)) < .01 else 0))
            b += step; i += 1
    def low(s, inst, bars, lo, rhythm, v=.6, v2=None, d=None):
        """bass: rhythm = ((beat, kind, length), ...), kind r root/bass, 5 fifth, 8 octave, 3 third, a approach to the next root"""
        a, z = bars if isinstance(bars, tuple) else (bars, bars); L = midi(lo)
        for bar in range(a, z + 1):
            for r, k, ln in rhythm:
                b = (bar - 1) * s.bar + r; c = s.chord_at(b); m = L + (c['bass'] - L) % 12
                if k == '5': m += (c['pcs'][min(2, len(c['pcs']) - 1)] - c['bass']) % 12
                if k == '3': m += (c['pcs'][1] - c['bass']) % 12
                if k == '8': m += 12
                if k == 'a': nx = s.chord_at(min(bar * s.bar, s.beats - .1)); t = L + (nx['bass'] - L) % 12; m = t - 1 if t - 1 >= L else t + 2
                vv = v if v2 is None else v + (v2 - v) * (bar - a) / max(1, z - a); s.add(inst, b, d or ln, m, vv)
    def beat(s, inst, bars, grid, v=.6, v2=None, m=0):
        """grid over one bar (or several, split by |): X loud, x normal, o soft, . rest"""
        a, z = bars if isinstance(bars, tuple) else (bars, bars); g = grid.replace(' ', '').split('|')
        for bar in range(a, z + 1):
            r = g[(bar - a) % len(g)]; st = s.bar / len(r)
            for i, ch in enumerate(r):
                if ch != '.': vv = v if v2 is None else v + (v2 - v) * (bar - a) / max(1, z - a); s.add(inst, (bar - 1) * s.bar + i * st + (s.swing if i % 2 and abs(st - .5) < .01 else 0), .3, m, vv * {'X': 1.3, 'x': 1, 'o': .6}[ch])
    def once(s, inst, bar, beat=0, v=.7, m=0, d=1): s.add(inst, (bar - 1) * s.bar + beat, d, m, v)


LEAD = {'violins': .09, 'violas': .10, 'celli': .10, 'bass': .08, 'violin': .05, 'horns': .05, 'trumpet': .03, 'trombone': .04, 'tuba': .05, 'flute': .04, 'oboe': .04, 'clarinet': .04, 'bassoon': .04, 'vln_trem': .05, 'vla_trem': .05, 'vc_trem': .05, 'choir': .12, 'oohs': .1, 'warmpad': .12, 'halo': .15, 'polypad': .1, 'synstr': .1}
def eq(x, lo=None, hi=None):
    if lo: x = sosfilt(butter(2, lo, 'high', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfilt(butter(1, hi, 'low', fs=SR, output='sos'), x, axis=0)
    return x
_ir = {}
def hall(sec):
    if sec in _ir: return _ir[sec]
    n = int(sec * 1.15 * SR); t = np.arange(n) / SR; r = np.random.RandomState(11); out = np.zeros((n, 2))
    for f0, f1, k in ((60, 250, 1.05), (250, 1000, 1.0), (1000, 3500, .8), (3500, 9000, .45)):
        z = sosfilt(butter(2, (f0, f1), 'band', fs=SR, output='sos'), r.randn(n, 2), axis=0); out += z * np.exp(-6.9 * t / (sec * k))[:, None]
    out *= np.clip(t / .05, 0, 1)[:, None]; pre = np.zeros((int(.022 * SR), 2)); er = np.zeros((n, 2))
    for i in range(14): er[int((.006 + .075 * r.rand()) * SR), i % 2] += (.9 - i * .05) * r.choice((-1, 1)) * 14
    out = np.concatenate([pre, out + er]); _ir[sec] = (out / np.sqrt((out ** 2).sum(0))).astype(np.float32); return _ir[sec]
def loud(x):
    """level of the louder parts of a stem (dB), with bass counted less, so stems can be balanced by ear-like level"""
    y = eq(x, 110).mean(1); w = int(.4 * SR); c = np.concatenate([[0], np.cumsum(y.astype(np.float64) ** 2)]); k = np.arange(0, len(y) - w, w // 4); e = np.sqrt((c[k + w] - c[k]) / w + 1e-12); e = e[e > e.max() * .1]; return 20 * np.log10(np.percentile(e, 85))


def render(p, out_wav, hall_sec=2.6, tail=3.2, stems=None):
    spb = 60 / p.bpm; total = p.beats * spb + tail; N = int(total * SR); dry = np.zeros((N, 2)); wet = np.zeros((N, 2)); r = p.rng; info = {}
    for inst, ev in p.ev.items():
        base = inst.split('.')[0]; st = np.zeros((N, 2), np.float32); lvl, pan, rv = p.role[inst]
        L = [(max(0, b * spb + r.gauss(0, .007 if base not in ('sub',) else 0)), d * spb, m, max(.03, min(1, v * r.uniform(.93, 1.05)))) for b, d, m, v in ev]
        if base in GM: st = gm_stem([(max(0, t - LEAD.get(base, 0)), m, d, v) for t, d, m, v in L], GM[base], total)
        elif base in KIT: st = gm_stem([(t, KIT[base], .3, v) for t, d, m, v in L], 0, total, True)
        else:
            for t, d, m, v in L:
                if base in VSCO: y = vsco_note(base, m, d, v, r); t = max(0, t - LEAD.get(base, 0))
                elif base == 'timp': y = timp(m, v, r)
                elif base == 'rise': y = fx('rise', d, v)
                elif base == 'cym_rev': y = hit('cym_hit', v, r)[:int(d * SR)][::-1].copy()
                else: y = hit(base, v, r)
                if base == 'cym_swell': t = max(0, t - np.abs(y).max(1).argmax() / SR)       # its peak lands on the beat
                i = int(t * SR); k = min(len(y), N - i)
                if k > 0: st[i:i + k] += y[:k]
        if inst in p.auto:
            pts = p.auto[inst]; g = np.interp(np.arange(N) / SR / spb, [(a - 1) * p.bar for a, _ in pts], [g for _, g in pts]); st = st * (10 ** (g / 20))[:, None].astype(np.float32)
        lowend = base in ('bass', 'cb_pizz', 'cb_spic', 'tuba', 'tuba_st', 'abass', 'fbass', 'sbass', 'sub', 'heart', 'kick', 'bdrum', 'taiko', 'timp', 'tb_ge', 'tb_dha', 'conga_lo', 'celli', 'vc_spic', 'vc_trem', 'piano', 'gong', 'tom_l')
        st = eq(st, 28 if lowend else 130, None)
        g = 10 ** ((lvl - loud(st) - 20) / 20) if np.abs(st).max() > 0 else 0
        mono = st.mean(1, keepdims=True); wd = .25 if lowend and base not in ('piano', 'celli') else .8; s2 = mono + (st - mono) * wd
        a = (pan + 1) * np.pi / 4; s2 = s2 * np.array([np.cos(a), np.sin(a)]) * 1.414 * g
        dry += s2; wet += s2 * rv; info[inst] = (len(ev), round(20 * np.log10(np.abs(s2).max() + 1e-9), 1))
        if stems is not None: stems[inst] = s2
    h = hall(hall_sec); w = eq(wet, 180); w = np.stack([fftconvolve(w[:, c], h[:, c])[:N] for c in (0, 1)], 1); w = w * .82 + w.mean(1, keepdims=True) * .18; x = dry + w * .72
    f = int(1.2 * SR); x[-f:] *= (np.linspace(1, 0, f) ** 1.5)[:, None]; x = x / np.abs(x).max() * .5
    tmp = out_wav + '.raw.wav'; sf.write(tmp, x, SR, subtype='FLOAT')
    ch = 'highpass=f=28,acompressor=threshold=-20dB:ratio=1.8:attack=30:release=260:makeup=1,equalizer=f=300:t=q:w=1:g=-1.2,treble=g=2.6:f=5500'
    j = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', ch + ',loudnorm=I=-16:TP=-1.5:LRA=20:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(j[j.rindex('{'):j.rindex('}') + 1])
    gain = -16 - float(j['input_i'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'{ch},volume={gain}dB,alimiter=limit=0.84:attack=4:release=80:level=false', '-ar', str(SR), '-c:a', 'pcm_s16le', out_wav], check=True); os.remove(tmp)
    return info
