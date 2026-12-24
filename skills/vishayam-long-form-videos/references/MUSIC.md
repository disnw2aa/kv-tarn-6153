# Music: moods, commands and library
The rules (when, how much, how loud) are in SKILL.md, MUSIC. This file is the how-to.

- **8 moods (user rule 2026-12-24)**, 2 tracks each at the start. Use a track only if it matches the line's tone AND pace.

| Mood name | Use it when the line is about |
|---|---|
| `opening_punchy` | a shocking fact, the hook after 10 s, fast action, race, competition |
| `tense_danger` | a problem, loss, danger, a countdown or deadline |
| `curious_mystery` | a question, mystery, technology, AI, "what is really inside" |
| `calm_explain` | how something works, village, farming, nature |
| `money_playful` | money, a calculation, a funny moment, a silly mistake |
| `sad_emotional` | a sad or emotional story, struggle, family |
| `big_reveal` | the big reveal, the twist, history and kings |
| `epic_inspiring` | success, comeback, motivation, big achievement, festival, celebration |

The older 16 names still work and are read as the nearest of these.

**How to run:** write `music_plan.json` as `[[start, end, "mood"], ...]` in seconds of the finished video (take times from the line timings; an optional 4th item sets the pace `"slow"` / `"medium"` / `"fast"`), then `python tools/music.py mix music_plan.json final_audio.wav final_music.wav VIDEO_NAME` (see Video name below; the same name on every re-mix of it). `python tools/music.py list` shows the library. The tool refuses a plan that breaks the 10 s, 15 s or 30% rules, picks an unused track, cuts it on bar lines and fits it so the block is filled to its end and closes with the track's own ending. Keep `MUSIC = {}` in the plan data block.

**A track may be used in at most 2 videos (user rule 2026-12-24).** `python tools/music.py list` shows the uses left. When a mood you need has no usable track, compose a new one without asking, with `music/studio/` of the GitHub repo (read `music/studio/README.md` there: recorded orchestra + sound bank, written melody, real mix; about 10 minutes). It must be a new tune at that quality, never an old one in another key and never a quick basic one. Send it to him to hear before it goes into the video, save it to GitHub, and say it is new. Never claim professional-artist quality. Used-up tracks stay in the library as a record; never delete them.

**The music lives in `music/` of the GitHub repo** (`tracks/` with `library.json`, `studio/`). `tools/music.py` downloads it by itself and works on a copy in the project folder, `PROJECT/vishayam-music`; run it from the project folder or its engine folder. Start with `python tools/music.py check`. If it cannot be downloaded, tell him in one line and ask whether to try again (or attach the repo zip) or go on without background music; never stop the video for it.

**Video name**: `NAME#1` for the first 2 minutes and `NAME#2` for the rest (for example `solar#1`, `solar#2`), so no track repeats between the two sections or from the previous video.

**Before delivering each section with music**: `python tools/music.py save`. It adds the new tracks and the record of what was used to GitHub and removes nothing there; files made in a chat are lost otherwise. The skill itself does not change, so this is not a new version.

`tracks/library.json` = for each track its mood, speed (bpm) and tune, plus which video used which tracks, so nothing repeats from the previous video. All tracks are original tunes composed in code with free instrument recordings, no copyrighted songs.

**Add the user's own track**: ask where it comes from (he must have the right to use it, and the repo is public), save it as mp3 in `music/tracks/` of the GitHub copy and add an entry to `library.json`: `{"file": "name.mp3", "mood": "big_reveal", "bpm": 96, "tune": "own:name"}` (add `"bar"` = seconds of one bar and `"outro"` = second where the ending starts, both optional, for a clean musical ending). At least 15 s long. **Remove a track**: delete the mp3 and its entry. Then `python tools/github_repo.py save "what changed"`.
