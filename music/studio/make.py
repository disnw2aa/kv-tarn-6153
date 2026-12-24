"""python make.py NAME [NAME ...]   render pieces from pieces.py to NAME.wav and print clashes to look at"""
import sys, collections, studio as S, pieces as Q
for n in sys.argv[1:] or list(Q.P):
    p = Q.P[n](); S.render(p, n + '.wav'); bar = p.bar * 60 / p.bpm
    print(n, p.title, p.mood, 'bar', round(bar, 5), 'outro', round((p.outro - 1) * bar, 4))
    skip = set(S.KIT) | set(S.HITS) | {'tick', 'heart', 'sub', 'rise', 'timp', 'glock'}; ev = sorted((b, b + d, m, i) for i, L in p.ev.items() if i not in skip and not i.startswith('tb_') for b, d, m, v in L if d >= .45); bad = set()
    for i, (a, b, m, x) in enumerate(ev):
        for c, d, k, y in ev[i + 1:]:
            if c >= b: break
            if min(b, d) - max(a, c) >= 1.5 and abs(m - k) % 12 in (1, 11): bad.add((int(max(a, c) // p.bar) + 1, x, m, y, k))
    for z in sorted(bad): print('  held clash, bar %d: %s %d with %s %d' % z)
