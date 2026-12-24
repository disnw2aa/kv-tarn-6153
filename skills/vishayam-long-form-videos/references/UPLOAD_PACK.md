# Upload pack and Shorts

## UPLOAD PACK (after the full video)
**When it happens:** only after the FULL video is finished and delivered (not after the first 2 minutes). Right after delivering the video, ask the user exactly one question: **"Do you want the rest now (3 titles with the best pick marked, 1 thumbnail + prompt, description, tags, pinned comment)? yes / no"** (use AskUserQuestion with yes/no, or plain text if it is unavailable). If yes, send everything below in one go, no more questions. If no, stop and do not bring it up again unless they ask.
Everything is built for maximum reach and click rate (CTR) on YouTube, in the viral style for a Tamil explainer. Give only the best single choice for each, ready to paste, except the title (3 titles, one marked BEST PICK). Before writing, re-read the script and find the video's strongest hook: the biggest number, the sharpest question, the surprise or the twist. The title, thumbnail and first description line all promise that same one thing, and the video must deliver it.
**If he sends the title, description or thumbnail prompt from the script chat**, keep them: check the title, add the chapters with their times and the disclaimer text to the description, and correct only what the finished video changed. Do not write them new unless he asks.
1. **Title: send 3 titles, each in its own copy block, with the label OUTSIDE the block.** Write 3 different viral titles (different angles: the biggest number, the sharpest question, the surprise), **95 characters at most (user rule 2026-12-24), usually 75 to 90; never add words only to make it longer**, in the title format below, one emoji at most, curiosity without a lie (the video must answer it), no all-caps shouting, no clickbait the video does not pay off. Format: put the label as normal text on its own line right above the block (**BEST PICK** for the best one, then **Option 2**, **Option 3**), and inside each code block put ONLY the title, so one tap copies just the title with no label in it. The best pick comes first. After the 3 blocks, one short normal-text line on why the best pick wins. Example layout:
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
   **Title format (user rule 2026-12-24):** 2 of the 3 titles use `|`, 1 does not.
   - **With `|`**: `<Tamil + English mix> | <English search words>`. Left side: 50 characters at most, the search word first, the whole curiosity, and it must make sense alone because phones cut the rest. Right side: simple English words people really type, usually ending in "in Tamil"; it adds a new search word (Real Cost, Business Profit) and does not just translate the left. Only one `|`.
     `Solar Panel போட்டா EB Bill உண்மையா Zero ஆகுமா? | Solar Panel Real Cost in Tamil`
     `Medical Shop வெச்சா மாசம் எவ்வளவு Profit? | Medical Shop Business Profit in Tamil`
   - **Without `|`**: one long Tamil + English title; the first 50 characters hold the main question or number, the rest is a second reason to click (Shock, Secret, கணக்கே மாறிடுச்சு). For a person's story, which nobody searches for by name, this one is often the BEST PICK.
     `₹25,000 Salary, மாசக் கடைசில வெறும் ₹312! Arvind பண்ண ஒரே Change, எல்லாமே மாறுச்சு!`
   - These are examples: take the words and numbers from the real video.
   - **Safe words**: no order to the viewer to buy, sell, invest or skip ("உடனே வாங்குங்க", "Don't Buy"); questions, losses and results are fine ("வாங்கலாமா?", "₹1 லட்சம் நஷ்டம்!", Trap, Profit). Never scam, fraud, cheating or மோசடி in a title that names a company, brand or person. The same two rules hold for the description, tags and pinned comment.
   - **Check before sending**: `python tools/title_check.py "title 1" "title 2" "title 3"` counts the characters and finds these faults; correct every FIX and read every LOOK.
2. **Thumbnail: send only ONE thumbnail (one image, never several versions) plus its one backup prompt**:
   a. **My own thumbnail image**: built by me, 1920x1080 (Full HD, under 2 MB), from the video's own pictures and the presenter: one strong subject (face, eyes, action or a huge number), the presenter pointing or surprised, 2 to 4 big words (huge yellow number or white question word with thick black outline; Tamil rendered with the Noto Sans Tamil font in Chrome so letters shape correctly), one red or yellow badge, high contrast, nothing small, the bottom right corner empty, built on the click rules below. Check it at phone-feed size (about 320 px wide); it must read in one second. Send it as an image file.
   b. **ONE copy-ready Gemini prompt** for the same promise, in a code block in chat only (never a .txt file), built on the click rules below, so the user can make an AI image if he does not like mine. Below it, one line: why people click this one. If Gemini spells the words wrong, he can ask for the same picture without text and add the words himself.
   **Click rules (user rule 2026-12-24), for my image and for the prompt:**
   * **One click trigger**, the one that fits this video best: *curiosity gap* (show the question, hide the answer behind a ? or a blur), *fear of loss* (money flying away, a red bill), *shock number* (one huge number), or *before / after* (two sides that clearly clash). Never two triggers in one picture.
   * **Face:** one large face with one clear emotion (shock, worry, doubt, joy), eyes looking at the main object, because viewers follow the eyes.
   * **One face, one object, one text.** The object is the video's real topic, very large, easy to understand in one second at phone size (about 320 px wide).
   * **Text:** 2 to 4 big, simple English words or one number, written inside the prompt in quotes with "spelled exactly like this", thick letters with a black outline. It must not repeat the title: the title asks, the picture shocks.
   * **Colour and place:** strong contrast (yellow, red, cyan on a dark simple background), bright rim light, the bottom right corner empty (YouTube puts the video length there).
   * **Honest and safe:** the video must really show or answer it. No real person's face, no company logo, no "scam" or "fraud" about a named company, no order to buy or invest, no blood or cruelty.
   **Example of a good prompt** (copy the structure, not the idea):
   ```
   Create a 16:9 YouTube thumbnail, ultra sharp, high contrast, semi-realistic 3D cartoon style. RIGHT SIDE: a fictional young Indian man, very large, chest up, shocked face with wide eyes and raised eyebrows, both hands on his head, looking directly at the object on the left. LEFT SIDE: a giant glowing electricity bill being ripped in half, bright solar light bursting through the tear, a few rupee notes flying away. The main number on the bill is hidden behind a glowing red question mark. TEXT: only "₹0 BILL?" in huge thick yellow letters with a heavy black outline, top left, spelled exactly like this. BACKGROUND: simple dark blue, softly blurred, with a warm orange glow behind the man. Bright rim light around him, saturated yellow, red and cyan. Only one man, one object and one text. Keep the bottom right corner empty. No other text, no logos, no watermark, no real person's face.
   ```
   **When he asks only for the thumbnail** (nothing else of the pack is sent, no yes/no question first):
   - "Generate thumbnail" -> only the image. This needs the finished video, because it uses the video's pictures and presenter. No video yet: say so in one line and give the prompt.
   - "Thumbnail prompt" -> only the prompt, no image. Works after the video, or without a video when he sends a script and / or a title: read them, find the strongest promise, write the prompt from it.
   - "Another one" -> a different click trigger, not the same picture with new colours.
   The words decide: asked for one, send that one. Never promise views or a click rate.
3. **Description** (written as a mix of English and Tamil, like the title: Tamil script sentences with the English keywords inside them; hashtags stay English; send it in one copy block): one best description: first 2 lines carry the hook and the main keywords (they show before "more"), 1 to 2 line summary, 4 to 5 ✅ points, chapters with timestamps from the topic changes (`plan.py info` prints them; first at 0:00, short topic titles, no "Part 1"; add 2 s to every one after the disclaimer card), one easy comment question, subscribe line, **"Sources:" with the links of the script's source list** (one per line: short name + link, the 3 to 6 that carry the biggest numbers; only real links from the script chat or that you opened yourself, never an invented one; without a list, leave this part out and say so in one line), the disclaimer text, 6 to 9 hashtags (the first 3 are the most relevant).
4. **Tags**: one comma-separated list for the Tags box (under 500 characters): the main topic in English and Tamil, place names, key people or things, common spellings and misspellings, what people would search ("tamil explainer", "tamil news"), and the channel name ("vishayam enna").
5. **Pinned comment**: one short English question that is easy to answer (for example a 1/2/3 choice), to post and pin.
6. **Results**: only when he asks, save or use the video list (THE TWO LISTS ON GITHUB in SKILL.md). Never ask for the numbers yourself.
No subtitles unless asked.

**Thumbnail recipe**: huge yellow price number, white question word, red result badge, presenter pointing, one strong picture. Keep all text inside the frame.

## SHORTS (optional, only when the user asks)
Vertical 1080x1920 cuts of the 2 or 3 strongest moments (30 to 59 s each): re-frame the scene for 9:16 (pictures and animations centred, big heading on top inside the safe zone, no text in the bottom 25% or right edge), keep the voice, and end with the vertical **subscribe card** (signboard with the channel name, hand tap, bell, small sounds) for the last 3 to 4 s.
