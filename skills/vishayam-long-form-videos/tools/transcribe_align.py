"""transcribe_align.py full.wav script.txt lines.json [model=tiny]
Fast Whisper (faster-whisper, word timestamps) + script alignment -> per-line start times.
1) transcribe with word timestamps; 2) map script characters to audio time by matching word-time progress to
cumulative script length inside each Whisper segment; 3) snap each line start to the nearest pause (silencedetect) within 0.8 s."""
import sys, json, subprocess, re, numpy as np
from faster_whisper import WhisperModel
wav, scr, out = sys.argv[1], sys.argv[2], sys.argv[3]; size = sys.argv[4] if len(sys.argv) > 4 else 'tiny'
L = [l.strip() for l in open(scr, encoding='utf-8') if l.strip()]
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav]))
log = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-35dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True).stderr
sil = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', log)]
m = WhisperModel(size, device='cpu', compute_type='int8')
segs, _ = m.transcribe(wav, language='ta', word_timestamps=True, vad_filter=True)
words = [(w.start, w.end, len(w.word.strip())) for s in segs for w in (s.words or [])]
# audio progress curve: cumulative recognised characters vs time, rescaled to the script's character count
tt = np.array([0.0] + [w[1] for w in words] + [dur]); cc = np.cumsum([0] + [w[2] for w in words] + [0]).astype(float)
cc = cc / max(cc[-1], 1) * sum(len(x) for x in L)
starts, acc = [], 0
for x in L:
    t = float(np.interp(acc, cc, tt)); near = min(sil, key=lambda s: abs(s - t)) if sil else t
    starts.append(round(near if abs(near - t) < 0.8 else t, 2)); acc += len(x)
for i in range(1, len(starts)): starts[i] = max(starts[i], starts[i - 1] + 0.6)
json.dump({'T': dur, 'lines': [{'i': i, 'text': x, 't0': starts[i], 't1': starts[i + 1] if i + 1 < len(L) else dur} for i, x in enumerate(L)]}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('lines', len(L), 'dur', dur)
