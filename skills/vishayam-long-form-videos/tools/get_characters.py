"""Bring the presenter pictures from the GitHub repo (tools/github_repo.py) into the engine folder.
   python tools/get_characters.py PROJECT/engine    copy every character into engine/ (run once per project folder)
   python tools/get_characters.py --picker          print the path of the character picture to show the user"""
import glob, json, os, shutil, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import github_repo
if len(sys.argv) != 2: raise SystemExit(__doc__)
root = os.path.join(github_repo.get(), 'characters')
if not os.path.isdir(os.path.join(root, 'characters')): raise SystemExit('no characters in ' + root)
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
