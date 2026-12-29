"""How many pictures a section needs, and how to split them into Gemini sheets (rule 2026-12-20).
    python tools/picture_count.py --seconds 130                 # story profile (40% pictures)
    python tools/picture_count.py --seconds 180 --profile money # money-math profile (30% pictures)
    python tools/picture_count.py --seconds 130 --hook          # no AI hook clip: add the 4 opening-pair pictures
Formula: pictures = ceil(section_seconds * picture_share / 5)   (5 s = average time one picture is on screen).
Better: once the scene plan exists, pass --picture-lines N (lines that will show pictures) and --avg 5."""
import argparse, math
ap = argparse.ArgumentParser()
ap.add_argument('--seconds', type=float, help='length of the section in seconds')
ap.add_argument('--profile', default='story', choices=['story', 'brand', 'money'])
ap.add_argument('--hook', action='store_true', help='no AI hook clip: first 10 s need 2 scenes x 2 pictures (at least 4)')
ap.add_argument('--picture-lines', type=int, help='lines that show pictures (from the finished plan); overrides the formula')
ap.add_argument('--cine', type=float, default=0, help='seconds of cinematic scenes in this section (not the opening): they get their own pictures')
ap.add_argument('--avg', type=float, default=5.0, help='seconds per picture (default 5)')
a = ap.parse_args()
share = {'story': 0.40, 'brand': 0.40, 'money': 0.30}[a.profile]
if a.picture_lines is not None:
    n = a.picture_lines
elif a.seconds:
    n = math.ceil((a.seconds - a.cine) * share / a.avg)
else:
    ap.error('give --seconds or --picture-lines')
if a.hook: n = max(n, 4) if n < 4 else n
n = max(n, 1)
wide = min(n, 10); sq = 0; rest = n - wide; extra = []
if rest > 0:
    sq = min(rest, 6); rest -= sq
while rest > 0:
    k = min(rest, 10); extra.append(k); rest -= k
print(f'pictures needed: {n}')
print(f'sheet 1 (wide 16:9, 2 columns x {math.ceil(wide / 2)} rows): {wide} pictures')
if sq: print(f'sheet 2 (square, 3 columns x {math.ceil(sq / 3)} rows): {sq} pictures')
for i, k in enumerate(extra, 3): print(f'sheet {i} (wide 16:9, 2 columns x {math.ceil(k / 2)} rows): {k} pictures')
if a.cine: print(f'plus {math.ceil(a.cine / 3.7)} pictures for the cinematic scenes, own sheets (references/CINEMATIC_SCENES.md)')
if a.hook: print('note: pictures 1 and 2 of the list are the opening pair (the two strongest).')
