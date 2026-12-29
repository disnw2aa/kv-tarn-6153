#!/usr/bin/env python3
"""safe_render.py --audio final_audio.wav --out final.mp4   (run inside the project's engine folder)

Renders plan.py in chunks, checks every chunk, retries a failed one, joins only when all are good.
Run the same command again after a stop or failure: good chunks are reused, the rest are rendered.
A chunk is reused only if code, pictures, clips, timings and settings are unchanged since it was made.
Set CHAR / PLACEMENT / HOOK_CLIP / HOSTTIME / SECTION / OPENING_STYLE in the environment as for plan.py.
Estimate: python safe_render.py --estimate SECONDS   minutes for that much video, from the speed of the last render in this project
(saved in ../render_speed.json), or 1.5 min per video minute before anything was measured.
Long renders: setsid nohup python safe_render.py ... > render.log 2>&1 &   then wait for OUT.done or OUT.failed
"""
import argparse, fcntl, hashlib, json, math, os, shutil, subprocess, sys, time

FPS = 24
SKIP_DIRS = {'__pycache__', 'qa_out', 'seg', 'node_modules'}
SKIP_EXT = ('.mp4', '.log', '.done', '.failed', '.pyc', '.part', '.lock')
ENV_KEYS = ('CHAR', 'PLACEMENT', 'HOOK_CLIP', 'M3_WAV', 'PROFILE', 'HOSTTIME', 'SECTION', 'OPENING_STYLE')


def fingerprint(roots, files, skip):
    """Hash of everything that can change a rendered frame (path + size + modified time)."""
    h = hashlib.sha256()
    for k in ENV_KEYS:
        h.update(f'{k}={os.environ.get(k, "")};'.encode())
    for root in roots:
        for d, dirs, names in os.walk(root):
            dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS and os.path.join(d, x) not in skip)
            for n in sorted(names):
                p = os.path.join(d, n)
                if n.endswith(SKIP_EXT) or p in skip or not os.path.isfile(p):
                    continue
                s = os.stat(p)
                h.update(f'{p}|{s.st_size}|{s.st_mtime_ns};'.encode())
    for p in files:
        if os.path.isfile(p):
            with open(p, 'rb') as f:
                h.update(hashlib.sha256(f.read()).digest())
    return h.hexdigest()


def frames_in(path):
    """Number of video frames in a finished file, or -1 if it is missing or broken."""
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries',
                        'stream=nb_read_packets', '-of', 'csv=p=0', path], capture_output=True, text=True)
    try:
        return int(r.stdout.strip().strip(',')) if r.returncode == 0 else -1
    except ValueError:
        return -1


def good(chunk, fp):
    try:
        m = json.load(open(chunk['meta']))
    except (OSError, ValueError):
        return False
    return (m.get('fp') == fp and m.get('a') == chunk['a'] and m.get('b') == chunk['b']
            and frames_in(chunk['mp4']) == chunk['b'] - chunk['a'])


def render(chunks, fp, jobs, work):
    """Render the given chunks, at most `jobs` at once. Returns the ones that failed."""
    queue, running, failed = list(chunks), [], []
    while queue or running:
        while queue and len(running) < jobs:
            c = queue.pop(0)
            tmp = os.path.join(work, f'{c["name"]}.{os.getpid()}.tmp.mp4')
            log = open(os.path.join(work, f'{c["name"]}.log'), 'w')
            # plan.py takes seconds and does int(seconds * 24): +0.5 frame stops rounding down one frame
            cmd = [sys.executable, 'plan.py', 'seg', repr((c['a'] + 0.5) / FPS), repr((c['b'] + 0.5) / FPS), tmp]
            running.append((c, tmp, log, subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)))
        time.sleep(0.5)
        for item in running[:]:
            c, tmp, log, proc = item
            if proc.poll() is None:
                continue
            running.remove(item)
            log.close()
            if proc.returncode == 0 and frames_in(tmp) == c['b'] - c['a']:
                os.replace(tmp, c['mp4'])
                json.dump(dict(fp=fp, a=c['a'], b=c['b']), open(c['meta'], 'w'))
                print(f'{c["name"]} done', flush=True)
            else:
                if os.path.exists(tmp):
                    os.remove(tmp)
                failed.append(c)
                print(f'{c["name"]} FAILED (see {log.name})', flush=True)
    return failed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--audio')
    ap.add_argument('--out')
    ap.add_argument('--estimate', type=float, metavar='SECONDS')
    ap.add_argument('--lines', default='/home/claude/sx/lines.json' if os.path.exists('/home/claude/sx/lines.json') else 'lines.json', help='timing file; its "T" is the video length')
    ap.add_argument('--end', type=float, help='video length in seconds (default: T from --lines)')
    ap.add_argument('--chunks', type=int, help='default: 1 under 1 min, 2 under 2 min, then 4 or more')
    ap.add_argument('--jobs', type=int, help='chunks rendered at the same time')
    ap.add_argument('--work', default='seg', help='chunk folder')
    ap.add_argument('--fresh', action='store_true', help='throw away old chunks and render everything')
    a = ap.parse_args()
    speed_file = os.path.join(os.path.dirname(os.getcwd()), 'render_speed.json')
    if a.estimate:
        rate = json.load(open(speed_file))['min_per_video_min'] if os.path.isfile(speed_file) else None
        print(f'render estimate: {a.estimate / 60 * (rate or 1.5):.0f} min', '(measured in this project)' if rate else '(not measured yet: 1.5 min per video minute)')
        return
    if not a.audio or not a.out:
        ap.error('--audio and --out are needed')

    if not os.path.isfile('plan.py'):
        sys.exit('Run this inside the engine folder (plan.py not found).')
    if not os.path.isfile(a.audio):
        sys.exit(f'Audio not found: {a.audio}')
    out, audio, work = os.path.abspath(a.out), os.path.abspath(a.audio), os.path.abspath(a.work)
    done, bad = out + '.done', out + '.failed'
    for p in (done, bad):
        if os.path.exists(p):
            os.remove(p)

    def fail(msg):
        open(bad, 'w').write(msg + '\n')
        sys.exit(msg)

    if a.fresh and os.path.isdir(work):
        if os.path.basename(work) != 'seg' and not os.path.exists(os.path.join(work, 'safe_render.lock')):
            fail(f'--fresh will not delete {work}: it is not a chunk folder made by this script.')
        shutil.rmtree(work)
    os.makedirs(work, exist_ok=True)
    lock = open(os.path.join(work, 'safe_render.lock'), 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit('Another render is already using this chunk folder.')

    for n_ in os.listdir(work):   # leftovers of a stopped run
        if n_.endswith('.tmp.mp4'):
            os.remove(os.path.join(work, n_))

    total = a.end if a.end else float(json.load(open(a.lines))['T'])
    frames = int(total * FPS)
    if frames < 1:
        fail('Video length is zero.')
    n = a.chunks or (1 if total < 60 else 2 if total < 120 else max(4, math.ceil(total / 150)))
    n = max(1, min(n, frames))
    jobs = max(1, a.jobs or min(n, max(2, (os.cpu_count() or 1) * 2), 4))

    roots = [os.getcwd()]
    pics = '/home/claude/work/engine'
    if os.path.isdir(pics) and os.path.realpath(pics) != os.path.realpath(os.getcwd()):
        roots.append(pics)
    skip = {out, audio, work}
    inputs = [a.lines, os.environ.get('M3_WAV', os.path.join(pics, 'full.wav'))]
    fp = fingerprint(roots, inputs, skip)

    cuts = [round(i * frames / n) for i in range(n + 1)]
    chunks = [dict(name=f'c{i:02d}', a=cuts[i], b=cuts[i + 1], mp4=os.path.join(work, f'c{i:02d}.mp4'),
                   meta=os.path.join(work, f'c{i:02d}.json')) for i in range(n)]
    todo = [c for c in chunks if not good(c, fp)]
    print(f'{total:.1f} s, {n} chunk(s), {n - len(todo)} reused, {len(todo)} to render, {jobs} at once', flush=True)

    t0 = time.time()
    failed = render(todo, fp, jobs, work)
    if failed:
        print('Retrying failed chunk(s) once, one at a time', flush=True)
        failed = render(failed, fp, 1, work)
    if failed:
        fail('Not joined. Failed: ' + ', '.join(c['name'] for c in failed) + '. Fix the error, run the same command again.')
    if fingerprint(roots, inputs, skip) != fp:
        fail('Files changed while rendering, not joined. Run the same command again.')

    lst = os.path.join(work, 'list.txt')
    with open(lst, 'w') as f:
        for c in chunks:
            f.write("file '%s'\n" % c['mp4'].replace("'", "'\\''"))
    tmp = out + '.tmp.mp4'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', audio, '-map', '0:v:0',
                        '-map', '1:a:0', '-t', f'{frames / FPS:.6f}', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', tmp])
    got = frames_in(tmp)
    if r.returncode != 0 or got != frames:
        fail(f'Join failed: expected {frames} frames, got {got}.')
    os.replace(tmp, out)
    open(done, 'w').write('ok\n')
    if len(todo) == n and total >= 100:   # every chunk of a full section was really rendered: remember the speed
        json.dump(dict(min_per_video_min=round((time.time() - t0) / total, 3)), open(speed_file, 'w'))
    print(f'OK {out} ({frames} frames, {(time.time() - t0) / 60:.1f} min)', flush=True)


if __name__ == '__main__':
    main()
