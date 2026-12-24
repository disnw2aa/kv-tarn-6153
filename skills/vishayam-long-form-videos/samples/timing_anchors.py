"""Timing recipe: rough ASR starts + silence boundaries -> hand anchors per script line.
1) ffmpeg -i voice.wav -af silencedetect=noise=-35dB:d=0.3 -f null - 2> sil.txt   (sentence ends = pauses >= 0.3-0.7 s)
2) faster-whisper 'base', language ta, 25 s chunks, no_repeat_ngram_size=3 -> segment starts (text is poor, starts are a rough anchor)
3) Match each script line to the next silence boundary near its ASR start; write line start times by hand.
4) Build lines.json: {"lines":[{"i":0,"text":"...","t0":0.0,"t1":6.7}, ...]}, last t1 = audio length.
"""
import json, re, subprocess
def silences(wav, noise='-35dB', d=0.3):
    out = subprocess.run(['ffmpeg', '-i', wav, '-af', f'silencedetect=noise={noise}:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return list(zip(st, en))
def build(texts, starts, total):
    return {'lines': [{'i': i, 'text': t, 't0': starts[i], 't1': (starts[i + 1] if i + 1 < len(starts) else total)} for i, t in enumerate(texts)]}
