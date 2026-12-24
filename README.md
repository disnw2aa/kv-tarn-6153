# Assets

- `characters/` - presenters H1, M2, F1, M3
  - `character_picker.png` - preview of all presenters
  - `characters/<CODE>/` - poses, mouth shapes and rig files (do not rename or re-save the pictures)
  - `new_character_prompts.txt` - prompts for making a new presenter
- `music/` - background music
  - `tracks/*.mp3` - 16 tracks, 2 for each of 8 moods
  - `tracks/library.json` - mood, speed, tune and use record of each track
  - `studio/` - the tunes as code and how to compose a new one
- `records/` - `video-list.csv` (old videos and how they did, filled only on request) and `mistakes.csv` (points to check before a new video) and `script-timing.csv` (predicted and real voice length of each script)
- `skills/vishayam-long-form-videos/` - the newest version of the long-form skill (number in `VERSION`)
- `skills/vishayam-script-writer/` - the newest version of the script skill (number at the top of the file)
- `old-versions/` - backups
  - `version-records.csv` - what was added, changed and removed in every version
  - `long-form-<number>.skill` - each old version; download and save it in Claude to go back
  - `music-before-24-12-2026/` - the 21 older tracks
  - `script-writer/` - each old version of the script skill and `script-records.csv`
