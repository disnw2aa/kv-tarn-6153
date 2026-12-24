"""NEW PICTURE PLACEMENT (added 2026-12-20). Used only when the user chose "new" in the first message
(`PLACEMENT=new` environment variable, or `PLACEMENT = 'new'` in the plan data block); `old` keeps the original
L1 / L2 / L3 layouts untouched.

Layouts for a scene that shows pictures (screen 1920 x 1080):
  L1 / L2 / L3  the old ones: presenter small on one side, ONE framed picture opposite (still used, but not twice in a row)
  F1  FULL      a full-bleed picture, presenter small in a bottom corner (side alternates), heading on the dark top band
  F2  BEHIND    a full-bleed picture with a side shadow, presenter BIG in front on the right, heading on the left
  F3  BEHIND    the mirror: presenter big on the left, heading on the right
  D1  DUO       two pictures on screen AT THE SAME TIME (collage, different frames, tilted), presenter small on the left
  D2  DUO       the mirror: presenter small on the right
User rule: a BIG picture with a SMALL one may use the same picture (round zoomed-in detail, like a magnifier).
Two SMALL pictures side by side are always DIFFERENT pictures.
Rules built into choose(): never the same layout twice in a row, nor the one before that; at most one full-bleed layout
(F1/F2/F3) in any 3 scenes; the first 10 seconds (no AI hook clip) are DUO scenes; the presenter side alternates."""
import hashlib

W, H = 1920, 1080
NEW_LAYS = ('F1', 'F2', 'F3', 'N1', 'D1', 'D2', 'R1', 'R2', 'T1', 'T2')
FULL_LAYS = ('F1', 'F2', 'F3', 'N1')
TOP_TEXT_LAYS = ('L1', 'L2', 'L3', 'F1', 'D1', 'D2', 'R1', 'R2', 'T1', 'T2')   # N1 has its own heading in the news bar     # heading centred on top (as L1 / L2)
SIDE_TEXT_LAYS = ('F2', 'F3')                              # big heading on the side opposite the big presenter
FRAMED = ['L1', 'D1', 'R1', 'T1', 'T2', 'L2', 'D2', 'R2', 'L3']          # the framed half: 1 picture, 2 pictures, round picture
FULLS = ['F1', 'N1', 'F2', 'F3']                                   # the full-screen half
FULL_SHARE = 0.4   # target share of picture TIME shown full screen (the rest is framed: 1 picture, 2 pictures, round)


def _h(s):
    return int(hashlib.md5(str(s).encode()).hexdigest()[:8], 16)


KIND = lambda x: 'D' if x in ('D1', 'D2') else 'R' if x in ('R1', 'R2') else 'T' if x in ('T1', 'T2') else 'L' if x in ('L1', 'L2', 'L3') else 'F'
# target share of PICTURE TIME per kind (user + Claude, 2026-12-20): 40% full screen, the rest framed
TARGET = {'F': 0.40, 'L': 0.24, 'D': 0.21, 'R': 0.05, 'T': 0.10}   # adds up to 100%; R (round) is only placed by plan.round_ok()
# script mood letters (HD): n narration/fact, q question, s surprise, h happy/hopeful, g grim/loss, c list/count, p punch
# bonus per kind and mood: which style suits the line. N1 (news) gets its extra bonus for facts (n) below.
MOOD_BONUS = {
    's': {'F': .55, 'R': .10}, 'g': {'F': .55, 'R': .15}, 'h': {'F': .45, 'R': .10},
    'n': {'L': .30, 'T': .30, 'F': .10}, 'q': {'R': .30, 'L': .25, 'T': .20},
    'c': {'D': .25, 'L': .20, 'T': .15}, 'p': {'R': .30, 'F': .25},
}


def choose(n_idx, ntiles, dur, t0, hist, opening=True, full_t=0.0, tot_t=0.0, mood='n', kt=None, vs=False):
    """pick the layout of a picture scene from the SCRIPT: its mood letter, number of pictures, length and whether it is a
    comparison (vs), while steering the real picture time towards TARGET (40% full screen).
    hist = layouts of earlier picture scenes (newest last); kt = seconds shown so far per kind {'F': s, 'L': s, ...}."""
    kt = kt or {}
    last = hist[-1] if hist else None
    prev2 = hist[-2] if len(hist) > 1 else None
    duo_ok = ntiles >= 2 or dur >= 5.0
    if opening and t0 < 10.0 and duo_ok:
        for cand in ('D1', 'D2'):
            if cand != last: return cand
    tot = sum(kt.values()) or 0.0
    # hard rules: no repeat of the last two layouts, at most 3 of one layout in the last 10, D needs 2 pictures or 5 s,
    # full screen needs 2.5 s, never two full-screen scenes in a row unless the full-screen share is far behind
    recent = hist[-10:]
    cands = []
    for lay in ('F1', 'F2', 'F3', 'N1', 'L1', 'L2', 'L3', 'D1', 'D2', 'T1', 'T2'):   # round (R1/R2) is chosen in plan.py: rare and short
        k = KIND(lay)
        if lay in (last, prev2) or recent.count(lay) >= 3: continue
        if k == 'D' and not duo_ok: continue
        if k in ('R', 'T') and ntiles >= 2: continue      # these show ONE picture; a scene with 2+ pictures must use all of them
        if k == 'F' and dur < 2.5: continue
        if k == 'F' and last and KIND(last) == 'F' and tot and kt.get('F', 0) / tot > TARGET['F'] - 0.1: continue
        if last and k == KIND(last) and k != 'F': continue
        cands.append(lay)
    if not cands: return 'L1' if last != 'L1' else 'L2'
    def score(lay):
        k = KIND(lay)
        share = kt.get(k, 0.0) / tot if tot else 0.0
        s = (TARGET[k] - share) * 2.2                      # steer to the target time share
        s += MOOD_BONUS.get(mood, {}).get(k, 0.0)           # script mood
        if lay == 'N1' and mood == 'n': s += 0.25           # news bar suits plain facts
        if lay == 'N1' and mood in ('g', 's'): s -= 0.15
        if k == 'D': s += 0.6 if (ntiles >= 2 or vs) else -0.1
        if k in ('L', 'R') and dur < 3.2: s += 0.15         # short line: a simple framed picture
        if k == 'F' and dur >= 6: s += 0.15                 # long line: full screen holds attention
        s -= 0.12 * recent.count(lay)                       # rotate: used a lot lately = less likely
        s += 0.001 * ((n_idx * 7 + len(lay) * 3 + ord(lay[-1])) % 10)   # tiny tie-break so the order is not fixed
        return s
    return max(cands, key=score)


def news_host_x(n_idx):
    """N1: presenter in the right corner on even scenes (heading in the bar centred at 700), left corner on odd ones (heading centred at 1220)"""
    return 1740 if n_idx % 2 == 0 else 180


def news_text_x(n_idx):
    return 700 if n_idx % 2 == 0 else 1220


def host_for(lay, n_idx, pl, expr, bottom=H - 40):
    """host dict for a new layout"""
    if lay == 'F1':
        right = n_idx % 2 == 0
        return dict(x=1700 if right else 220, scale=0.42, bottom=bottom, poses=pl, expr=expr)
    if lay == 'F2': return dict(x=1480, scale=0.92, top=100, poses=pl, expr=expr)
    if lay == 'F3': return dict(x=440, scale=0.92, top=100, poses=pl, expr=expr)
    if lay == 'D1': return dict(x=420, scale=0.58, bottom=bottom, poses=pl, expr=expr)
    if lay == 'D2': return dict(x=1500, scale=0.58, bottom=bottom, poses=pl, expr=expr)
    if lay == 'N1': return dict(x=news_host_x(n_idx), scale=0.42, bottom=bottom, poses=pl, expr=expr)   # corner side alternates
    if lay == 'T1': return dict(x=380, scale=0.62, bottom=bottom, poses=pl, expr=expr)
    if lay == 'T2': return dict(x=1540, scale=0.62, bottom=bottom, poses=pl, expr=expr)
    if lay == 'R1': return dict(x=420, scale=0.58, bottom=bottom, poses=pl, expr=expr)
    if lay == 'R2': return dict(x=1500, scale=0.58, bottom=bottom, poses=pl, expr=expr)
    raise ValueError(lay)


def _detail_focus(tile):
    """a different region of the same picture for the small inset (deterministic per picture)"""
    h = sum(ord(c) * (i + 3) for i, c in enumerate(tile))
    return ((0.28, 0.35), (0.72, 0.4), (0.5, 0.3), (0.3, 0.65), (0.7, 0.62))[h % 5]


def pictures(lay, tiles, t0, t1, dur, n_idx, zc, SHP, ENT):
    """list of picture dicts for a scene in a NEW layout (same keys as the old code: tile, t0, t1, style, ar, cx, cy, h, zoom, enter, rot)"""
    pics = []
    if lay in FULL_LAYS:
        slice_ = min(6.2, (dur - 0.25) / len(tiles))
        for j, tk in enumerate(tiles):
            style = {'F1': 'full', 'F2': 'full_l', 'F3': 'full_r', 'N1': 'full_n'}[lay]
            # alternate the move: push-in / pull-out, and aim at a different detail when a tile is shown twice
            pics.append(dict(tile=tk, t0=t0 + 0.2 + j * slice_, t1=t0 + 0.2 + (j + 1) * slice_ if j < len(tiles) - 1 else t1 - 0.05,
                             style=style, ar=None, cx=W / 2, cy=H / 2, h=H, zoom='in' if (zc + j) % 2 == 0 else 'out',
                             enter='fade' if j == 0 else 'kb', rot=0, gain=2.6 if (zc + j) % 2 == 0 else -2.6))
        return pics
    if lay in ('T1', 'T2'):   # ONE picture inside a big TV (T1: TV right, presenter left; T2: mirrored)
        ent = ENT[(zc + n_idx) % len(ENT)]
        return [dict(tile=tiles[0], t0=t0 + 0.2, t1=t1 - 0.05, style='tv', ar=1.7, cx=1290 if lay == 'T1' else 630, cy=700, h=520, zoom='in' if (zc + n_idx) % 2 == 0 else 'out', enter=ent, rot=0)]
    if lay in ('R1', 'R2'):   # ONE round picture, big, on the side opposite the presenter
        cx = 1300 if lay == 'R1' else 620
        ent = ENT[(zc + n_idx) % len(ENT)]
        return [dict(tile=tiles[0], t0=t0 + 0.2, t1=t1 - 0.05, style='circle', ar=1.0, cx=cx, cy=640, h=520, zoom='in' if (zc + n_idx) % 2 == 0 else 'out', enter=ent, rot=0)]
    # DUO: two similar-size pictures must be different; with only one, show it BIG plus a small zoomed detail of it
    tiles = list(dict.fromkeys(tiles))
    left_host = lay == 'D1'
    if len(tiles) == 1:
        big = dict(tile=tiles[0], t0=t0 + 0.2, t1=t1 - 0.05, style='neon', ar=1.6, cx=1250 if left_host else 630, cy=640, h=500,
                   zoom='in' if (zc + n_idx) % 2 == 0 else 'out', enter=ENT[(zc + n_idx) % len(ENT)], rot=0)
        small = dict(tile=tiles[0], t0=t0 + max(1.6, dur * 0.3), t1=t1 - 0.05, style='circle', ar=1.0, cx=1670 if left_host else 1090, cy=830,
                     h=300, zoom='in', enter='pop', rot=0, focus=_detail_focus(tiles[0]))
        return [big, small]
    xa, xb = (1010, 1560) if left_host else (910, 360)        # picture A is the one nearer the presenter side
    if not left_host: xa, xb = 910, 360
    tk0 = tiles[0]
    stA, arA = SHP[(zc + n_idx) % len(SHP)]
    if stA in ('phone', 'circle'): stA, arA = 'neon', 1.6
    ent = ENT[(zc + n_idx) % len(ENT)]
    pics.append(dict(tile=tk0, t0=t0 + 0.2, t1=t1 - 0.05, style=stA, ar=arA or 1.6, cx=xa, cy=610, h=380, zoom='in', enter=ent, rot=-3))
    tk1 = tiles[1]
    stB, arB = SHP[(zc + n_idx + 3) % len(SHP)]
    if stB in ('phone', 'circle') or stB == stA: stB, arB = 'card', 1.6
    pics.append(dict(tile=tk1, t0=t0 + 0.55, t1=t1 - 0.05, style=stB, ar=arB or 1.6, cx=xb, cy=720, h=380, zoom='out', enter='slide_up', rot=3))
    return pics


def variety_report(SC, hook_clip=False, new=True):
    """text lines: the layout sequence and warnings about boring repeats (used by `plan.py info`)"""
    out = []
    seq = [s['lay'] for s in SC]
    out.append('layout sequence: ' + ' '.join(seq))
    run = best = 1
    for a, b in zip(seq, seq[1:]):
        run = run + 1 if a == b else 1; best = max(best, run)
    if best >= 3: out.append(f'WARNING: the same layout repeats {best} times in a row')
    pic_scenes = [bool(s['pics']) for s in SC]
    run = best = 0
    for v in pic_scenes:
        run = run + 1 if v else 0; best = max(best, run)
    if best >= 4: out.append(f'WARNING: {best} picture scenes in a row (mix in an infographic or 2D scene)')
    rep_style = 0
    for a, b in zip(SC, SC[1:]):
        if a['pics'] and b['pics'] and a['pics'][-1]['style'] == b['pics'][0]['style'] and a['pics'][-1]['style'] not in ('full', 'full_l', 'full_r', 'full_n'): rep_style += 1
    if rep_style >= 2: out.append(f'WARNING: the same picture frame style repeats {rep_style} times back to back')
    tr = [s.get('trans') for s in SC]
    run = best = 1
    for a, b in zip(tr, tr[1:]):
        run = run + 1 if a == b and a else 1; best = max(best, run)
    if best >= 3: out.append(f'WARNING: the same transition repeats {best} times in a row')
    full_share = sum(1 for s in SC if s['lay'] in FULL_LAYS) / max(1, len(SC))
    duo_share = sum(1 for s in SC if s['lay'] in ('D1', 'D2')) / max(1, len(SC))
    ft = sum(s['t1'] - s['t0'] for s in SC if s['lay'] in FULL_LAYS)
    pt = sum(s['t1'] - s['t0'] for s in SC if s['pics'])
    if new and pt: out.append(f'full-screen share of picture time {ft / pt * 100:.0f}% (target 40%)')
    if new and pt and abs(ft / pt - FULL_SHARE) > 0.2: out.append('WARNING: full-screen share is far from 40%; change a few scene tiles or lines')
    out.append(f'full-bleed scenes {full_share * 100:.0f}%, duo scenes {duo_share * 100:.0f}%')
    return out
