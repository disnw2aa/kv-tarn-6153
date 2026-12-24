# Music: moods, commands and library
The rules (when, how much, how loud) are in SKILL.md, MUSIC. This file is the how-to.

- **Library first, then compose**: use a saved track only if it matches the line's tone AND pace. If none fits, compose a fresh one with care (real melody, chord progression, bass, light drums, intro and ending that suit the line), at the best quality the sampled instruments allow.
- **Keep every new track** in the library, so each tone collects several for future videos.

| Line is about | Mood name |
|---|---|
| shocking fact, hook after 10 s | `opening_punchy` |
| problem, loss, danger | `tense_danger` |
| question, mystery | `curious_mystery` |
| how something works | `calm_explain` |
| money, calculation | `money_playful` |
| sad or emotional story | `sad_emotional` |
| success, comeback | `success_bright` |
| big reveal, twist | `big_reveal` |
| countdown, deadline, what happens next | `suspense_countdown` |
| big achievement, motivation | `epic_inspiring` |
| village, farming, nature | `village_nature` |
| technology, AI, machines | `tech_future` |
| history, kings, old places | `history_royal` |
| fast action, race, competition | `action_chase` |
| funny moment, silly mistake | `comedy_funny` |
| festival, celebration, Tamil culture | `festive_celebration` |

**How to run:** write `music_plan.json` as `[[start, end, "mood"], ...]` in seconds of the finished video (take times from the line timings; an optional 4th item sets the pace `"slow"` / `"medium"` / `"fast"`), then `python tools/music.py mix music_plan.json final_audio.wav final_music.wav VIDEO_NAME` (see Video name below; the same name on every re-mix of it). `python tools/music.py list` shows the library (mood, pace, bpm, tune, which videos used each track). The tool refuses a plan that breaks the 10 s, 15 s or 30% rules, picks an unused library track of that mood and pace, and otherwise composes a new one (fluidsynth + FluidR3 GM, open licence; run `tools/setup_all.sh` or install `fluidsynth fluid-soundfont-gm` and `mido`) and saves it into the library. When it says "no unused tune", write a new composer file in `PROJECT/vishayam-music/composers/` (copy `_template.py`: new chords, melody and rhythm, not a transposed old one) and run again. A newly composed track is always a new tune, never an old one in another key. Listen-check is the user's: say the track is new and ask them to judge it by ear; never claim professional-artist quality. Keep `MUSIC = {}` in the plan data block. A user's own track can replace a block if they send one.

**The music lives in `music/` of the GitHub repo** (`tracks/` with `library.json`, `composers/`). `tools/music.py` downloads it by itself and works on a copy in the project folder, `PROJECT/vishayam-music`; run it from the project folder or its engine folder. Start with `python tools/music.py check`. If it cannot be downloaded, tell him in one line and ask whether to try again (or attach the repo zip) or go on without background music; never stop the video for it.

**Video name**: `NAME#1` for the first 2 minutes and `NAME#2` for the rest (for example `solar#1`, `solar#2`), so no track repeats between the two sections or from the previous video.

**Before delivering each section with music**: `python tools/music.py save`. It adds the new tracks, new tunes and the record of what was used to GitHub and removes nothing there; files made in a chat are lost otherwise. The skill itself does not change, so this is not a new version.

`tracks/library.json` = for each track its mood, speed (bpm) and tune, plus which video used which tracks, so nothing repeats from the previous video. All tracks so far were composed in code with an open-licence instrument set, no copyrighted songs.

**Add the user's own track**: ask where it comes from (he must have the right to use it, and the repo is public), save it as mp3 in `music/tracks/` of the GitHub copy and add an entry to `library.json`: `{"file": "name.mp3", "mood": "big_reveal", "bpm": 96, "tune": "own:name", "variant": 0}`. At least 15 s long. **Remove a track**: delete the mp3 and its entry. Then `python tools/github_repo.py save "what changed"`.
