# Music studio
All tracks in `../tracks` are original tunes made here. Sounds: VSCO-2 Community Edition (recorded instruments, CC0) and MuseScore General (MIT), plus drums and effects made in code.

**New track** (when a mood has no usable track left: each track is used in at most 2 videos):
1. `bash setup.sh`
2. In `pieces.py` write a NEW piece: new key, chords, written lead melody (`mel`), answer melody, bass, patterns and drums. A strong motif in the first 2 bars, a build, a peak, and a real ending (`outro` = the bar where the last 2 or 3 bars start). 34 to 44 seconds, 10 or more instruments, two sections that differ. Never an old tune in another key.
3. `python make.py NAME`: fix every held clash it prints unless it is meant.
4. Make an mp3 (192k), put it in `../tracks`, add it to `library.json` with `file, title, mood, bpm, tune, bar, outro` (make.py prints the last two).
5. Send it to the user to judge by ear before it goes into a video.
