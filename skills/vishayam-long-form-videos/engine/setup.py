"""Run once after unzipping:  python setup.py
Rewrites the hard-coded work folder (/home/claude/work) and the font path so the scripts run on your PC."""
import os, sys, glob
here = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
font = 'C:/Windows/Fonts/arialbd.ttf' if os.name == 'nt' else '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'
for f in glob.glob(os.path.join(here, '*.py')) + glob.glob(os.path.join(here, '*.sh')):
    if os.path.basename(f) == 'setup.py': continue
    s = open(f, encoding='utf-8').read(); t = s.replace('/home/claude/work', here).replace('/home/claude/sx', here).replace('/usr/share/fonts/truetype/freefont/FreeSansBold.ttf', font)
    if t != s: open(f, 'w', encoding='utf-8').write(t); print('patched', os.path.basename(f))
link = os.path.join(here, 'engine')          # some paths end in engine/engine: point them back here
if os.name != 'nt' and not os.path.lexists(link): os.symlink('.', link)
os.makedirs(os.path.join(here, 'tiles2'), exist_ok=True)
if not os.path.exists(os.path.join(here, 'full.wav')): print('still needed here: full.wav (the voice), lines.json (the timing)')
print('done. needs: python 3.10+, pip install pillow numpy scipy opencv-python faster-whisper, and ffmpeg on PATH')
