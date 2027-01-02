# Upload pack and Shorts

## UPLOAD PACK (after the full video)
**When it happens:** only after the FULL video is finished and delivered (not after the first 2 minutes). Right after delivering the video, ask the user exactly one question: **"Do you want the rest now (3 titles with the best pick marked, 1 thumbnail + 2 prompts, description, tags, pinned comment)? yes / no"** (use AskUserQuestion with yes/no, or plain text if it is unavailable). If yes, send everything below in one go, no more questions. If no, stop and do not bring it up again unless they ask.
Everything is built for maximum reach and click rate (CTR) on YouTube, in the viral style for a Tamil explainer. Give only the best single choice for each, ready to paste, except the title (3 titles, one marked BEST PICK) and the thumbnail prompts (2). Before writing, re-read the script and find the video's strongest hook: the biggest number, the sharpest question, the surprise or the twist. The title, thumbnail and first description line all promise that same one thing, and the video must deliver it.
**If he sends the title, description or thumbnail from the script chat**, keep them (they were decided before the script and the opening shows them): check the title, add the chapters with their times and the disclaimer text to the description, and correct only what the finished video changed. Do not write them new unless he asks.
1. **Title: send 3 titles, each in its own copy block, with the label OUTSIDE the block.** Write 3 different viral titles (different angles: the biggest number, the sharpest question, the surprise), **95 characters at most (user rule 2026-12-24), usually 75 to 90; never add words only to make it longer**, in the title format below, one emoji at most, curiosity without a lie (the video must answer it), no all-caps shouting, no clickbait the video does not pay off. **The famous name or main topic comes first (user rule 2026-12-29)**, as the first word or two, because phones cut the end; then the curiosity. The title gives the topic or place, the thumbnail gives the doubt: never the same words in both. Format: put the label as normal text on its own line right above the block (**BEST PICK** for the best one, then **Option 2**, **Option 3**), and inside each code block put ONLY the title, so one tap copies just the title with no label in it. The best pick comes first. After the 3 blocks, one short normal-text line on why the best pick wins. Example layout:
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
   - **With `|`**: `<Tamil + English mix> | <English search words>`. Left side: 50 characters at most, the famous name or main topic first, the whole curiosity, and it must make sense alone because phones cut the rest. Right side: simple English words people really type, usually ending in "in Tamil"; it adds a new search word (Real Cost, Business Profit) and does not just translate the left. Only one `|`.
     `Solar Panel போட்டா EB Bill உண்மையா Zero ஆகுமா? | Solar Panel Real Cost in Tamil`
     `Medical Shop வெச்சா மாசம் எவ்வளவு Profit? | Medical Shop Business Profit in Tamil`
   - **Without `|`**: one long Tamil + English title; the first 50 characters hold the main question or number, the rest is a second reason to click (Shock, Secret, கணக்கே மாறிடுச்சு). For a person's story, which nobody searches for by name, this one is often the BEST PICK.
     `₹25,000 Salary, மாசக் கடைசில வெறும் ₹312! Arvind பண்ண ஒரே Change, எல்லாமே மாறுச்சு!`
   - These are examples: take the words and numbers from the real video.
   - **Safe words**: no order to the viewer to buy, sell, invest or skip ("உடனே வாங்குங்க", "Don't Buy"); questions, losses and results are fine ("வாங்கலாமா?", "₹1 லட்சம் நஷ்டம்!", Trap, Profit). Never scam, fraud, cheating or மோசடி in a title that names a company, brand or person. The same two rules hold for the description, tags and pinned comment.
   - **Check before sending**: `python tools/title_check.py "title 1" "title 2" "title 3"` counts the characters and finds these faults; correct every FIX and read every LOOK.
2. **Thumbnail: ONE finished image from me plus 2 prompts**:
   a. **My own thumbnail image**: built by me, 1920x1080 (Full HD, under 2 MB), from the video's own pictures, on the thumbnail style below: one big subject, 2 or 3 huge words (Tamil rendered with the Noto Sans Tamil font in Chrome so letters shape correctly), high contrast, nothing small, the bottom right corner empty. The presenter only if he IS the big idea. Check it at 320 and 168 px wide; it must read in one second. Send it as an image file.
   b. **2 copy-ready prompts** for ChatGPT or Gemini, each in its own code block in chat (never a file), with **PROMPT 1 (best pick)** and **PROMPT 2** as normal text above the blocks. They are two different big ideas for the same promise: another subject, place and words, not the same picture in other colours. Under each one line: why people click it. Every prompt is complete by itself: camera, main subject, helper, a person if there is one (age, clothes, face, body, hands), colours and light, exact text in quotes with "Spell the text exactly like this", background, and the "No ..." line. "Another one" -> a subject and place not used yet in this chat. When he sends the finished picture, say honestly what works and what does not, and give one edit prompt that keeps the good parts. If a word comes out wrong, he can ask for the same picture without text. Never promise views or a click rate.
   **THUMBNAIL STYLE (user rule 2026-12-29; replaces the old two-people, two-text-lines, red-and-teal style, which looked crowded and got about 3% clicks).** One picture, understood in one second on a phone. Everything comes from THIS script, and the look changes with every video.

   **Step 1. Fill this card for yourself:**
   - The PROMISE: the one thing the title asks and the video answers.
   - The STRANGEST TRUE PICTURE in this story: something people know, in a place or state where it should not be (a train under the sea, a full shop with an empty cash box, ten cows and an empty can).
   - The DOUBT the viewer should feel, in 2 or 3 words.

   **Step 2. Build it from at most 3 things: one big subject, one small helper, the words.**
   * **One big idea**: one main person OR one main object, filling about half of the picture. No second story, no crowd of faces, no price tags, no row of icons.
   * **A helper only if it makes the idea stronger**: a tiny boat that shows how big the engine is, the cows behind the man with the empty can.
   * **The picture shows the topic, the words make the doubt.** Never ask for what the picture already shows ("Train எங்க?" over a visible train), and never words that make sense only after the video ("சொல்லாத தேதி").
   * **2 or 3 words, 1 line**, simple spoken Tamil (a number or one English word everybody uses is fine), huge and thick, one colour that stands out, dark outline, in an empty part of the picture, away from the edges. A person's face, if there is one, is large and has ONE clear feeling from the script.
   * **Do not give the answer or the whole topic away**: people who feel they already know it scroll past. The place or name stands in the title, not in the picture.
   * **Strong light and contrast**: the subject is the brightest or clearest thing, the rest is simple. Bright where the story allows it.
   * **A new look every time**: another place, colour, camera angle, subject and style than the last thumbnails (realistic photo, split view, view from above, extreme close-up, giant object next to a tiny man, before / after in one object). Never one fixed layout or colour pair.
   * Bottom right corner free (YouTube puts the video length there).
   * **Honest and safe:** the video must show or answer it. Fictional people only, never a real person's face, no company logo or brand name, no "scam" or "fraud" about a named company, no order to buy or invest, no blood, bodies or cruelty, nobody shown as bad because of religion, caste or region.

   **Step 3. Test it before sending:** say the picture in one short sentence; if it needs an "and" twice, take something out. Think of it 168 px wide: is the subject clear, can the words be read, is the question still open? When he sends the finished picture, really shrink it to 320 and 168 px, look, and say honestly what to keep and what to change.

   **Two examples** (copy the way they are built, never their topic or words):

```
Create a 16:9 YouTube thumbnail, realistic cinematic photo style, extremely clear at a very small phone size. MAIN SUBJECT, large in the centre: a big open steel cash box on a petrol station counter, seen from slightly above, completely empty except for one single coin in the corner, bright light falling into it. HELPER, small and slightly blurred behind it: a long line of cars and bikes waiting at the petrol pumps in bright daylight, so the station is clearly full. COLOURS: warm sunlight outside, cool dark steel inside the box, strong contrast. TEXT: in the free area at the top, one line, huge extra-thick yellow Tamil letters with a heavy black outline: "காசு எங்க?" Spell it exactly like this, with a clear gap from the edges, not covering the box. RULES: only 3 things in the picture: box, line of vehicles, text. Keep the bottom right corner empty. No other text, no price tags, no logos, no brand names, no watermark, no real person's face.
```

```
Create a 16:9 YouTube thumbnail, realistic cinematic photo style, extremely clear at a very small phone size. MAIN SUBJECT, filling the right half: an old city bus standing deep in a green jungle, a huge tree growing out through its roof, sunbeams falling on its front. HELPER, tiny in front of it: one fictional Tamil boy seen from behind, looking up at the bus, which shows how big it is. COLOURS: fresh bright green, faded red bus, golden light. TEXT: upper left, one line, huge extra-thick white Tamil letters with a heavy black outline: "ஏன் விட்டாங்க?" Spell it exactly like this, with a clear gap from the edges. RULES: only 3 things in the picture: bus, boy, text. Keep the bottom right corner empty. No other text, no logos, no brand names, no watermark, no real person's face.
```
   **When he asks only for the thumbnail** (nothing else of the pack is sent, no yes/no question first):
   - "Generate thumbnail" -> only the image. This needs the finished video, because it uses the video's pictures and presenter. No video yet: say so in one line and give the 2 prompts.
   - "Thumbnail prompt" -> only the 2 prompts, no image. Works after the video, or without a video when he sends a script and / or a title: read them, find the strongest promise, write the prompts from it.
   The words decide: asked for one, send that one.
3. **Description** (written as a mix of English and Tamil, like the title: Tamil script sentences with the English keywords inside them; hashtags stay English; send it in one copy block): one best description: first 2 lines carry the hook and the main keywords (they show before "more"), 1 to 2 line summary, 4 to 5 ✅ points, chapters with timestamps from the topic changes (`plan.py info` prints them; first at 0:00, short topic titles, no "Part 1"; add 1.5 s to every one after the disclaimer card), one easy comment question, subscribe line, **"Sources:" with the links of the script's source list** (one per line: short name + link, the 3 to 6 that carry the biggest numbers; only real links from the script chat or that you opened yourself, never an invented one; without a list, leave this part out and say so in one line), the disclaimer text, 6 to 9 hashtags (the first 3 are the most relevant).
4. **Tags**: one comma-separated list for the Tags box (under 500 characters): the main topic in English and Tamil, place names, key people or things, common spellings and misspellings, what people would search ("tamil explainer", "tamil news"), and the name of the channel he picked for this video ("profit logic tamil", "vishayam untold" or the custom name).
5. **Pinned comment**: one short English question that is easy to answer (for example a 1/2/3 choice), to post and pin.
6. **Results**: only when he asks, save or use the video list (THE TWO LISTS ON GITHUB in SKILL.md). Never ask for the numbers yourself.
No subtitles unless asked.

**Thumbnail recipe for my own image**: point 2, with the strongest picture of the video as the one big subject. Keep all text inside the frame.

## SHORTS (optional, only when the user asks)
Vertical 1080x1920 cuts of the 2 or 3 strongest moments (30 to 59 s each): re-frame the scene for 9:16 (pictures and animations centred, big heading on top inside the safe zone, no text in the bottom 25% or right edge), keep the voice, and end with the vertical **subscribe card** (signboard with the channel name, hand tap, bell, small sounds) for the last 3 to 4 s.
