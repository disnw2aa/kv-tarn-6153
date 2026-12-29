"""Repeat limits for infographics, whiteboards and 2D scenes (user rule 2026-12-27), used by `plan.py info`:
the same design at most 2 times in the WHOLE video, never back to back, the second time with other data; hand-written boards only where needed, at most 30%
of the infographic time; no basic graphics. SECTION=first saves what section 1 used in designs_first.json, SECTION=rest counts it in (engine2 is a copy
of engine, so the file is already there)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); FIRST = os.path.join(HERE, 'designs_first.json')
SECTION = os.environ.get('SECTION', 'full')
LIMIT, BOARD_MAX = 2, .30
BASIC = {'bigstat': 'vault', 'timeline': 'road', 'vs': 'scale or race', 'vs2': 'scale or race', 'flow': 'machine or domino', 'devices': 'a fresh design', 'linechart': 'coaster', 'ledger': 'juice or bill',
         'eq': 'machine or juice', 'donut': 'dosa', 'bars': 'towers or race', 'checklist': 'gates', 'compare': 'scale', 'moneyflow': 'note or pot', 'dartbar': 'speedo',
         'scorecard': 'gates', 'scoreboard': 'race', 'cutoff_zones': 'speedo', 'rupee_math': 'juice or bill'}
OLD_2D = {'station', 'evap', 'teashop', 'lease', 'income', 'noshot', 'bushrun', 'fog', 'quiet', 'forward', 'tiger', 'forest', 'forest_density'}


def stop_basic(info, line):
    """called before the plan is built: a removed basic graphic stops with the name of what to use"""
    kind = info[line][0]
    if kind in BASIC: raise SystemExit(f"PROBLEM: line {line} uses the basic graphic '{kind}'. Basic graphics are gone: pick what the line needs from the collection (here often {BASIC[kind]}) or draw a fresh one, see INFOGRAPHICS in references/VISUALS.md")


def uses(scenes, type_of):
    """[(seconds, group, design, clip, length)] in time order; group 'info' or '2d'. Maps, the hook clip, cinematic scenes and the subscribe card are not counted"""
    out = []
    for s in scenes:
        clip, kind = str(s.get('clip') or ''), s.get('kind')
        if clip.startswith(('map_', 'hook', 'k_sub', 'cine_')) or not kind: continue
        if clip.startswith('obj_'): g, d = 'info', type_of(clip) or clip
        elif clip.startswith('wb_'): g, d = 'info', clip
        elif kind == 'clip3d' or kind in OLD_2D: g, d = '2d', clip or kind
        else: continue
        out.append([round(s['t0'], 1), g, d, clip, round(s['t1'] - s['t0'], 1)])
    return out


def check(now, before=()):
    """list of lines to print"""
    out = []; both = [('section 1', *u) for u in before] + [('', *u) for u in now]
    tm = lambda w, t: (w + ' ' if w else '') + '%d:%02d' % (t // 60, t % 60)
    for g, name in (('info', 'infographics'), ('2d', '2D scenes')):
        L = [u for u in both if u[2] == g]; n = {}
        for u in L: n.setdefault(u[3], []).append(u)
        if not L: continue
        out.append(f'{name}: {len(L)} scenes, {len(n)} different designs: ' + ', '.join(k + (f' x{len(v)}' if len(v) > 1 else '') for k, v in n.items()))
        for k, v in n.items():
            if len(v) > LIMIT: out.append(f'WARNING: {k} is used {len(v)} times ({", ".join(tm(u[0], u[1]) for u in v)}): at most {LIMIT} in the whole video, make a fresh design for the others')
            if g == 'info' and len(v) > 1 and len({u[4] for u in v}) < len(v): out.append(f'WARNING: {k} shows the same data twice: the second time needs the data of its own line')
        for a, b in zip(L, L[1:]):
            if a[3] == b[3]: out.append(f'WARNING: {a[3]} comes back to back ({tm(a[0], a[1])} and {tm(b[0], b[1])}): put another design between them')
        old = sorted({u[3] for u in L} & OLD_2D)
        if old: out.append('WARNING: old basic 2D scenes in the plan: ' + ', '.join(old) + ': make fresh ones from the script line')
    I = [u for u in both if u[2] == 'info']; tot = sum(u[5] for u in I); wb = sum(u[5] for u in I if u[4].startswith('wb_'))
    if I:
        k = wb / max(.1, tot); out.append(f'whiteboards: {k * 100:.0f}% of the infographic time (at most 30%, only where the line needs one; 0% is fine)')
        if k > BOARD_MAX + .005: out.append('WARNING: too many whiteboards' + (' so far: fine only if the rest of the video brings it to 30% or less' if SECTION == 'first' else ': turn some into designs of the collection'))
    return out


def report(scenes, type_of):
    now = uses(scenes, type_of); before = []; out = []
    if SECTION == 'first': json.dump(now, open(FIRST, 'w'))
    if SECTION == 'rest':
        if os.path.exists(FIRST): before = json.load(open(FIRST))
        else: out.append('WARNING: designs_first.json of section 1 is not in this engine folder, so the repeats of section 1 are not counted: run SECTION=first python plan.py info there and copy the file')
    for u in now:
        if u[3].startswith('obj_') and u[2] == u[3]: out.append(f'WARNING: {u[3]} is not rendered yet (tools/infographic.py render), its design is unknown')
    return out + check(now, before)
