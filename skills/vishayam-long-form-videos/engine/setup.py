"""Run once after unzipping:  python setup.py
Rewrites the hard-coded work folder (/home/claude/work) and the font path so the scripts run on your PC."""
import os, sys, glob
here = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
font = 'C:/Windows/Fonts/arialbd.ttf' if os.name == 'nt' else '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'
for f in glob.glob(os.path.join(here, '*.py')) + glob.glob(os.path.join(here, '*.sh')):
    if os.path.basename(f) == 'setup.py': continue
    s = open(f, encoding='utf-8').read(); t = s.replace('/home/claude/work', here).replace('/home/claude/sx', here).replace('/usr/share/fonts/truetype/freefont/FreeSansBold.ttf', font)
    if t != s: open(f, 'w', encoding='utf-8').write(t); print('patched', os.path.basename(f))
print('done. needs: python 3.10+, pip install pillow numpy scipy opencv-python faster-whisper, and ffmpeg on PATH')
