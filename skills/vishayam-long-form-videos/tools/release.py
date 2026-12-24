#!/usr/bin/env python3
"""Finish an update of this skill: back up the old version, number the new one, fill the record sheet, upload, build the file to send.
   python tools/release.py diff NEW_FOLDER          what really changed against the version on GitHub (read it before filling the record)
   python tools/release.py publish NEW_FOLDER OUT_FOLDER --added "..." --changed "..." --removed "..." --why "..."
NEW_FOLDER = an edited copy of the skill, named vishayam-long-form-videos. Write "Nothing" where nothing was added, changed or removed.
Numbers go 1.1, 1.2 ... 1.9, 2, 2.1 ... 2.9, 3. An old backup or an old row is never overwritten."""
import argparse, csv, datetime, difflib, os, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import github_repo as gh
FIELDS = ['Version', 'Date', 'Added', 'Changed', 'Removed', 'Why', 'Files changed', 'Backup file']
SKIP = ('__pycache__', '.git')


def next_version(v):
    big, _, small = v.partition('.')
    n = int(small or 0) + 1
    return str(int(big) + 1) if n > 9 else f'{big}.{n}'


def files(root):
    return {os.path.relpath(os.path.join(d, f), root) for d, ds, fs in os.walk(root) if not any(s in d.split(os.sep) for s in SKIP)
            for f in fs if not f.endswith('.pyc')}


def compare(old, new):
    a, b = files(old), files(new)
    rd = lambda r, f: open(os.path.join(r, f), 'rb').read()
    return sorted(b - a), sorted(f for f in a & b if f != 'VERSION' and rd(old, f) != rd(new, f)), sorted(a - b)


def pack(root, out):
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(files(root)): z.write(os.path.join(root, f), os.path.join(gh.SKILL, f))
    return out


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ('diff', 'publish'): raise SystemExit(__doc__)
    new = os.path.abspath(sys.argv[2])
    if not os.path.exists(os.path.join(new, 'SKILL.md')): raise SystemExit(new + ' has no SKILL.md')
    repo = gh.get(); cur = os.path.join(repo, 'skills', gh.SKILL)
    added, changed, removed = compare(cur, new)
    if sys.argv[1] == 'diff':
        for t, l in (('NEW FILE', added), ('CHANGED', changed), ('REMOVED FILE', removed)):
            for f in l: print(f'{t}: {f}')
        for f in changed:
            try: x, y = (open(os.path.join(r, f), encoding='utf-8').read().splitlines() for r in (cur, new))
            except UnicodeDecodeError: continue
            print(f'\n--- {f}'); print('\n'.join(l for l in difflib.unified_diff(x, y, lineterm='', n=0) if not l.startswith(('---', '+++', '@@'))))
        return
    p = argparse.ArgumentParser()
    p.add_argument('out')
    for k in ('added', 'changed', 'removed', 'why'): p.add_argument('--' + k, required=True)
    a = p.parse_args(sys.argv[3:])
    if not all(getattr(a, k).strip() for k in ('added', 'changed', 'removed', 'why')): raise SystemExit('fill every column; write "Nothing" where it is nothing')
    if not (added or changed or removed): raise SystemExit('nothing changed: no new version')
    if gh.git('status', '--porcelain').stdout.strip(): raise SystemExit('the GitHub copy has changes that are not uploaded: save them first (github_repo.py save)')
    start = gh.git('rev-parse', 'HEAD').stdout.strip()
    gh.git('sparse-checkout', 'disable')                     # the old versions are needed now
    box = os.path.join(repo, 'old-versions'); sheet = os.path.join(box, 'version-records.csv')
    rows = list(csv.DictReader(open(sheet, encoding='utf-8', newline='')))
    old_v = gh.version_of(cur); new_v = next_version(old_v)
    if rows[-1]['Version'] != old_v: raise SystemExit(f'the sheet ends at {rows[-1]["Version"]} but the skill on GitHub is {old_v}: check before going on')
    backup = os.path.join(box, f'long-form-{old_v}.skill')
    if os.path.exists(backup): raise SystemExit(backup + ' is already there: never overwrite a backup')
    pack(cur, backup)
    with zipfile.ZipFile(backup) as z:
        if z.testzip() or len(z.namelist()) != len(files(cur)): raise SystemExit('the backup is not good, nothing was replaced')
    open(os.path.join(new, 'VERSION'), 'w').write(new_v + '\n')
    shutil.rmtree(cur); shutil.copytree(new, cur, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.git'))
    ist = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
    note = '; '.join(f'{t}: {", ".join(l)}' for t, l in (('new', added), ('changed', changed), ('removed', removed)) if l)
    with open(sheet, 'a', encoding='utf-8', newline='') as f:
        csv.DictWriter(f, FIELDS, lineterminator='\n').writerow(dict(zip(FIELDS, (new_v, ist.strftime('%d-%m-%Y'), a.added, a.changed, a.removed, a.why, note,
                                                             f'long-form-{new_v}.skill (made at the next update)'))))
    try: gh.push(['skills/' + gh.SKILL, 'old-versions'], f'Long-form skill {new_v}')
    except (SystemExit, RuntimeError) as e:                   # put the local copy back, so the same command can simply run again
        gh.git('reset', '-q', '--hard', start); raise SystemExit(f'NOT PUBLISHED, nothing was lost. {e}')
    os.makedirs(a.out, exist_ok=True)
    print(f'backup: long-form-{old_v}.skill | new version: {new_v} | uploaded to GitHub')
    print('send this file:', pack(new, os.path.join(a.out, gh.SKILL + '.skill')))


if __name__ == '__main__': main()
