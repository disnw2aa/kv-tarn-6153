"""align_words.py full.wav script.txt align.json : time of every script word (main tool since 2027-01-02).
TinyASR first (tiny_words.py, seconds). If it fails, or a big piece of the script is not heard, ctc_align.py (the old exact aligner) does the work by itself. Same file format. STT=whisper in front forces the old one."""
import sys, os, re, json, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); wav, scr, out = sys.argv[1:4]
try:
    import tiny_words as tw
    L = [l.strip() for l in open(scr, encoding='utf-8') if l.strip()]; S = [w for l in L for w in l.split()]; R = tw.timed(wav, S); T = len(tw.load(wav)) / 16000; lines = []; k = 0
    for i, l in enumerate(L):
        ws = [dict(w=w, t0=R[k + j][0], t1=R[k + j][1]) for j, w in enumerate(l.split())]; k += len(ws); lines.append(dict(i=i, text=l, t0=ws[0]['t0'], t1=ws[-1]['t1'], words=ws))
    json.dump(dict(T=T, lines=lines), open(out, 'w', encoding='utf-8'), ensure_ascii=False); print('made with: TinyASR')
    for x in lines[:6] + lines[-3:]: print(x['i'], x['t0'], x['t1'], x['text'][:40])
except Exception as e:
    print('TinyASR did not work:', e, '-> ctc_align.py, the old tool', flush=True)
    try: import ctc_forced_aligner
    except ImportError:
        for a in (['setuptools==68.2.2', 'wheel', 'unidecode'], ['--no-build-isolation', 'ctc-forced-aligner']): subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', *a], check=True)
    os.makedirs('/home/claude/models', exist_ok=True); sys.exit(subprocess.run([sys.executable, H + '/ctc_align.py', wav, scr, out]).returncode)
