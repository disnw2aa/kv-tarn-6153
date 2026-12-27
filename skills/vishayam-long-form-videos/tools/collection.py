#!/usr/bin/env python3
"""The two collections on GitHub (user rule 2026-12-27): every fresh infographic and 2D scene made for a video is saved there without asking.
  python tools/collection.py list [words]                          saved 2D scenes (infographics: tools/infographic.py list)
  python tools/collection.py take NAME                             copy a saved 2D scene into this folder, then change its numbers, words and clothes to the script line
  python tools/collection.py info spec.json "what it is for" "its data"  [--ok]     add a fresh design: <spec>.js + <spec>.json (EXAMPLE numbers and words)
  python tools/collection.py 2d scene.js "what the line is about"  [--ok]           add a fresh 2D scene
  python tools/collection.py save "what is new"                    upload both collections (needs add_repo with access push)
Without --ok it only shows the words and numbers inside: READ them. The repo is public: no line of his script, no name of a real person or company, no real
numbers of an unpublished video; put sample words in a copy first. A name that is already there is never overwritten."""
import datetime, json, os, pathlib, re, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import github_repo as gh
MARK = '// NEW DESIGNS ABOVE THIS LINE'


def repo():
    d = pathlib.Path(gh.folder())
    if not (d / '.git').is_dir(): raise SystemExit('no GitHub copy here: run "python tools/github_repo.py get" first')
    return d


def load(f): return json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}


def store(f, d): f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def lists(d):
    """LIST.md of both folders, for reading on GitHub"""
    a, b = load(d / 'infographics/infographics.json'), load(d / '2d-scenes/scenes.json')
    (d / 'infographics/LIST.md').write_text('# Infographic designs (' + str(len(a)) + ')\nAll in one file: `infographics.js`. Data and an example of each: `infographics.json`.\n\n| Design | Use it for | Added |\n|---|---|---|\n'
                                            + ''.join(f"| {k} | {v['use']} | {v['added']} |\n" for k, v in a.items()), encoding='utf-8')
    (d / '2d-scenes').mkdir(exist_ok=True)
    (d / '2d-scenes/LIST.md').write_text('# 2D scenes (' + str(len(b)) + ')\nOne file per scene.\n\n| Scene | The line is about | Seconds | Added |\n|---|---|---|---|\n'
                                         + ''.join(f"| {k} | {v['use']} | {v['seconds']} | {v['added']} |\n" for k, v in b.items()), encoding='utf-8')


def look(text, ok, spec=None):
    """the words a viewer could read in it; Tamil is always refused (it is his script)"""
    if re.search('[\u0b80-\u0bff]', text): raise SystemExit('PROBLEM: there is Tamil text inside. The collection holds only sample words in English')
    words = sorted({w for q in re.findall(r"'([^'\n]*)'|\"([^\"\n]*)\"", text) for w in q if re.search(r'[A-Z]{3}|\d{3}|\s', w) and not re.match(r'^(#|rgba?\()', w)})
    if spec: words.append('data: ' + json.dumps(spec, ensure_ascii=False))
    print('words and numbers inside:\n  ' + '\n  '.join(words))
    if not ok: raise SystemExit('Nothing saved yet. Only sample words and example numbers? Then run it again with --ok')


def main():
    a = [q for q in sys.argv[1:] if q != '--ok']; ok = '--ok' in sys.argv; today = datetime.date.today().isoformat()
    if not a or a[0] not in ('list', 'take', 'info', '2d', 'save'): raise SystemExit(__doc__)
    d = repo(); scenes = d / '2d-scenes/scenes.json'
    if a[0] == 'list':
        w = [q for q in re.findall(r'[a-z]+', ' '.join(a[1:]).lower()) if len(q) > 2]
        for k, v in load(scenes).items():
            if not w or any(q in (k + ' ' + v['use']).lower() for q in w): print(f"{k}: {v['use']} ({v['seconds']} s)")
    elif a[0] == 'take':
        src = d / '2d-scenes' / (a[1] + '.js')
        if not src.exists(): raise SystemExit('no such scene: ' + a[1])
        if os.path.exists(src.name): raise SystemExit(src.name + ' is already in this folder')
        shutil.copy(src, '.'); print('->', src.name, ' now change numbers, words, clothes and beats to the script line')
    elif a[0] == 'info' and len(a) == 4:
        sp = pathlib.Path(a[1]); js = sp.with_suffix('.js')
        if not js.exists(): raise SystemExit(f'{js} is missing: only a fresh design is added, not new data for an old one')
        spec = json.loads(sp.read_text(encoding='utf-8')); code = js.read_text(encoding='utf-8').strip(); t = spec['type']; bk = load(d / 'infographics/infographics.json'); f = d / 'infographics/infographics.js'
        if t in bk: raise SystemExit(f'{t} is already in the collection: give the fresh design its own type name')
        if not re.search(r'\b' + re.escape(t) + r'\s*:\s*\{', code): raise SystemExit(f'{js} does not define the type {t}')
        look(code + json.dumps(spec, ensure_ascii=False), ok, spec)
        for k in ('at', 'total_at', 'dur'): spec.pop(k, None)
        spec['example'] = True; old = f.read_text(encoding='utf-8'); assert old.count(MARK) == 1
        f.write_text(old.replace(MARK, f'// {t}, {today}\n{code}\n{MARK}'), encoding='utf-8')
        bj = d / 'infographics/infographics.json'; was = bj.read_text(encoding='utf-8'); bk[t] = dict(use=a[2], data=a[3], heading='', sub='', example=spec, added=today); store(bj, bk)
        r = subprocess.run([sys.executable, str(HERE / 'infographic.py'), 'test'], capture_output=True, text=True)      # every design, the new one too
        if r.returncode or f'\n{t} ok' not in r.stdout or 'PROBLEM' in r.stdout:
            f.write_text(old, encoding='utf-8'); bj.write_text(was, encoding='utf-8'); raise SystemExit('PROBLEM: it does not draw cleanly, nothing was saved: ' + (r.stdout + r.stderr).strip()[-300:])
        lists(d); print('added:', t, '(upload it with: save)')
    elif a[0] == '2d' and len(a) == 3:
        p = pathlib.Path(a[1]); code = p.read_text(encoding='utf-8'); bk = load(scenes)
        if p.stem in bk or p.stem == 'cast': raise SystemExit(p.stem + ' is already taken: give the scene its own name')
        code = re.sub(r"say:\s*('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")", lambda m: 'say:' + json.dumps(a[2]), code, count=1)      # never his script line
        cast = p.with_name('cast.js')
        if code.startswith('// kit: people') and cast.exists(): h, _, b = code.partition('\n'); code = h + '\n' + cast.read_text(encoding='utf-8').strip() + '\n' + b
        m = re.search(r'\bDUR\s*=\s*([\d.]+)', code)
        if not m: raise SystemExit('PROBLEM: no DUR in the scene')
        look(code, ok); out = d / '2d-scenes' / p.name; out.parent.mkdir(exist_ok=True); out.write_text(code, encoding='utf-8')
        bk[p.stem] = dict(use=a[2], seconds=float(m[1]), kit='people' if code.startswith('// kit: people') else 'story', added=today); store(scenes, bk); lists(d); print('added:', p.stem, '(upload it with: save)')
    elif a[0] == 'save' and len(a) == 2:
        lists(d); print('uploaded to GitHub' if gh.push(['infographics', '2d-scenes'], a[1]) else 'nothing new to upload')
    else: raise SystemExit(__doc__)


if __name__ == '__main__': main()
