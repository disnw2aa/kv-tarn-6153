"""subscribe_sfx.py OUT.wav T0 [T0 ...]  -> small sounds for the subscribe animation (whoosh in, click+pop on Subscribe, click+bell ding).
Each T0 is where a subscribe clip starts in the video (seconds); pass END:T0 for the ending version. Mix the result into final_audio.wav
at about 20-30% of the voice level (or add these cues to sfx.py)."""
import sys, wave, numpy as np
from scipy.signal import lfilter
sr = 44100
args = sys.argv[2:]; T = max(float(a.split(':')[-1]) for a in args) + 7
y = np.zeros(int(sr * T)); tt = lambda d: np.arange(int(sr * d)) / sr
def add(t0, s): i = int(t0 * sr); n = min(len(s), len(y) - i); y[i:i + n] += s[:n]
def click(): t = tt(.05); return .5 * np.random.default_rng(1).normal(0, 1, len(t)) * np.exp(-t * 140) + .4 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90)
def pop(): t = tt(.18); f = 500 + 900 * np.exp(-t * 30); return .45 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 22)
def ding(): t = tt(1.2); return .3 * (np.sin(2 * np.pi * 1320 * t) + .5 * np.sin(2 * np.pi * 2640 * t) + .25 * np.sin(2 * np.pi * 3960 * t)) * np.exp(-t * 3.5)
def swoosh(): t = tt(.45); n = lfilter([1], [1, -.97], np.random.default_rng(2).normal(0, 1, len(t))); n /= np.abs(n).max(); return .12 * n * np.sin(np.pi * t / .45)
for a in args:
    end = a.startswith('END:'); off = float(a.split(':')[-1]); t1 = 1.7 if end else 2.3; t2 = t1 + 1.25
    add(off + .1, swoosh()); add(off + t1 - .8, .7 * swoosh()); add(off + t1, click()); add(off + t1 + .03, pop()); add(off + t2, click()); add(off + t2 + .02, ding())
d = (np.clip(y, -1, 1) * 32767 * .8).astype(np.int16)
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(d.tobytes()); w.close()
