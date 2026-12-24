"""Bring the presenter pictures from the separate vishayam-characters skill into the engine folder.
   python tools/get_characters.py engine            copy every character into engine/ (run once per project folder)
   python tools/get_characters.py --picker          print the path of the character picture to show the user
Looks next to this skill, in the usual skill folders, then in $CHARACTERS_DIR. Exit code 1 = the skill is not there."""
import glob, json, os, shutil, sys
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
places = [os.environ.get('CHARACTERS_DIR', ''), os.path.join(here, '..', '..', 'vishayam-characters'),
          *glob.glob(os.path.expanduser('~/.claude/skills/**/vishayam-characters'), recursive=True), *glob.glob('/mnt/skills/**/vishayam-characters', recursive=True)]
root = next((os.path.abspath(p) for p in places if p and os.path.isdir(os.path.join(p, 'characters'))), None)
if len(sys.argv) != 2: raise SystemExit(__doc__)
if not root:
    raise SystemExit('vishayam-characters skill not found. Ask the user to save / turn on that skill, or to attach vishayam-characters.skill, unzip it and set CHARACTERS_DIR to its folder.')
if sys.argv[1] == '--picker':
    print(os.path.join(root, 'character_picker.png')); sys.exit()
out = sys.argv[1]
if not os.path.exists(os.path.join(out, 'engine.py')): raise SystemExit(out + ' is not an engine folder')
for ch in sorted(os.listdir(os.path.join(root, 'characters'))):
    src = os.path.join(root, 'characters', ch)
    if os.path.isdir(src): shutil.copytree(src, out, dirs_exist_ok=True); print('ready:', ch)
for idx in glob.glob(os.path.join(out, '*', 'faces_sheet.json')):   # small face pictures are stored as one sheet: cut them apart again
    sheet = Image.open(idx[:-5] + '.png')
    for name, box in json.load(open(idx)).items(): sheet.crop(box).save(os.path.join(os.path.dirname(idx), name))
    sheet.close(); os.remove(idx); os.remove(idx[:-5] + '.png')
