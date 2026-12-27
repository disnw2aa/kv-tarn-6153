#!/usr/bin/env python3
"""The GitHub repo that holds the presenter characters, the music, the infographic and 2D scene collections, the newest copy of this skill and its old versions.
   python tools/github_repo.py get                 download it, or bring it up to date (about 2 s), and compare skill versions
   python tools/github_repo.py save "what changed" upload changes made in characters/, music/, infographics/ and 2d-scenes/
Folder used: $ASSETS_DIR, else /home/claude/kv-tarn-6153 (or ~/kv-tarn-6153). Reading needs no login.
Saving needs push access: call the add_repo tool (owner disnw2aa, repo kv-tarn-6153, access push) first."""
import os, subprocess, sys
OWNER, REPO = 'disnw2aa', 'kv-tarn-6153'
URL = os.environ.get('GITHUB_REPO_URL') or f'https://github.com/{OWNER}/{REPO}'      # the variable is only for tests
SKILL = 'vishayam-long-form-videos'
HERE = os.path.dirname(os.path.abspath(__file__))
WANTED = ['characters', 'music', 'infographics', '2d-scenes', 'records', 'skills/' + SKILL]          # old-versions/ is not downloaded for videos
_fresh = False
REF = '+refs/heads/main:refs/remotes/origin/main'            # named in full: some clones have no fetch rule of their own


def folder():
    if os.environ.get('ASSETS_DIR'): return os.path.abspath(os.environ['ASSETS_DIR'])
    base = '/home/claude' if os.path.isdir('/home/claude') else os.path.expanduser('~')
    return os.path.join(base, REPO)


def git(*a, ok=False, cwd=None):
    r = subprocess.run(['git', *a], cwd=cwd or folder(), capture_output=True, text=True)
    if r.returncode and not ok: raise RuntimeError(f'git {a[0]}: ' + r.stderr.strip()[-400:])
    return r


def version_of(skill_dir):
    p = os.path.join(skill_dir, 'VERSION')
    return open(p).read().strip() if os.path.exists(p) else '1.1'


def get():
    """path of the repo, up to date. Local changes that are not uploaded yet are never thrown away."""
    global _fresh
    d = folder()
    if _fresh: return d
    if not os.path.isdir(os.path.join(d, '.git')):
        if os.path.isdir(os.path.join(d, 'characters')) and os.path.isdir(os.path.join(d, 'music')):
            _fresh = True; return d                          # an unzipped copy the user attached
        try:
            git('clone', '-q', '--filter=blob:none', '--no-checkout', URL, d, cwd=os.path.dirname(d))
            git('sparse-checkout', 'set', *WANTED); git('checkout', '-q', 'main')
        except RuntimeError as e:
            raise SystemExit(f'Could not download {URL} ({e}).\nCall the add_repo tool for {OWNER}/{REPO} and run this again. If it still fails, tell the user in '
                             'one line and ask him to attach the repo zip (GitHub: Code > Download ZIP); unzip it and set ASSETS_DIR to that folder.')
    else:
        try:
            git('fetch', '-q', 'origin', REF); git('merge', '-q', '--ff-only', 'origin/main')
        except RuntimeError as e:
            print(f'WARNING: using the copy already here, it could not be brought up to date ({e})', file=sys.stderr)
    _fresh = True
    return d


def push(paths, message):
    """commit only these paths and upload them; True if something was uploaded"""
    git('add', '-A', '-f', '--sparse', '--', *paths)
    if git('diff', '--cached', '--quiet', ok=True).returncode: git('commit', '-q', '-m', message)     # 1 = something changed
    elif not git('rev-list', 'origin/main..HEAD').stdout.strip(): return False
    r = git('push', '-q', 'origin', 'HEAD:main', ok=True)
    if r.returncode:                                          # another chat saved something first
        try: git('pull', '-q', '--rebase', 'origin', 'main')
        except RuntimeError as e:
            git('rebase', '--abort', ok=True)
            raise SystemExit(f'NOT UPLOADED: GitHub has other changes in the same files. Compare them by hand, never force. ({e})')
        r = git('push', '-q', 'origin', 'HEAD:main', ok=True)
        if r.returncode:
            raise SystemExit(f'NOT UPLOADED: call the add_repo tool for {OWNER}/{REPO} with access "push", then run the same command again. ({r.stderr.strip()[-300:]})')
    git('fetch', '-q', 'origin', REF)
    if git('rev-parse', 'HEAD').stdout != git('rev-parse', 'origin/main').stdout: raise SystemExit('NOT UPLOADED: GitHub does not show the new commit')
    return True


if __name__ == '__main__':
    if sys.argv[1:] == ['get']:
        d = get(); print('ready:', d)
        mine, newest = version_of(os.path.dirname(HERE)), version_of(os.path.join(d, 'skills', SKILL))
        print(f'skill version: this one {mine}, GitHub {newest}')
        if mine != newest: print(f'DIFFERENT: tell the user in one line that Claude has {mine} but GitHub has {newest}, and ask which one to use')
    elif len(sys.argv) == 3 and sys.argv[1] == 'save':
        d = folder()
        if not os.path.isdir(os.path.join(d, '.git')): raise SystemExit('no GitHub copy here: run "get" first')
        print('uploaded to GitHub' if push([p for p in ('characters', 'music', 'infographics', '2d-scenes') if os.path.isdir(os.path.join(d, p))], sys.argv[2]) else 'nothing new to upload')
    else: raise SystemExit(__doc__)
