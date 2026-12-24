# Editing a finished video

Only re-render what changed and reuse finished chunks. Give the estimated minutes at the start and the actual minutes at the end; send the full video directly when the user asked for it.
A. New lines inserted into the middle (the user sends the new Tamil lines plus one audio file that holds only the new lines):
1. Forced-align the new audio to the new lines with ctc-forced-aligner (ONNX MMS model, romanized Tamil). Never guess timings.
2. Splice: cut the old voice at the middle of the pause gap after the FIND line, insert the matching group of new lines, repeat for every insert. Build the new full voice, the new line list (line times and word times) and an old-to-new line number map.
3. Plan: keep the old plan block in OLD line numbers and remap every dict (HD, INFO, TM, CAM, MUSIC, FORCE_MERGE, NOCUT) with the map; use old numbers in R() for old lines and new numbers for new lines. Plan the new lines in a separate block. Update `CH` and `PT` (topic changes and chapter titles).
4. Pictures for the new lines only: send prompts in chat, cut the sheets by white gutters with new tile ids that continue after the last id, upscale, then check stills. Wide sheets can come back as thin 4:1 strips; keep their aspect and check they sit well on screen.
5. Add new 2D scenes for the new lines so the 2D share stays on the profile target, 35% story / 30% money-math (run plan.py info). New painters register on info and go into TWOD_EXTRA so the share counts them.
6. Re-run sfx and the subscribe sound at the new last-line time, re-render the changed span with `tools/safe_render.py` (checked chunks, joined only when all are good), and check about 12 stills including the chunk joins. A short line under 2.9 s may merge with the next one; do not force-merge into a line that has an infographic, it drops that infographic.
B. New opening (replaces the start of the video): everything before the line where the old opening ends is replaced; the rest is not re-rendered, only shifted by the length difference.
1. Add the 0.1 s of silence in front of the new opening audio (as in the Audio step of WHAT TO DO), because it is now the start of the video. Then align the new opening audio. Build a small engine copy with its own lines json, plan block, voice, music and sfx, and the welcome subscribe sound at the welcome scene start.
2. Send extra picture prompts only for cues the existing pictures cannot show. Render only the opening (under 1 minute: one go).
3. Cut the old video and audio at the old cut time, fade 0.12 s at the join, concat with the unchanged chunks, mux, and recompute every chapter timestamp (later ones shift by the length difference). Tell the user the new timestamps.
VS cards fit about 9 characters in the title and about 12 in the sub line; put long names in the heading.

C. **Fixing a few scenes late**: re-render only those scene spans (`seg` on those frames), then overlay them onto the joined video with ffmpeg `overlay=enable='between(t,a,b)'` and re-mux. About 2 min instead of a full re-render.
