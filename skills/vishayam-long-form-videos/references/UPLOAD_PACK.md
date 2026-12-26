# Upload pack and Shorts

## UPLOAD PACK (after the full video)
**When it happens:** only after the FULL video is finished and delivered (not after the first 2 minutes). Right after delivering the video, ask the user exactly one question: **"Do you want the rest now (3 titles with the best pick marked, 1 thumbnail + 2 prompts, description, tags, pinned comment)? yes / no"** (use AskUserQuestion with yes/no, or plain text if it is unavailable). If yes, send everything below in one go, no more questions. If no, stop and do not bring it up again unless they ask.
Everything is built for maximum reach and click rate (CTR) on YouTube, in the viral style for a Tamil explainer. Give only the best single choice for each, ready to paste, except the title (3 titles, one marked BEST PICK) and the thumbnail prompts (2). Before writing, re-read the script and find the video's strongest hook: the biggest number, the sharpest question, the surprise or the twist. The title, thumbnail and first description line all promise that same one thing, and the video must deliver it.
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
2. **Thumbnail: ONE finished image from me plus 2 prompts**:
   a. **My own thumbnail image**: built by me, 1920x1080 (Full HD, under 2 MB), from the video's own pictures and the presenter: one strong subject (face, eyes, action or a huge number), the presenter pointing or surprised, 2 to 4 big words (huge yellow number or white question word with thick black outline; Tamil rendered with the Noto Sans Tamil font in Chrome so letters shape correctly), one red or yellow badge, high contrast, nothing small, the bottom right corner empty, built on the thumbnail style below (layout, colours, two-line text, one real number and one "₹?"). Check it at phone-feed size (about 320 px wide); it must read in one second. Send it as an image file.
   b. **2 copy-ready prompts** for ChatGPT or Gemini, each in its own code block in chat (never a file), with **PROMPT 1 (best pick)** and **PROMPT 2** as normal text above the blocks. They are two different ideas for the same promise: another layout, other people, another reaction and other words, not the same picture in other colours. Under each one line: why people click it. Every prompt is complete by itself: layout, each person (age, clothes, face, body, hands), object, exact text in quotes with "Spell the text exactly like this", background, and the "No ..." line. "Another one" -> a layout and people not used yet in this chat. When he sends the finished picture, say honestly what works and what does not, and give one edit prompt that keeps the good parts. If a word comes out wrong, he can ask for the same picture without text. Never promise views or a click rate.
   **THUMBNAIL STYLE (user approved 2026-12-24; learned from the 31 videos of a Tamil business channel, where many of the most watched ones asked one simple money question about something everybody pays for).** The look stays the same in every video; the people, feelings, place, objects, numbers and layout come from THIS script and change every time.

   **Step 1. Read the script and fill this card for yourself (never skip it):**
   - WHO pays or loses, and WHO earns or wins? Take the person's age, gender, job and district from the script.
   - WHAT is the topic object or place that everybody recognises in one second?
   - The strongest REAL number, and the answer to HIDE.
   - The FEELING of each person in the script's strongest moment.
   - The money QUESTION in 2 to 5 words.

   **Step 2. Choose the layout that fits the story:**
   | Layout | Use it when | Picture |
   |---|---|---|
   | 1 Loser and winner | somebody earns from somebody | one person on each side, the topic object big in the centre |
   | 2 Comparison | A vs B (or A, B, C) | 2 or 3 panels, one person per panel with the thing, a glowing line between them |
   | 3 Happy owner | how much a business earns | the business fills the picture, one owner counting money |
   | 4 Trap or metaphor | hidden cost, trick, loan | the topic as one simple picture idea (bait on a hook, a leaking pot of coins, a maze, a tug of war) |
   | 5 Rise and fall / before and after | a story over time | the same place or person in two times, torn or split in the middle |

   **Step 3. Cast new people every time.** Never fall back on "worried moustache uncle on the left, smiling young man on the right". Take them from the script and vary age (college student to grandmother), gender, body, hair, clothes, job (nurse, auto driver, IT worker, farmer, housewife, tailor, delivery rider, shopkeeper, retired teacher), alone, couple or family. If the chat shows an earlier thumbnail, nobody in the new one may look like the people in it.
   **Reaction = the script's feeling, with a matching body and hands**, never only "shocked": doubtful (one eyebrow up, arms crossed), cheated (tight jaw, bill crushed in the fist), tired (hand on the forehead, empty purse), calculating (phone calculator, eyes up), secret (finger on the lips), proud (chin up, keys in hand), greedy smile (counting notes), relieved, jealous side look, arguing face to face, begging, laughing. The two people always feel different things. Most of them hold something from the topic.

   **Step 4. The fixed look (this is the channel's own look):**
   * **Two lines of text**, Tamil + English, 2 to 5 words together, across the full width: line 1 huge white letters with the search word in yellow and a black outline; line 2 the money question in yellow on a bright red box. In layout 2 and 3 the text may stand below or on the free side.
   * **Dark red against teal blue** in the background (loss side red, gain side teal), strong glow around the people.
   * **One real number and one hidden "₹?"**: the number big and red on the object somebody holds, the "₹?" on a yellow tag. Only numbers that are in the script.
   * The topic object very bright, everything else simpler and darker. At most 3 main things. Clear at phone size (about 320 px wide). Bottom right corner free (YouTube puts the video length there).
   * The text does not repeat the title word for word.
   * **Honest and safe:** the video must show or answer it. Fictional people only, never a real person's face, no company logo or brand name, no "scam" or "fraud" about a named company, no order to buy or invest, no blood or cruelty, nobody shown as bad because of religion, caste or region.
   **Two examples** (copy the way they are built, never their people, topic, words or numbers):

```
Create a 16:9 YouTube thumbnail, bold Indian business-story style, semi-realistic digital painting with crisp outlines, very high contrast and saturated colours. LEFT: a fictional middle-class Tamil man in his 40s with glasses and a moustache, plain light green shirt, large, waist up, shocked and confused, one hand open as if asking why, the other hand holding a simple clean electricity bill with one huge red number "₹4,800". CENTRE: a Tamil Nadu house in evening light, a little dark, with huge shiny blue solar panels covering the whole roof, the brightest object in the picture. RIGHT: a different fictional man, a solar shop owner in a dark blue shirt, large, waist up, arms crossed, confident happy smile, looking at the first man. In front of him, a little left of the corner, stacks of ₹500 notes with a bright yellow price tag showing "₹?" in thick black letters. TOP TEXT in two lines across the full width: line 1 "SOLAR போட்டா", SOLAR in yellow and போட்டா in white, huge thick letters with a heavy black outline; line 2 "லாபம் யாருக்கு?" in huge yellow letters inside a bright red box. Spell the text exactly like this. BACKGROUND: strong dark red on the left, strong teal blue on the right, bright glow around both people. Faces and text must be clear at a very small size. Keep the bottom right corner free. No other text, no logos, no brand names, no watermark, no real person's face.
```

```
Create a 16:9 YouTube thumbnail, bold Indian business-story style, semi-realistic digital painting with crisp outlines, very high contrast and saturated colours. TWO PANELS split by a glowing yellow lightning line. LEFT PANEL, dark red: a fictional young Tamil woman, an IT worker with a ponytail, yellow kurti and an ID card without text, large, waist up, tired, one hand on her forehead, the other hand holding a rent receipt with one huge red number "₹15,000", a small apartment door behind her. RIGHT PANEL, teal blue: a fictional Tamil auto driver in his 50s, grey hair, khaki shirt, large, waist up, proud but unsure, chin up, one eyebrow raised, holding up a big shining house key with a bright yellow tag showing "₹?" in thick black letters, a newly built small house behind him. TOP TEXT in two lines across the full width: line 1 "வாடகை VS சொந்த வீடு" in huge thick white letters, VS in yellow, heavy black outline; line 2 "யாருக்கு நஷ்டம்?" in huge yellow letters inside a bright red box. Spell the text exactly like this. Strong glow around both people. Faces and text must be clear at a very small size. Keep the bottom right corner free. No other text, no logos, no brand names, no watermark, no real person's face.
```
   **When he asks only for the thumbnail** (nothing else of the pack is sent, no yes/no question first):
   - "Generate thumbnail" -> only the image. This needs the finished video, because it uses the video's pictures and presenter. No video yet: say so in one line and give the 2 prompts.
   - "Thumbnail prompt" -> only the 2 prompts, no image. Works after the video, or without a video when he sends a script and / or a title: read them, find the strongest promise, write the prompts from it.
   The words decide: asked for one, send that one.
3. **Description** (written as a mix of English and Tamil, like the title: Tamil script sentences with the English keywords inside them; hashtags stay English; send it in one copy block): one best description: first 2 lines carry the hook and the main keywords (they show before "more"), 1 to 2 line summary, 4 to 5 ✅ points, chapters with timestamps from the topic changes (`plan.py info` prints them; first at 0:00, short topic titles, no "Part 1"; add 2 s to every one after the disclaimer card), one easy comment question, subscribe line, **"Sources:" with the links of the script's source list** (one per line: short name + link, the 3 to 6 that carry the biggest numbers; only real links from the script chat or that you opened yourself, never an invented one; without a list, leave this part out and say so in one line), the disclaimer text, 6 to 9 hashtags (the first 3 are the most relevant).
4. **Tags**: one comma-separated list for the Tags box (under 500 characters): the main topic in English and Tamil, place names, key people or things, common spellings and misspellings, what people would search ("tamil explainer", "tamil news"), and the name of the channel he picked for this video ("profit logic tamil", "vishayam untold" or the custom name).
5. **Pinned comment**: one short English question that is easy to answer (for example a 1/2/3 choice), to post and pin.
6. **Results**: only when he asks, save or use the video list (THE TWO LISTS ON GITHUB in SKILL.md). Never ask for the numbers yourself.
No subtitles unless asked.

**Thumbnail recipe for my own image**: the look of point 2 with the video's presenter as one of the people, his pose and face matching the script's feeling; if only one person fits, layout 3. Keep all text inside the frame.

## SHORTS (optional, only when the user asks)
Vertical 1080x1920 cuts of the 2 or 3 strongest moments (30 to 59 s each): re-frame the scene for 9:16 (pictures and animations centred, big heading on top inside the safe zone, no text in the bottom 25% or right edge), keep the voice, and end with the vertical **subscribe card** (signboard with the channel name, hand tap, bell, small sounds) for the last 3 to 4 s.
