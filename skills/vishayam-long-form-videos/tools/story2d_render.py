#!/usr/bin/env python3
"""Fresh 2D story scenes. One scene = one .js file (see SKILL.md, STORY 2D SCENES).
  python tools/story2d_render.py stills scene.js      6 stills in <scene>_stills.jpg + text bug report
  python tools/story2d_render.py render scene.js      -> engine/clips/k2_<scene>/ (play with clip3d), same checks; HOSTTIME=new in front: full-size frames for full screen
  python tools/story2d_render.py video scene.js       -> <scene>.mp4 full screen sample with quiet sound
  python tools/story2d_render.py mix voice.wav out.wav scene.js@START [...]   adds the quiet scene sounds
"""
import sys, os, base64, json, re, subprocess, tempfile, pathlib, wave
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import mixtext as MT
CHROME = '/usr/bin/google-chrome'; FPS = 24; R = 44100

def is_people(scene): return pathlib.Path(scene).read_text(encoding='utf-8').lstrip().startswith('// kit: people')

def page_html(scene):
    MT.check(re.sub(r"(?s)const LINE=\{.*?\]\]\};?", '', pathlib.Path(scene).read_text(encoding='utf-8')), str(scene)); people = is_people(scene); cast = pathlib.Path(scene).resolve().parent / 'cast.js'       # cast.js = the people of this video, the same in every scene
    kit = (ROOT/'kit2d'/('people.js' if people else 'story_kit.js')).read_text(encoding='utf-8') + ('\n' + cast.read_text(encoding='utf-8') if people and cast.exists() else '') + '\n'
    font = (ROOT/'kit2d/anton.ttf').as_uri()
    return (f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:An;src:url("{font}")}}{MT.css()}body{{margin:0}}</style>'
            '<canvas id="c" width="1920" height="1080"></canvas><script>\n' + MT.js() + kit
            + pathlib.Path(scene).read_text(encoding='utf-8')
            + "\nwindow.meta=()=>({line:typeof LINE=='undefined'?null:LINE,dur:DUR,sfx:typeof SFX=='undefined'?[]:SFX});"
              "window.frame=t=>{window.boxes=[];draw(t);return document.getElementById('c').toDataURL('image/jpeg',.92)};"
              + MT.ready() + ".then(()=>window.ready=true);\n</script>")

def open_page(p, scene):
    from playwright.sync_api import Error
    tmp = pathlib.Path(tempfile.mkdtemp())/'scene.html'; tmp.write_text(page_html(scene), encoding='utf-8')
    b = p.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None, args=['--no-sandbox','--allow-file-access-from-files'])
    pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(tmp.as_uri())
    try: pg.wait_for_function('window.ready', timeout=20000)
    except Error: raise SystemExit(f'scene did not load: {errs}')
    return b, pg

def check_line(line, dur):
    '''the scene must show the script line: who, does, object, feels, 3 ideas, and what happens at which spoken second'''
    if not line: raise SystemExit("PROBLEM: a people scene needs const LINE={say:'the script line in English', who:'', does:'', object:'', feels:'', ideas:['','',''], beats:[[seconds,'what is seen'],...]}")
    miss = [k for k in ('say', 'who', 'does', 'object', 'feels') if not str(line.get(k, '')).strip()]
    if miss: raise SystemExit('PROBLEM: LINE is missing ' + ', '.join(miss))
    if len({str(i).strip().lower() for i in line.get('ideas', []) if str(i).strip()}) < 3: raise SystemExit('PROBLEM: write 3 different ideas in LINE.ideas, the one used first')
    beats = line.get('beats') or []
    if len(beats) < 2 or any(not 0 <= b[0] < dur for b in beats): raise SystemExit(f'PROBLEM: LINE.beats needs 2 or more [second, what is seen] inside the {dur} s of the scene')
    gaps = [b[0] - a[0] for a, b in zip([[0, '']] + beats, beats + [[dur, '']])]
    if max(gaps) > 4: print(f'  CHECK: nothing new happens for {max(gaps):.1f} s: add a beat (every 1.5 to 3 s)')
    print('line:', line['say'], '|', line['who'], '|', line['does'], '|', line['object'], '|', line['feels'])

def check(pg, dur):
    """text cut at the screen edge or two texts on top of each other (fully shown text only)"""
    bad = {}; last = {}
    for i in range(int(dur*4)):
        t = i/4; pg.evaluate(f'frame({t})'); bx = pg.evaluate('window.boxes')
        now = {}
        for k, (s, x0, y0, x1, y1) in enumerate(bx):
            if x0 < 0 or y0 < 0 or x1 > 1920 or y1 > 1080:      # a sign passing with the camera is fine; standing still cut is a bug
                now[s] = (x0, y0)
                if s in last and abs(last[s][0]-x0) < 2 and abs(last[s][1]-y0) < 2: bad.setdefault(f'cut at edge: {s}', t)
            if os.environ.get('HOSTTIME') == 'new' and y0 < 180 and x0 < 1500 and x1 > 420: bad.setdefault('under the scene heading (keep the top 180 px free of text): ' + re.sub(r'[\d,]+', '#', s), t)
            for s2, a0, b0, a1, b1 in bx[k+1:]:
                if x0 < a1 and a0 < x1 and y0 < b1 and b0 < y1: bad.setdefault(f'overlap: {s} / {s2}', t)
        last = now
    for m, t in bad.items(): print(f'  CHECK t={t}: {m}')
    small = pg.evaluate('window.mixProblems?mixProblems():[]')                 # TEXT=mix: words too small or too low for a phone
    for m in small: print('  CHECK:', m)
    bad.update({m: 0 for m in small})
    print('text check:', f'{len(bad)} problem(s)' if bad else 'ok')

def wav_from(events, dur, out):
    a = np.zeros(int(R*dur))
    for t, f, d, g, dec in events:
        x = np.arange(int(d*R))/R; s = min(g, .06)*np.sin(2*np.pi*f*x)*np.exp(-x*dec)*np.minimum(1, x*100); i = int(t*R)
        a[i:i+len(s)] += s[:max(0, len(a)-i)]
    with wave.open(out, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())

def run(mode, scene):
    from playwright.sync_api import sync_playwright
    stem = pathlib.Path(scene).stem
    with sync_playwright() as p:
        b, pg = open_page(p, scene); meta = pg.evaluate('meta()'); dur = meta['dur']
        get = lambda t: base64.b64decode(pg.evaluate(f'frame({t})').split(',')[1])
        check(pg, dur); ts = [round(dur*(i+.6)/6, 2) for i in range(6)]
        if is_people(scene):
            check_line(meta['line'], dur); ts = [min(dur-.05, b[0]+d) for b in meta['line']['beats'] for d in (.12, .7)]      # stills right on the beats
        tmp = tempfile.mkdtemp()
        if mode == 'stills':
            for i, t in enumerate(ts): open(f'{tmp}/{i}.jpg','wb').write(get(t))
            subprocess.run(['ffmpeg','-y','-v','error','-i',f'{tmp}/%d.jpg','-vf',f'scale=640:-1,tile=2x{(len(ts)+1)//2}:padding=6','-frames:v','1',f'{stem}_stills.jpg'], check=True)
            print('->', f'{stem}_stills.jpg  (LOOK at it)')
        else:
            if mode == 'render':
                out = ROOT/f'engine/clips/k2_{stem}'; out.mkdir(parents=True, exist_ok=True); MT.mark(out)
                for f in out.glob('*.jpg'): f.unlink()
                sink = ([] if os.environ.get('HOSTTIME') == 'new' else ['-vf','scale=1068:601,crop=1068:588']) + ['-q:v','3','-start_number','0',str(out/'%04d.jpg')]
            else:
                out = f'{stem}.mp4'; wav_from(meta['sfx'], dur, f'{tmp}/s.wav')
                sink = ['-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-shortest',out]
            extra = ['-i', f'{tmp}/s.wav'] if mode == 'video' else []
            ff = subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-r',str(FPS),'-i','-']+extra+sink, stdin=subprocess.PIPE)
            for i in range(int(dur*FPS)): ff.stdin.write(get(i/FPS))
            ff.stdin.close(); assert ff.wait() == 0; print('->', out)
        b.close()

def mix(voice, out, specs):
    from playwright.sync_api import sync_playwright
    events = []
    with sync_playwright() as p:
        for s in specs:
            scene, start = s.rsplit('@', 1); b, pg = open_page(p, scene)
            events += [[e[0]+float(start)]+e[1:] for e in pg.evaluate('meta()')['sfx']]; b.close()
    dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',voice]))
    tmp = tempfile.mkdtemp(); wav_from(events, dur, f'{tmp}/s.wav')
    subprocess.run(['ffmpeg','-y','-v','error','-i',voice,'-i',f'{tmp}/s.wav','-filter_complex','[0][1]amix=inputs=2:duration=first:normalize=0',out], check=True)
    print('->', out)

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 2 and a[0] in ('stills','render','video'): run(*a)
    elif len(a) > 3 and a[0] == 'mix': mix(a[1], a[2], a[3:])
    else: print(__doc__)
