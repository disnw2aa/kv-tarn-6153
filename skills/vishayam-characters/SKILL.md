---
name: vishayam-characters
description: Holds the presenter characters (H1, M2, F1, M3 and new ones) for the Vishayam Enna long-form videos, with poses, mouth shapes and build steps. Use to show, pick, fix or add a character.
---

# Vishayam characters

The presenter pictures for the `vishayam-long-form-videos` skill. That skill copies them by itself with `tools/get_characters.py`; keep both skills saved and turned on. This skill makes no videos.

| Code | Who | Folder in the engine |
|---|---|---|
| H1 | male, glasses, red sweater and dark vest | `faces2/`, `poses2/` |
| M2 | male, olive jacket, white tee | `m2/` |
| F1 | female, ponytail, mint jacket | `f1/` |
| M3 | male, glasses, curly hair, beard, brown-olive jacket | `m3/` |

- `character_picker.png` is the picture shown to the user before he picks a presenter.
- `characters/<CODE>/` holds what goes into the video skill's `engine/` folder. Do not rename or re-save the pictures.
- A saved skill can hold at most 200 files and no zip files, so the 40 small face pictures of F1 and M2 are joined in `faces_sheet.png` with their positions in `faces_sheet.json`; `get_characters.py` cuts them apart again, pixel for pixel. This skill now has about 155 files. Join a new character's face pictures the same way when space runs out.
- The code that moves them (`host.py`, `host_m2.py`, `host_f.py`, `host_m3.py`) is in the video skill's `engine/`. A new character brings its own rig file in its folder here.

## M3 PRESENTER
`CHAR=M3` uses `engine/host_m3.py` and sprites in `characters/M3/m3/` (`face/A01..A20.png` registered mouth set, `poses/<name>.png`, `fit.json`).
- **Talking poses** (face fitted, lip-sync works): idle, explain, explain2, idea, phone, arms, present, point, thumbs, count, count2, count3, offer (palms up; also `shrug`), chest, stop, you (both hands pointing at the viewer), cheer, clap, namaste, walk_front, sit, surprised, wave. `think` maps to `idea` (his hand-on-chin pose hides the mouth).
- **Silent poses** (his own drawn face, no lip-sync): walk_side1, walk_side2, lean, glance, laugh. Use them only in gaps with no speech. The bow pose was removed at the user's request: never use a bow.
- **Pose use (user rule, 2026-12-18)**: most scenes use the same poses as the old characters: explain, idea, present, point, count, thumbs, arms, phone, wave (and `think` -> idea). Use `cheer` (both hands up) and `namaste` (வணக்கம்) only a few times in a whole video, never all the time: namaste once on the welcome or thank-you line, cheer once or twice on the biggest win. Other M3 poses (count2, count3, offer, chest, stop, you, surprised, explain2) are fine as occasional extras for a matching beat.
- **Mouth (user approved v4)**: `mouth_mix(frame)` builds a smooth continuous mouth from the voice: loudness against the local 400 ms peak gives the opening for each syllable, F1 makes open vowels a little bigger, F2/F1 pick the shape family (ah / ee-eh / oh-oo), jaw attack/release smoothing, mouth 1 frame ahead of the sound, adjacent mouth cells blended by weight. Never wide open (cell 5 and 7 are never used, the largest is a 30% blend toward medium "ah"), never full-teeth grins (cells 9, 12, 13, 15, 16 unused), the mouth closes fully in pauses. Engine integer mouth codes are remapped the same way.
- **Eyes never move** for M3 and for every new character (no blinks, no brow raises, no glances): user choice. New characters need no eye sheet.
- Head motion stays tiny (small tilt and nod with the voice) and the body breathes; no other face animation.

## OTHER PRESENTERS
- Never the H1 shrug (smirk) or H1 tongue mouth. H1, M2 and F1 blink now and then.
- M2 uses a clean pose in place of four weak ones (point -> present, think -> idea, arms -> explain, phone -> count); the rig does this by itself.

## NEW CHARACTER BUILD (how M3 was made)
0. Send the four prompts from `new_character_prompts.txt` unchanged, each as its own copy-ready code block in chat (never as a file). The user uploads one reference image in Gemini with EACH prompt and sends the 4 sheets back in order 1-4. Every pose faces the camera with the head straight, so the talking face fits every pose. No eye sheet.
1. Cut each sheet into cells by its white gutters; upscale every cell 4x (`tools/upscale.py` in the video skill).
2. Register every mouth cell to cell 1 with OpenCV ECC (affine) on the stable upper face (hair, glasses, eyes, nose). Expect ECC above 0.95.
3. Build the head from ONE base face (mouth cell 1). Replace only the lower face (nose to chin, feathered ellipse) from the mouth cell, colour-matched on the feather ring. Never swap the whole head per frame (the hair flickers).
4. Fit that head onto each full-body pose: template match on the face, then ECC affine. Fit below about 0.75 = make that pose silent. Remove the pose's own head under a dilated head mask (above the collar), cut every pose out of its white background (flood fill from the edges, also fill enclosed white gaps between arm and body, and the grey floor shadow with a fixed-range fill; keep white shoes).
5. Normalise every pose so the head is the same size, crop to the body, store RGBA plus the head affine (`fit.json`). Copy `host_m3.py` to `host_<code>.py` (lower case, for example `host_m4.py`) and change its picture folder. The engine loads it by itself with `CHAR=<CODE>`; nothing to register.
6. Mouth set: sheets made with the 2026-12-18 prompt 1 are mouth set v2 (no wide or teeth cells; cells 5, 7, 9, 12, 13, 15, 16 are extra natural in-between shapes). Write `v2` into `<char>/mouthset.txt` so the rig uses the finer steps (ah 14-2-3-5-4, ee 14-2-9-10, oh 14-8-6-7, s = 12). M3 is mouth set v1.
7. Make a 20 to 30 s test with the user's voice, check a frame-by-frame mouth strip and close-ups of every pose, then ask the user to approve before adding it.
8. Save: put `<code>/` and `host_<code>.py` into `characters/<CODE>/`, add the character to the table above and to `character_picker.png`, zip this whole folder as `vishayam-characters.skill` and send it, telling the user to save it (files made in a chat are lost otherwise).

## Presenter faces (lesson learned)
Small eye/mouth patches or Poisson cloning on a pose gave blurry seams. What works: swap the whole head with the matching mouth/eye frame from the same registered face set, aligned to the pose with ECC, feathered at the neck (`samples/head_swap.py` in the video skill). Poses with bad head alignment get remapped to clean ones.
