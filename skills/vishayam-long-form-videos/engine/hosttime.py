"""How much of the video shows the presenter (user rule 2026-12-26). HOSTTIME=old: he is in the scenes as always. HOSTTIME=new: about 45% with him,
55% full screen without him: 70% with him in the first and the last minute of the whole video, 40% in between.
SECTION=first | rest | full says which part of the video this plan is, so only the real first and last minute get the 70%.
HOST_ON / HOST_OFF in the plan data (first lines of scenes) decide a scene by hand."""
import json, os
MODE = os.environ.get('HOSTTIME', 'old'); SECTION = os.environ.get('SECTION', 'full')
CINE = os.environ.get('OPENING_STYLE', 'old') == 'new'       # the first minute is the cinematic opening without him, so this plan has no "first minute"
MAX_RUN, MAX_SECS = 3, 15.0                 # never more than 3 full-screen scenes or 15 s without him
EDGE, MID = .30, .60                        # share without him: first / last minute, middle
# share of each kind's own time that goes full screen (story: pictures 15 of 40, 2D 30 of 35, infographics 10 of 25; money: 12/30, 25/30, 18/40)
SPLIT = {'story': {'pic': 15 / 40, '2d': 30 / 35, 'info': 10 / 25}, 'money': {'pic': 12 / 30, '2d': 25 / 30, 'info': 18 / 40}}
SPLIT = SPLIT['money' if os.environ.get('PROFILE') == 'money' else 'story']


CINE_MAX = 6 if os.environ.get('PROFILE') == 'money' else 12       # most cinematic scenes in % of the video after the opening; how many there really are comes from the script
CINE_FIRST = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cine_first.json')


def cine_report(scenes, total):
    """cinematic scenes after the opening. The opening itself never counts: with the new one it is not in this plan, with the old one the first 45 s are left out"""
    after = max(1.0, total - (45.0 if SECTION in ('first', 'full') and not CINE else 0.0)); secs = sum(s['t1'] - s['t0'] for s in scenes); L = []; tm = lambda t: '%d:%02d' % (t // 60, t % 60)
    if SECTION == 'first': json.dump(dict(after=after, secs=secs), open(CINE_FIRST, 'w'))
    if SECTION == 'rest' and os.path.exists(CINE_FIRST): f = json.load(open(CINE_FIRST)); after += f['after']; secs += f['secs']
    p = secs / after * 100
    L.append('CINEMATIC SCENES %.1f%% of the video after the opening (%d here, %.0f s together; at most %d%%, the script decides, 0 is fine)' % (p, len(scenes), secs, CINE_MAX) + (': ' + ', '.join('%s %s %.0f s' % (tm(s['t0']), s['clip'], s['t1'] - s['t0']) for s in scenes) if scenes else ''))
    if p > CINE_MAX + .3: L.append('WARNING: too much cinematic time: keep only the strongest moments')
    if scenes and SECTION == 'first': L.append('WARNING: no cinematic scene in the first 2 minutes, the opening is still fresh')
    for s in scenes:
        if not 9.5 <= s['t1'] - s['t0'] <= 22.5: L.append('WARNING: %s is %.0f s, a cinematic scene is 10 to 22 s' % (s['clip'], s['t1'] - s['t0']))
    for a, b in zip(scenes, scenes[1:]):
        if b['t0'] - a['t1'] < 60: L.append('WARNING: only %.0f s between %s and %s (60 s at least)' % (b['t0'] - a['t1'], a['clip'], b['clip']))
    return L


def zones(total):
    z = 60.0 if SECTION != 'full' else min(60.0, total / 6)
    a = z if SECTION in ('first', 'full') and not CINE else 0.0; b = total - z if SECTION in ('rest', 'full') else total
    return [(n, lo, hi, s) for n, lo, hi, s in (('first minute', 0.0, min(a, total), EDGE), ('middle', a, b, MID), ('last minute', max(a, b), total, EDGE)) if hi - lo > .5]


SOFT = 10.0                                  # New opening: this many seconds after it stay full screen without him, then he is there (user rule 2026-12-30)


def soft(items):
    """New opening: the scenes of the first about 10 s after it, without him. The scene after them always shows him (first_with)"""
    return {i['n'] for i in items if CINE and SECTION != 'rest' and i['t0'] < SOFT - 2 and not i.get('keep')}


def first_with(items):
    s = soft(items); return next((i['n'] for i in items if s and i['n'] not in s and not i.get('force')), None)


def choose(items, total):
    """items: dict(n, t0, t1, kind 'pic'|'2d'|'info'|None, keep=True when he must stay, force=True when he must go) -> set of n without him"""
    out = {i['n'] for i in items if i.get('force')} | soft(items); first = first_with(items)
    def run_ok(n):
        idx = next(k for k, i in enumerate(items) if i['n'] == n); on = lambda k: 0 <= k < len(items) and (k == idx or items[k]['n'] in out)
        a = b = idx
        while on(a - 1): a -= 1
        while on(b + 1): b += 1
        return b - a + 1 <= MAX_RUN and items[b]['t1'] - items[a]['t0'] <= MAX_SECS
    d = lambda i: i['t1'] - i['t0']
    all_t = {k: sum(d(i) for i in items if i['kind'] == k) for k in SPLIT}
    for _, lo, hi, share in zones(total):
        here = [i for i in items if lo <= (i['t0'] + i['t1']) / 2 < hi]; want = share * (hi - lo)
        while True:
            left = want - sum(d(i) for i in here if i['n'] in out)
            c = [i for i in here if i['n'] not in out and i['kind'] and i['n'] != first and not i.get('keep') and d(i) >= 2.5 and d(i) / 2 <= left and run_ok(i['n'])]
            if not c: break
            def score(i):
                k = i['kind']; used = sum(d(j) for j in items if j['n'] in out and j['kind'] == k); goal = max(.1, SPLIT[k] * all_t[k])
                near = sum(1 for j in items if j['n'] in out and abs(j['n'] - i['n']) == 1)
                return ((goal - used) / goal - .22 * near + (.6 if i.get('best_full') else 0), -i['n'])
            out.add(max(c, key=score)['n'])
    return out


def report(items, out, total):
    d = lambda i: i['t1'] - i['t0']; L = []; off = sum(d(i) for i in items if i['n'] in out)
    want = sum(s * (hi - lo) for _, lo, hi, s in zones(total)) / total * 100
    L.append('PRESENTER ON SCREEN %.0f%%, full screen without him %.0f%% (plan for this part: %.0f / %.0f)' % (100 - off / total * 100, off / total * 100, 100 - want, want))
    for n, lo, hi, s in zones(total):
        o = sum(max(0, min(hi, i['t1']) - max(lo, i['t0'])) for i in items if i['n'] in out); L.append('  %s: with him %.0f%% (plan %.0f%%)' % (n, 100 - o / (hi - lo) * 100, 100 - s * 100))
    for k, name in (('pic', 'pictures'), ('2d', '2D animation'), ('info', 'infographics, boards, maps')):
        t = sum(d(i) for i in items if i['kind'] == k); o = sum(d(i) for i in items if i['kind'] == k and i['n'] in out)
        L.append('  %s: with him %.0f%%, full screen %.0f%% of the video' % (name, (t - o) / total * 100, o / total * 100))
    if abs(off / total * 100 - want) > 7: L.append('WARNING: presenter time is off the plan. Too much of him: more 2D scenes and infographics as own scenes, or HOST_OFF. Too little: HOST_ON')
    sf = soft(items)
    if sf:
        e = max(i['t1'] for i in items if i['n'] in sf); L.append('  after the new opening: %.0f s without him, then he is there (plan about %.0f s)' % (e, SOFT))
        if not 6 <= e <= 15: L.append('WARNING: he must come in about 10 s after the new opening: make the first scenes shorter or longer')
    run = secs = 0
    for i in items:
        if i['n'] in sf: continue
        if i['n'] in out: run += 1; secs += d(i)
        else: run = secs = 0
        if (run > MAX_RUN or secs > MAX_SECS + .1) and not (run == 1 and i.get('cine')): L.append('WARNING: too long without him around %.0f s (max %d scenes / %.0f s)' % (i['t0'], MAX_RUN, MAX_SECS)); run = secs = 0
    return L
