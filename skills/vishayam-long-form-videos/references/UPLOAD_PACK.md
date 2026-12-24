# Upload pack and Shorts

## UPLOAD PACK (after the full video)
**When it happens:** only after the FULL video is finished and delivered (not after the first 2 minutes). Right after delivering the video, ask the user exactly one question: **"Do you want the rest now (3 titles with the best pick marked, 1 thumbnail + prompt, description, tags, pinned comment)? yes / no"** (use AskUserQuestion with yes/no, or plain text if it is unavailable). If yes, send everything below in one go, no more questions. If no, stop and do not bring it up again unless they ask.
Everything is built for maximum reach and click rate (CTR) on YouTube, in the viral style for a Tamil explainer. Give only the best single choice for each, ready to paste, except the title (3 titles, one marked BEST PICK). Before writing, re-read the script and find the video's strongest hook: the biggest number, the sharpest question, the surprise or the twist. The title, thumbnail and first description line all promise that same one thing, and the video must deliver it.
1. **Title: send 3 titles, each in its own copy block, with the label OUTSIDE the block.** Write 3 different viral titles (different angles: the biggest number, the sharpest question, the surprise), each about 55 to 70 characters so it is not cut off, **written as a mix of English and Tamil (Tamil script words + the English keyword people search, in the same title)**, one emoji at most, curiosity without a lie (the video must answer it), no all-caps shouting, no clickbait the video does not pay off. Format: put the label as normal text on its own line right above the block (**BEST PICK** for the best one, then **Option 2**, **Option 3**), and inside each code block put ONLY the title, so one tap copies just the title with no label in it. The best pick comes first. After the 3 blocks, one short normal-text line on why the best pick wins. Example layout:
   **BEST PICK**
   ```
   <title: Tamil + English mix>
   ```
   **Option 2**
   ```
   <title>
   ```
   **Option 3**
   ```
   <title>
   ```
2. **Thumbnail: send only ONE thumbnail (one image, never several versions) plus its one backup prompt**:
   a. **My own thumbnail image**: built by me, 1920x1080 (Full HD, under 2 MB), from the video's own pictures and the presenter: one strong subject (face, eyes, action or a huge number), the presenter pointing or surprised, 2 to 4 big words (huge yellow number or white question word with thick black outline; Tamil rendered with the Noto Sans Tamil font in Chrome so letters shape correctly), one red or yellow badge, high contrast, nothing small. Check it at phone-feed size (about 320 px wide); it must read in one second. Send it as an image file.
   b. **ONE copy-ready Gemini prompt** for the same thumbnail, in a code block in chat only (never a .txt file), so the user can generate an AI image if they do not like mine. The prompt describes: 16:9, one clear focal subject matched to the hook, a surprised or curious presenter-style cartoon person on one side, the key object or big number on the other, strong contrast and saturated colours (yellow, red, cyan on dark), glowing edge light, a clean uncluttered background, empty space reserved for the big words (the words are added afterwards, so ask the image for no text, no letters, no logos, no watermark, no real people's faces). Say in one line which words and number to add on top and where.
3. **Description** (written as a mix of English and Tamil, like the title: Tamil script sentences with the English keywords inside them; hashtags stay English; send it in one copy block): one best description: first 2 lines carry the hook and the main keywords (they show before "more"), 1 to 2 line summary, 4 to 5 ✅ points, chapters with timestamps from the topic changes (`plan.py info` prints them; first at 0:00, short topic titles, no "Part 1"; add 2 s to every one after the disclaimer card), one easy comment question, subscribe line, 6 to 9 hashtags (the first 3 are the most relevant).
4. **Tags**: one comma-separated list for the Tags box (under 500 characters): the main topic in English and Tamil, place names, key people or things, common spellings and misspellings, what people would search ("tamil explainer", "tamil news"), and the channel name ("vishayam enna").
5. **Pinned comment**: one short English question that is easy to answer (for example a 1/2/3 choice), to post and pin.
6. **Results log**: if the user later tells you the click rate (CTR), views or watch time of a title / thumbnail, add one line to `references/upload_results.md` (video, title, thumbnail idea, CTR) and read that file before writing the next upload pack, so the choices learn from what worked.
No subtitles unless asked.

**Thumbnail recipe**: huge yellow price number, white question word, red result badge, presenter pointing, one strong picture. Keep all text inside the frame.

## SHORTS (optional, only when the user asks)
Vertical 1080x1920 cuts of the 2 or 3 strongest moments (30 to 59 s each): re-frame the scene for 9:16 (pictures and animations centred, big heading on top inside the safe zone, no text in the bottom 25% or right edge), keep the voice, and end with the vertical **subscribe card** (signboard with the channel name, hand tap, bell, small sounds) for the last 3 to 4 s.
