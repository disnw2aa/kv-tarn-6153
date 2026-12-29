# Cinematic scenes later in the video (user rule 2026-12-29)
A few strong moments after the opening are made the same cinematic way as the New opening: moving pictures, soft sounds, one or two big words, no presenter. The rest of the video stays as always.

**The opening never counts.** It is cinematic as a whole and stands outside every %. The share is measured only on the video after it (with the Old opening: after its first 45 s). The scene mix (pictures / 2D / infographics) is then counted on the rest, without opening and cinematic scenes.

## 1. The script decides the share (no question to him)
Read the whole script and list every place that could be cinematic. A place counts only if ALL of these are true:
1. **It can be seen**: a place, a person or thing, and something that happens. Not an idea, a rule or advice.
2. **It is a strong moment**: a danger, a loss, a reveal, a turn, a silence after something big, a then / now.
3. **No arithmetic, comparison, steps or list** in these lines: those need infographics or 2D.
4. **10 to 22 s of lines in a row** about this one moment, starting and ending at a sentence.

Take the strongest ones, at least 60 s apart, none in the first 2 minutes, spread over the video (often: a big turn, the most emotional moment, near the middle where viewers get tired, just before the final answer). Never add a weak one to reach a number. The seconds of the chosen moments give the share by themselves:

| What the script turns out to be | Usually | At most |
|---|---|---|
| Story, history, mystery, disaster | 3 to 5 scenes, 8 to 12% | 12% |
| Business or brand told as a story | 2 to 3 scenes, 4 to 8% | 12% |
| Mostly calculation or comparison (`PROFILE=money`) | 0 to 2 scenes, 0 to 5% | 6% |

These are what to expect, not targets; 0 is right when nothing passes. **Tell him in one line with the picture prompts of the rest**: "Cinematic scenes: 4, together 66 s = 10% of the video after the opening: 3:12 the train leaves, ...". He can say more, less or none; do not wait for an answer.

## 2. Pictures
A new shot about every 3 to 4 s, so 3 to 6 pictures for a scene; the same picture at most 2 times. Prompts like (b) in section 2 of `CINEMATIC_OPENING.md`, as own sheets with the label "CINEMATIC", sent together with the other sheets. Count: `python tools/picture_count.py --seconds S --cine SECONDS`. Every scene has its own place, light and colour; it must not look like the opening or like the scene before it.

## 3. Make it
1. One plan file for each scene, as in section 3 of `CINEMATIC_OPENING.md`, plus `"start"`: `{"voice": "engine2/full.wav", "align": "engine2/lines.json", "start": "L41", "end": "L44e", "shots": [{"t": "L41", ...}], ...}`. Use the lines json and the audio of the SAME section, so all line numbers and times are those of `plan.py`. If that json has no `words`, use seconds or whole lines (`L42-0.12`).
2. 1 to 3 big words in the whole scene at most, or none. No heading, no presenter, no infographic. Pictures that are not exact history: the small note "படங்கள்: சித்தரிப்பு".
3. `cine.py check`, then `cine.py still`, LOOK, then `TEXT=mix python tools/cine.py frames scene1.json engine2/clips/cine_train` (`TEXT` as in the whole video; the name starts with `cine_`).
4. In `plan.py`: `CINE_SC = {41: ('cine_train', 44)}` (first line: clip, last line). Leave these lines out of `INFO` and `TM`. The engine shows the clip full screen, cuts in, fades out, adds no pops, and keeps him off the screen there also in `HOSTTIME=old`; in new it counts as time without him, so the 45 / 55 stays.
5. Sound: `python tools/cine.py sound scene1.json scene1_fx.wav --fx-only` gives a file with silence in front, to be mixed onto the section's audio at 0: `ffmpeg -i final_audio.wav -i scene1_fx.wav -filter_complex "amix=inputs=2:duration=first:normalize=0" mixed.wav`. Music here is optional and counts in the music limit (30%).
6. `python plan.py info` prints the share, the scenes and WARNINGs (too much, too long, too close). Look at stills of the first, middle and last second of each scene and of the second after it.

At delivery say the real number of scenes and the real %.
