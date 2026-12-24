#!/usr/bin/env python3
"""Background music for Vishayam Enna videos (user-approved rules, 2026-12-21).

  python tools/music.py mix plan.json voice_in.wav out.wav VIDEO_NAME   add music under the voice
  python tools/music.py list                                             show the library
  python tools/music.py check                                            is the music library there? (exit code 1 = no)
  python tools/music.py save                                             upload new tracks and the record of use to GitHub

plan.json = [[start_sec, end_sec, "mood"], ...]  (optional 4th item = pace: "slow", "medium" or "fast")
Rules enforced: nothing before 10 s, each block at least 15 s, total at most 30% of the video (only at key moments),
music level 20% of the voice (RMS). The 15 s ending is separate (tools/finish.py).
Moods (8): opening_punchy tense_danger curious_mystery calm_explain money_playful sad_emotional big_reveal epic_inspiring
(the older 16 names still work and are read as the nearest of these)
NO REPEATS (user rule): inside one video no track and no tune is used twice, and tracks of the previous video are skipped.
Every block closes with the track's own ending: the tool cuts on bar lines, not in the middle of a phrase.
New tracks are composed with music/studio in the GitHub repo, never by this tool. The library is music/tracks/ in the repo (github_repo.py).
`mix` works on a copy: PROJECT/vishayam-music (or $MUSIC_DIR). Run it from the project
folder or its engine folder, so both sections of a video share one copy.
VIDEO_NAME: one short name per video, with #1 for the first 2 minutes and #2 for the rest (solar#1, solar#2).
"""
import sys, os, json, subprocess, tempfile, shutil
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
LEVEL, MIN_LEN, MAX_SHARE, NO_MUSIC_BEFORE = 0.20, 15.0, 0.30, 10.0


MOODS = {   # the 8 moods and the older names that mean the same
    'opening_punchy': ('action_chase',), 'tense_danger': ('suspense_countdown',), 'curious_mystery': ('tech_future',), 'calm_explain': ('village_nature',),
    'money_playful': ('comedy_funny',), 'sad_emotional': (), 'big_reveal': ('history_royal',), 'epic_inspiring': ('success_bright', 'festive_celebration')}
CANON = {o: m for m, old in MOODS.items() for o in (m, *old)}


def decode(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)


def find_library():
    """the music folder of the GitHub repo, up to date"""
    sys.path.insert(0, HERE)
    import github_repo
    d = os.path.join(github_repo.get(), 'music')
    if not os.path.exists(os.path.join(d, 'tracks', 'library.json')): raise SystemExit('no music in ' + d)
    return d


def music_dir(copy=False):
    """the project's working copy if there is one, else the GitHub copy; copy=True makes the working copy first"""
    here = os.path.abspath(os.environ.get('PROJECT_DIR') or os.getcwd())
    if os.path.exists(os.path.join(here, 'plan.py')): here = os.path.dirname(here)
    work = os.environ.get('MUSIC_DIR') or os.path.join(here, 'vishayam-music')
    if os.path.exists(os.path.join(work, 'tracks', 'library.json')): return work
    lib = find_library()
    if not copy: return lib
    shutil.copytree(lib, work, ignore=shutil.ignore_patterns('__pycache__'))
    return work


def save_to_github():
    """add this project's new tracks and record of use to the GitHub library; nothing there is ever removed"""
    work = music_dir()
    repo = find_library()
    if os.path.abspath(work) != repo:
        mine, lib = (json.load(open(os.path.join(d, 'tracks', 'library.json'))) for d in (work, repo))
        have = {e['file'] for e in lib['tracks']}
        for e in mine['tracks']:
            if e['file'] in lib.get('retired', []): continue             # an older project still has a track that was taken out
            if e['file'] not in have:
                shutil.copy(os.path.join(work, 'tracks', e['file']), os.path.join(repo, 'tracks', e['file'])); lib['tracks'].append(e); print('new track:', e['file'])
            elif not os.path.exists(os.path.join(repo, 'tracks', e['file'])) or open(os.path.join(work, 'tracks', e['file']), 'rb').read() != open(os.path.join(repo, 'tracks', e['file']), 'rb').read():
                raise SystemExit(f'{e["file"]} on GitHub is a different track with the same name: rename the new one (file and library.json entry), then save again')
        for v in mine['videos']:
            if lib['used'].get(v) != mine['used'].get(v):
                lib['videos'] = [x for x in lib['videos'] if x != v] + [v]; lib['used'][v] = mine['used'][v]; print('record saved:', v)
        json.dump(lib, open(os.path.join(repo, 'tracks', 'library.json'), 'w'), indent=1)
    import github_repo
    print('uploaded to GitHub' if github_repo.push(['music'], 'Update music library') else 'nothing new to upload')


LIB = ''


def use(copy=False):
    global LIB
    d = music_dir(copy); LIB = os.path.join(d, 'tracks')
    return d


def pace_of(bpm):
    return 'slow' if bpm < 85 else 'fast' if bpm > 110 else 'medium'


def load_library():
    p = os.path.join(LIB, 'library.json')
    if os.path.exists(p):
        lib = json.load(open(p))
        missing = [e['file'] for e in lib['tracks'] if not os.path.exists(os.path.join(LIB, e['file']))]
        if missing:
            raise SystemExit(f'{len(missing)} music files are missing: restore them in tracks/ from the GitHub repo')
        return lib
    raise SystemExit('no library.json in ' + LIB)


def save_library(lib):
    json.dump(lib, open(os.path.join(LIB, 'library.json'), 'w'), indent=1)


def fit(x, n, e):
    """cut or extend a track to n samples on its bar lines, so that it still closes with its own real ending"""
    bar, outro = e.get('bar'), e.get('outro')
    if not bar or not outro:                                     # an own track without bar times: plain cut with a fade
        while len(x) < n: x = np.concatenate([x, x])
        x = x[:n].copy(); f = min(SR, n // 2); x[-f:] *= np.linspace(1, 0, f)[:, None]; return x
    B, O = bar * SR, int(round(outro * SR)); end = x[O:]; bars = int(round(O / B)); room = (n - len(end)) / B
    order = list(range(bars))
    while len(order) + 1 <= room: order += list(range(bars // 2, bars))      # longer than the track: repeat its second half
    k = max(1, int(min(len(order), room)))
    if k * B + len(end) > n: end = end[:max(SR, int(n - k * B))].copy(); f = min(len(end), SR); end[-f:] *= np.linspace(1, 0, f)[:, None]
    f = int(.05 * SR); up = np.sqrt(np.linspace(0, 1, f))[:, None]; out = np.zeros((max(n, int(k * B) + len(end)), 2)); runs = []
    for i in order[:k]:                                          # join bars that follow each other: only real cuts get a crossfade
        if runs and runs[-1][1] == i: runs[-1][1] = i + 1
        else: runs.append([i, i + 1])
    if runs[-1][1] == bars and len(end) == len(x) - O: runs[-1][1] = len(x) / B; end = end[:0]          # nothing cut before the ending
    pos = 0.0
    for a, b in runs:
        i0 = int(a * B); i1 = min(len(x), int(b * B)); p = int(pos * B); g = x[i0:min(len(x), i1 + f)].copy()
        if pos > 0: g[:f] *= up
        if i1 + f <= len(x) and i1 < len(x): g[-f:] *= up[::-1]
        g = g[:len(out) - p]; out[p:p + len(g)] += g; pos += b - a
    if len(end):
        p = int(pos * B); g = end.copy(); g[:f] *= up; g = g[:len(out) - p]; out[p:p + len(g)] += g
    return out[:n]


def pick(lib, mood, secs, pace, files, tunes, previous):
    """(samples, entry). files / tunes = already used in this video, previous = last video's files"""
    if mood not in CANON: raise SystemExit(f'unknown mood {mood}; use one of {", ".join(MOODS)}')
    want = CANON[mood]
    ok = [e for e in lib['tracks'] if CANON.get(e['mood']) == want and (not pace or pace_of(e['bpm']) == pace)
          and e['file'] not in files and e['file'] not in previous and e['tune'] not in tunes]
    if not ok:
        raise SystemExit(f'no unused {want} track (pace {pace or "any"}). Tracks are never repeated inside a video or from the previous one: choose a neighbour mood that '
                         'also suits the line, leave this block out, or compose a new track with music/studio (see references/MUSIC.md), then run again')
    e = min(ok, key=lambda e: sum(e['file'] in v for v in lib['used'].values()))
    return fit(decode(os.path.join(LIB, e['file'])), int(secs * SR), e), e


def write_audio(x, path, extra=()):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', *extra, path],
                   input=x.astype(np.float32).tobytes(), check=True)


def check(plan, total):
    bad = []
    prev = 0
    for p in sorted(plan):
        a, b, mood = p[:3]
        if a < NO_MUSIC_BEFORE: bad.append(f'{a:.1f}s: no music in the first {NO_MUSIC_BEFORE:.0f} s')
        if b - a < MIN_LEN - 0.01: bad.append(f'{a:.1f}-{b:.1f}s: shorter than {MIN_LEN:.0f} s')
        if b > total + 0.05: bad.append(f'{a:.1f}-{b:.1f}s: runs past the video end')
        if a < prev - 0.01: bad.append(f'{a:.1f}s: overlaps the previous block')
        if mood not in CANON: bad.append(f'unknown mood {mood}')
        prev = b
    used = sum(p[1] - p[0] for p in plan)
    if used > MAX_SHARE * total + 0.05: bad.append(f'music is {used / total * 100:.0f}% of the video; maximum {MAX_SHARE * 100:.0f}%')
    return bad, used


def mix(plan_file, voice_file, out_file, video):
    work = use(copy=True)
    plan = json.load(open(plan_file)); v = decode(voice_file); total = len(v) / SR
    bad, used = check(plan, total)
    if bad: raise SystemExit('MUSIC PLAN REJECTED:\n  ' + '\n  '.join(bad))
    env = np.sqrt(np.convolve(v[:, 0] ** 2, np.ones(2205) / 2205, 'same'))
    if not (env > .02).any(): raise SystemExit('voice file is silent')
    vr = np.sqrt((v[env > .02] ** 2).mean())
    lib = load_library()
    base = lambda n: n.split('#')[0]
    others = [n for n in lib['videos'] if n != video]
    same = [n for n in others if base(n) == base(video)]            # the other section of this video
    before = [n for n in others if base(n) != base(video)]
    last = [n for n in before if base(n) == base(before[-1])] if before else []
    previous = {f for n in same + last for f in lib['used'].get(n, [])}
    mine = {f for n in same for f in lib['used'].get(n, [])}
    out = v.copy(); files, tunes = [], [e['tune'] for e in lib['tracks'] if e['file'] in mine]
    for p in sorted(plan):
        a, b, mood = p[:3]
        pace = p[3] if len(p) > 3 else None
        m, e = pick(lib, mood, b - a, pace, files, tunes, previous)
        files.append(e['file']); tunes.append(e['tune'])
        print(f'{a:7.1f} - {b:6.1f} s  {mood:19s} {e["file"]}')
        m = m / (np.sqrt((m ** 2).mean()) + 1e-9)
        i = int(a * SR); k = min(len(m), len(out) - i); f = min(SR, k // 2)
        g = np.ones(k); g[:f] = np.linspace(0, 1, f); g[-f:] = np.minimum(g[-f:], np.linspace(1, 0, f))
        out[i:i + k] += m[:k] * g[:, None] * vr * LEVEL
    out *= min(1, .97 / np.abs(out).max())
    write_audio(out, out_file)
    # only after the mix worked: remember what this video used
    lib['videos'] = others + [video]; lib['used'][video] = files
    save_library(lib)
    print(f'music {used:.0f} s of {total:.0f} s = {used / total * 100:.0f}% (max {MAX_SHARE * 100:.0f}%), level 20% of voice')
    print(f'Record saved in {work}. Before delivering: music.py save')


if __name__ == '__main__':
    if len(sys.argv) >= 6 and sys.argv[1] == 'mix': mix(*sys.argv[2:6])
    elif sys.argv[1:] == ['check']: print('music library ready:', use())
    elif sys.argv[1:] == ['save']: save_to_github()
    elif sys.argv[1:] == ['list']:
        use()
        for e in load_library()['tracks']: print(f'{e["mood"]:19s} {pace_of(e["bpm"]):6s} {e["bpm"]:4d} bpm  {e["file"]}')
    else: print(__doc__)
