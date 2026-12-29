#!/usr/bin/env python3
"""Shorter pauses in the first minute (new opening only). The voice is never sped up; only the middle of a silence is cut out.
   python tools/tighten.py full.wav align.json out.wav out.json --until 60 [--pause 0.35] [--keep 3,13]
--until = second where the opening ends (natural pauses after it stay)   --keep = line numbers (from 0) whose pause AFTER them stays full
out.json has the same lines and words with the new times. Run it once, before the plan, and use out.wav as full.wav."""
import argparse, json, numpy as np, soundfile as sf
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for k in ('wav', 'align', 'out', 'outj'): a.add_argument(k)
a.add_argument('--until', type=float, required=True); a.add_argument('--pause', type=float, default=.35); a.add_argument('--keep', default='')
a = a.parse_args(); keep = {int(k) for k in a.keep.split(',') if k.strip()}
x, sr = sf.read(a.wav); x = x if x.ndim == 1 else x.mean(1); d = json.load(open(a.align, encoding='utf-8')); L = d['lines']
w = int(.01 * sr); e = np.array([np.sqrt((x[i:i + w] ** 2).mean()) for i in range(0, len(x) - w, w)]); q = e < e.max() * .02
runs, s = [], None
for i, v in enumerate(list(q) + [False]):
    if v and s is None: s = i
    if not v and s is not None:
        runs.append((s * .01, i * .01)); s = None
cuts = []
for i, l in enumerate(L[:-1]):
    if i in keep or l['t1'] > a.until or L[i + 1]['t0'] > a.until + 1: continue
    near = [r for r in runs if r[1] > l['t1'] - .3 and r[0] < L[i + 1]['t0'] + .3 and r[1] - r[0] > a.pause + .04]
    if near:
        r = max(near, key=lambda r: r[1] - r[0]); m = (r[0] + r[1]) / 2; h = (r[1] - r[0] - a.pause) / 2; cuts.append((m - h, m + h))
f = int(.012 * sr); y = x[:0]; p = 0
for c0, c1 in cuts + [(len(x) / sr, None)]:
    s = x[p:int(c0 * sr)].copy()
    if len(y): r = np.linspace(0, 1, f); y[-f:] = y[-f:] * (1 - r) + s[:f] * r; s = s[f:]
    y = np.concatenate([y, s]); p = 0 if c1 is None else int(c1 * sr) - f
new = lambda t: round(t - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cuts), 3)
for l in L:
    l['t0'], l['t1'] = new(l['t0']), new(l['t1'])
    for k in l.get('words', []): k['t0'], k['t1'] = new(k['t0']), new(k['t1'])
d['T'] = round(len(y) / sr, 3); sf.write(a.out, y, sr); json.dump(d, open(a.outj, 'w', encoding='utf-8'), ensure_ascii=False)
print(f'{len(cuts)} pauses shortened to {a.pause} s, {len(x) / sr:.2f} s -> {len(y) / sr:.2f} s, kept full after lines {sorted(keep)}')
