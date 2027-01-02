# New opening: the cinematic start (user approved 2026-12-29)
Made because most viewers of his first videos left in the first 8 to 15 seconds. The viewer clicks a picture and at once sees that picture come alive; then the same story runs on without a stop. **Length: 40 to 45 s (user rule 2026-12-29)**; up to 60 s only when the story needs it, then say why in one line. After it comes the normal video, but **the story itself goes on without background until about 1:00**, as the script has it.

**Everything comes from THIS script**: pictures, places, colours, effects, sounds, words. Rain only if the story has rain, coins only if money moves. Never copy the look of the last video: two videos in a row must not open in the same kind of place, light and colour. Money topics are mostly bright (shop, road, farm, counter), history and danger may be dark.

## 1. Before the pictures
1. **Title and thumbnail exist.** The first shot is the thumbnail's scene. If there is no thumbnail yet, send its prompt together with the pictures.
2. **Voice**: join to `full.wav`, 0.1 s of silence in front, then `align_words.py`. The cinematic part ends at the sentence end nearest 0:43, where a scene closes.
3. **Shorter pauses, first minute only**: `python tools/tighten.py full.wav align.json full_t.wav align_t.json --until 60 --keep 3,13`. Pauses go to 0.35 s, the voice is not sped up. `--keep` = the 1 to 3 lines whose emotion needs the full pause. From here on use the new wav and times for the WHOLE video. Natural pauses after the first minute stay.
4. **Does the script fit?** Hook in the first 10 s, a first small answer by about 0:20, the same story until about 1:00. If it was written for the old opening, say so in one line and offer to rewrite only the first minute.

## 2. Shots and prompts
- A new shot about every 3 s (0.8 to 5 s), so about 13 to 14 pictures (16 to 18 only for a 60 s one). The same picture at most 2 times, the second time from another place in it.
- **Mix bright and dark, wide and close, people, things and places.** Never more than about 15 s of dark pictures in a row; put a warm or bright one in between.
- **Prompts** (copy-ready in chat): (a) the first shot alone: "Make this same picture again without any text ... 16:9, highest quality", to paste in the chat where he made the thumbnail; (b) sheets of 8 pictures, 2 columns x 4 rows, "each exactly 16:9 (not thin strips)", white gaps, no text or logos, no real people's faces, "ultra-realistic cinematic film style" or the style of his thumbnail, year and place, the same people and things described the same way in every sheet, nothing disgusting or cruel. One line per picture: who or what, does what, where, light.
- Sheets often come back as 3:1 strips. That is fine: the camera travels along them.
- `cine.py cut SHEET.png A pics`, look at every piece, then `cine.py prep "pics/*.png"`.

## 3. The plan (`plan.json`; a full tested one: `samples/cine_plan_example.json`)
```
{"voice": "full_t.wav", "align": "align_t.json", "end": "L16-0.12",
 "shots": [{"t": 0, "pic": "H1", "cam": [[0, .63,.27,.30], [.4, .66,.60,.62], [1, .52,.50,.95]], "par": [26,14], "zoom": .10, "gain": 1.05,
            "fx": [{"k":"water","box":[-1,.38,2,2],"a":3}, {"k":"rays","box":[-1,.4,2,2]}, {"k":"lamp"}]}, ...],
 "texts": [{"s": "கடலுக்குள்ள", "size": 124, "col": "white", "t": [1.2, "L1-0.12"], "at": [480,640]}, ...],
 "sounds": [{"k":"sea","t":["L1","L2"],"g":.12}, {"k":"thunder","t":["L4+0.05"],"g":.55}],
 "music": [{"mood":"low","t":["L4","L13"],"g":.17}]}
```
- **Times** are seconds or places in the script: `L4` start of line 4 (from 0), `L4w2` its word 2, `L4e` its end, with `+0.3` / `-0.1`. Cut a shot 0.12 s before the line starts. `end` = where the normal video goes on.
- **cam** = [part of the shot 0..1, centre x, centre y, height of the view], fractions of the picture. Travel along strips, push in on the important thing, pull out for a reveal. Never the same move 3 times in a row. A height under .5 gets soft, keep it short.
- **par** = depth movement in pixels (20 to 60), **zoom** = how much nearer things grow (.05 to .15), **gain** = brighter (night pictures 1.2 to 1.7).
- **fx**, only what the picture really has: `water` (box, a = strength, rise, `path` = dry strip in the middle, `holes` = things that must not wobble), `sway` (trees, flags, cloth), `rain`, `fog` (steam, smoke, dust cloud: at, size, v, col), `lamp` (warm lights flicker), `flare` (a lamp or the sun), `blink` (signal, tail light), `flash` (lightning), `shake`, `dim`, `rays` (sunbeams), `bubbles`, `dust` (air in sunlight), `fire` (sparks), `warmin` (soft warm start, for past or happy times).
- **texts**: only the few strongest words, 1 to 4 per picture, on the spoken word, never over a face, a lamp or the main thing. Tamil + English mix as in WORDS ON SCREEN (all English if he picked old). Modes: `pop`, `hold` (goes on over a cut), `fade` (small notes), `strike` (a word is crossed out; the struck word alone must be the wrong one). No text in the first 0.8 s.
- **Pictures that are not exact history** get one small note "படங்கள்: சித்தரிப்பு" (`fade`, 44 px, bottom right) for some seconds.
- **sounds** (soft, few, one kind of background at a time): backgrounds `sea under rain wind roar low crowd hum night`, short ones `thunder hit whoosh click chuff horn tone coin heart`. g .04 to .12 for backgrounds, .2 to .6 for short ones. **music** moods `low tense empty warm`, never in the first 10 s; none if he said no music.
- No presenter, no disclaimer, no subscribe ask, no infographic in this part.

## 4. Make it
1. `python tools/cine.py check plan.json` until 0 problems.
2. `python tools/cine.py still plan.json` and LOOK at every still: the first second must show the thumbnail's scene, faces free, water does not bend solid things, no word touches another, meaning of every word right.
3. `python tools/cine.py render plan.json opening.mp4` (in the background; about 4 min for 1 min on 2 cores).
4. Look at 24 frames of the first 3 s and one frame per second of the rest.

## 5. The join with the normal video
- `cine.py end plan.json` gives the exact second E. For the part after it copy `engine` as for section 2: lines json without the opening lines and moved back by E, audio from E on, `OPENING_STYLE=new SECTION=first` (or `full`). Chapters, disclaimer and music times count the opening in.
- **Soft change of style (user rule 2026-12-30)**: only the first **about 10 s** after the opening stay full screen without the presenter: 2 or 3 normal scenes (picture with slow movement, map or 2D), the first with the same big yellow and white words. **Then M3 is there (about 0:55) and the normal flow starts**: he goes on with the SAME story in the middle of it, no greeting, no `namaste` or wave, no name card. The engine does this by itself (`SOFT` in `engine/hosttime.py`, with `OPENING_STYLE=new`, both presenter modes); start a new scene near second 10, `plan.py info` says when he comes in.
- **Welcome block**: disclaimer card (1.5 s), welcome and subscribe line come **only between 2:30 and 2:40** of the finished video (user rule 2027-01-02), so in section 2. If the voice has them at another time: CHANNEL NAME AND SUBSCRIBE CARD in SKILL.md. Never cut a sentence for them; the scene before and the scene after belong to the same story, so the second one picks up the picture, place or number of the first.
- Picture: join `opening.mp4` and the clean render with `-c:v copy` (same size, 24 fps, same encoder). Sound: one full mix = voice + `cine.py sound plan.json fx.wav --fx-only` + the engine's effects + music, muxed over the joined picture. No click and no jump in loudness at E.
- `finish.py` with `--at` = start of the welcome line for the disclaimer card (full video; section 1 with `--no-disclaimer`).
- The opening's pictures do not count for the scene mix, the repeats and the 2D share.
