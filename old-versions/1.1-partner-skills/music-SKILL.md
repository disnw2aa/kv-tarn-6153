---
name: vishayam-music
description: Holds the background music tracks, moods and use record for the Vishayam Enna videos. Use to list, add or remove a track, or when the long-form video skill needs music.
---

# Vishayam music

The background music for the `vishayam-long-form-videos` skill, which finds this folder by itself with its `tools/music.py`. Keep both skills saved and turned on. The rules (when music plays, how much, how loud) are in the video skill. The fixed 15 s ending and the disclaimer card keep their own sound there.

- `tracks/*.mp3` = the music. All were composed in code with an open-licence instrument set, no copyrighted songs.
- `tracks/library.json` = for each track its mood, speed (bpm) and tune, plus which video used which tracks, so nothing repeats from the previous video.
- `composers/*.py` = tunes for composing new tracks; `_template.py` shows how to write one.

**Moods**: opening_punchy, tense_danger, curious_mystery, calm_explain, money_playful, sad_emotional, success_bright, big_reveal, suspense_countdown, epic_inspiring, village_nature, tech_future, history_royal, action_chase, comedy_funny, festive_celebration.

**Add the user's own track**: ask where it comes from (he must have the right to use it), save it as mp3 in `tracks/`, and add an entry to `library.json`: `{"file": "name.mp3", "mood": "big_reveal", "bpm": 96, "tune": "own:name", "variant": 0}`. At least 15 s long. **Remove a track**: delete the mp3 and its entry.

**Save changes**: files made in a chat are lost unless this skill is saved again. Zip this whole folder as `vishayam-music.skill` (the video skill does it with `python tools/music.py pack OUT_FOLDER`), send it, and tell the user to save it. A saved skill can hold at most 200 files; it has under 40 now.
