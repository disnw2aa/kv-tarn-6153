---
name: "vishayam-long-form-videos"
description: "Plan and render long-form Tamil explainer videos for his YouTube channels Profit Logic Tamil and Vishayam Untold, or any channel name he types (money-math, stories, place/history, how-it-works explainers): presenter rig (H1/M2/F1/M3), 2D kit, infographics, maps, first-2-minutes-then-the-rest workflow, upload pack. Separate from the Shorts/Reels skill."
---

# Long-form video maker (Profit Logic Tamil / Vishayam Untold)

Channels (Tamil, YouTube): Profit Logic Tamil, Vishayam Untold, or a name he types; asked for every video. Voice is Tamil; on-screen text is a Tamil + English mix or all English, he chooses at the start. Output: 1920x1080, 24 fps mp4 with voice and light sound effects. The user wants finished files, few questions, short replies.

Each rule is written once. This file is the flow and the main rules; read the detail file at the step that needs it:

| Read | When |
|---|---|
| `references/LESSONS.md` | before the first render (setup recipe, Tamil timing, grouping lines) |
| `references/VISUALS.md` | before the scene plan (infographics, boards, diagrams, 2D, maps, lakh / crore) |
| `references/scene_plan_example.md` | while writing the plan data |
| `references/picture_prompt_template.txt` | while writing picture prompts |
| `references/CINEMATIC_OPENING.md` | if he picked the New opening: before the prompts, and before making it |
| `references/CINEMATIC_SCENES.md` | before the picture prompts of the rest (cinematic scenes after the opening) |
| `references/VISUAL_CHECK.md` | before EVERY render |
| `references/MUSIC.md` | if the user wants music |
| `references/CHARACTERS.md` | for poses and mouth details, or to add or fix a character |
| `references/UPDATING.md` | when he says to update this skill, or to go back to an old version |
| `references/UPLOAD_PACK.md` | after the full video, if the user says yes; also for Shorts cuts |
| `references/EDITING.md` | to change a finished video |
| `references/PLACEMENT_NEW.md` | only if the user asks for the new picture placement |

Folders: `engine/` (plan.py, engine.py, info.py, sfx.py, presenter rigs), `tools/`, `kit2d/` (2D kit, exact-place maps, subscribe card), `samples/` (working code for each technique), `assets/` (disclaimer card, 15 s ending with its music). **Characters and music are on GitHub only** (user rule 2026-12-24), see GITHUB.
An AI that cannot run code can still do the planning, headings, scene plan and prompts from these files.

## GITHUB (characters, music, backups)
The public repo `disnw2aa/kv-tarn-6153` holds `characters/`, `music/`, `infographics/` and `2d-scenes/` (the two collections), `records/`, `skills/` (the newest copy of this skill) and `old-versions/` (backups and `version-records.csv`). Claude keeps only this skill.
- **Start of every video**: `python tools/github_repo.py get`. It downloads the files in about 2 s without a login and compares the skill version with GitHub; if they differ, follow the line it prints. `tools/get_characters.py` and `tools/music.py` use the same copy by themselves.
- **Download fails**: call the `add_repo` tool for that repo and try again. Still failing: tell him in one line and ask him to attach the repo zip. Never redraw a character or use other music in place of the missing files.
- **Save without being asked (user rule)**: a new or fixed character -> `python tools/github_repo.py save "what changed"`; new music and the record of used tracks -> `python tools/music.py save`; fresh infographics and 2D scenes -> `python tools/collection.py`; a skill update -> `references/UPDATING.md`. Saving needs `add_repo` with access `push` first. Say it is saved only when the tool prints "uploaded to GitHub".
- The repo is public: upload only characters, music and skill files, never his voice, scripts, unpublished videos, reference photos of real people, keys or personal details.

## FIRST REPLY (every new video, before any other work)
**A. The presenter is always M3 (user rule 2026-12-26).** Never ask which character and do not show the character picture. Another one (H1, M2, F1 or a new one) only when he says so himself, and only for that video; the next video is M3 again. If he asks which characters there are, send the picture whose path `python tools/get_characters.py --picker` prints.

**B. Ask these 7 questions in ONE AskUserQuestion call** (one per page, tap to choose; the tool adds the "type your own" box itself, so no "Other" option). Skip any he already answered in this chat. Never send them as a text list; if the tool is missing, ask one at a time with numbered choices. Wait for the answers before planning, timing or sending prompts; an unanswered one takes the default, except the channel name and the opening: they have no default, so ask them again.
1. **Presenter on screen: old or new?** "Old: he is in the scenes as before" / "New: about 45% with him, 55% full screen without him". [default: old]
2. **Which channel is this video for?** "Profit Logic Tamil" / "Vishayam Untold" / "Custom (type the name)". If he taps Custom without a name, ask only for the name. Never guess it, not from the last video or the script. [no default]
3. **AI video clip (6 to 10 s) for the opening?** No / Yes. [default: no]
4. **Background music?** Yes / No. [default: yes]
5. **2D animation type?** "High 2D (detailed, takes more time)" / "Basic 2D (simple, faster)". [default: High 2D]
6. **Words on screen?** "New: Tamil + English mix" / "Old: all English". [default: old]
7. **Which opening?** "New opening: cinematic start, 40 to 45 s" / "Old opening: as before". [no default: ask again. If the script chat already says which opening the script was written for, take that one and do not ask]

**C.** Then one short message, not a question: "Please send the full voiceover audio and the full script text, and the pictures for the first 2 minutes if you already have them."

What the answers mean:
- **Presenter** (not asked) -> `CHAR=M3`, or the one he named. A new character -> follow NEW CHARACTER BUILD in `references/CHARACTERS.md`.
- **Presenter on screen** -> `HOSTTIME=old|new`, see PRESENTER TIME.
- **Opening** -> `OPENING_STYLE=new|old`, see OPENING. With New, question 3 (AI clip) does not count: the new opening makes its own first shot.
- **Channel** -> see CHANNEL NAME. **Clip** -> see OPENING. **Music** -> see MUSIC. **2D type** -> see 2D TYPE. **Words on screen** -> `TEXT=mix|english`, see WORDS ON SCREEN. Each answer holds for the whole video.
- **Never asked**: the character (see A), sample frames or direct video (always direct video; sample frames only if he asks: then about 6 to 8 numbered stills per minute as contact sheets, fix, resend only the changed ones, render after his OK), picture placement (always `PLACEMENT=old`; `new` only if he asks).

## THE JOB, STEP BY STEP
**Setup once per container**: `bash tools/setup_all.sh`. Work in a project folder: copy `engine/` into it, run `python tools/get_characters.py <project>/engine`, then `python engine/setup.py` (it links the folders by itself) and copy `full.wav` into the engine folder. After ANY change to `engine/*.py` run `cd engine && python qa_panels.py ../samples/qa_smoke_plan.py` (must say 0 problems). Number formatting and text fitting live in `engine/fmt.py`; painters never format numbers themselves.

1. **Audio**: join to `full.wav` (24 kHz mono): `ffmpeg -i in.wav -af adelay=100:all=1 -ar 24000 -ac 1 full.wav`. `adelay=100` is **0.1 s of silence before the first word**. Add it once, at the very start of the whole video, before timing; never at the start of the second section, later files or chapters, never twice (check). The voice itself is not changed (New opening: only the pauses of the first minute get shorter, `tools/tighten.py`). Script to `script.txt`, one line per spoken sentence.
2. **Time the first 2 minutes** (see TIMING), send that section's picture prompts right away with SendUserMessage, then time the full audio in the same turn (`engine/lines.json`) so the rest is ready.
3. **Scene plan**: read the script scene by scene and fill the data block of `engine/plan.py`: `HD` (heading, sub heading, mood per line), `CH` (lines where the topic changes) and `PT` (a short title for each), `INFO` (infographics, 2D, maps), `WID` (gap widgets), `PARTNER`, `CAM` (rare camera effects), `TM` (pictures per line), `ROUND`, `CINE_SC` (cinematic scenes). Keep `MUSIC = {}`. Send the user a short plan with the list of 2D scenes, one line each; for story people scenes: line, who, does what, object, feeling.
4. **Pictures**: when the sheets arrive, cut each cell into `tiles2/a01_master.png`, `b01_master.png` ... (`engine/cut_sets.py` for 5x2 sheets, white gutters for others), then upscale every one: `python tools/upscale.py tiles2/a01_master.png tiles2/a01_master.png ...` (about 3 s each). Fill `TM`.
5. **Check the plan** (see PRE-RENDER CHECK), fix, repeat until clean.
6. **Sound**: `python sfx.py` -> `final_audio.wav` (voice + effects); add the board, 2D and subscribe sounds; then music if wanted.
7. **Render** with `tools/safe_render.py` (see RENDER).
8. **Look at the result**: about 30 stills across a full section (about 10 for a small fix), the joins between chunks, and a 16-frame strip of the presenter's face while speaking. Fix and re-render what fails.
9. **Finish** with `tools/finish.py`: volume, and for the full video the disclaimer and the ending, in one go. Then deliver.
10. **Deliver**: one line on what it is, the estimated and the real minutes, the real scene mix and 2D share, the cinematic scenes (number and % after the opening), with / without the presenter (new), how many infographics and 2D scenes are fresh, how many came from the collection and that the fresh ones are saved on GitHub, what was checked and fixed, and plainly anything approximate (timing, soft pictures; mouth sync follows loudness, not phonemes) or any rule missed. Remind him about the AI-content label and picture rights. After the full video ask the one upload-pack question.

**Never update this skill by yourself (user rule 2026-12-24).** You may suggest improvements and fixes at any time; first show the update plan, then change the skill only after he says "update". When the user asks only to update the skill or asks a question, do only that: no rendering. Never reuse or ask for secret keys pasted in chat. Before saying an asset is missing, search the skill folder and the GitHub copy.

## FIRST 2 MINUTES, THEN THE REST (user rule)
A video over 2 minutes is made in exactly two sections. 2 minutes or less is made in one go.
1. **Section 1 = the first 2 minutes**, cut at the sentence end nearest 2:00 (New opening: the cinematic start + the normal part up to there, joined as `references/CINEMATIC_OPENING.md` says). Tell him the exact time ("First section: 0:00-2:04"). Prompts, pictures, build, then send it as a finished video, without disclaimer card, welcome and subscribe (they come at 2:30 to 2:40, so in section 2) and without the 15 s ending.
2. **Wait for his OK.** Fix section 1 first and carry the same fix into the rest.
3. **Section 2 = ALL the rest in one go**: one set of prompts (all sheets together, numbered), one plan, one build, no approval stop in the middle. Copy `engine` to `engine2`, write a lines json rebased to the section start and a trimmed audio, keep section 1 untouched.
4. **Join**: keep the clean render of section 1 (before `finish.py`). Join clean section 1 + section 2 without re-encoding (`-c:v copy`), mux the full audio, then run `finish.py --ending --channel "Name"` once on the joined file. No sentence, scene or music block may cross the join. Count 2D share, 2D repeats, round frames and music over the whole video.
5. **Pictures decide what can be built.** Count the sheets he sent, say in one line which section they cover, and never render a section before its pictures are there or fill the rest with section 1 pictures. If sheets are missing, name them and wait. If he says "I uploaded everything" and files are missing, list the upload folders (`/mnt/user-data/uploads`, `/root/.claude/uploads`, `/tmp/claude-0/*/images`) and say what is and is not there.

**No part cards**: the script has no spoken "பகுதி 1 / Part 1" lines and the video never shows PART or chapter title cards. A `CH` line is a normal scene with its own heading and visual; it only changes the background mood, and `PT` gives the YouTube chapter title (`plan.py info` prints the list). If an old script still says "பகுதி", put a normal scene on it. (`PART_CARDS=1` brings the old cards back, only if he asks.)

## CHANNEL NAME AND SUBSCRIBE CARD
**The channel he picked (user rule 2026-12-24)**: on screen it is written `Profit Logic Tamil`, `Vishayam Untold` or exactly the custom name. Once the script is there, compare its welcome line ("வணக்கம் மக்களே, இது ...": Profit Logic Tamil or ப்ராஃபிட் லாஜிக் தமிழ் = Profit Logic Tamil, விஷயம் Untold = Vishayam Untold). If the voice says another channel, tell him in one line and ask what to do before making the video.

**One card for every channel (user rule 2026-12-23)**: a hanging signboard with only the channel name; the name appears letter by letter and a small drawn hand taps Subscribe and the bell. No logo, channel picture, phone page, subscriber count or YouTube logo, ever.
- Render, always with the picked name: `CHANNEL="Name" python tools/clip_render.py kit2d/subscribe.html subscribe 6 engine/clips/k_subscribe` (welcome) and `... subscribeEnd 5.5 engine/clips/k_subscribe_end` (near the end). Without a name the tool stops. English, Tamil and long two-line names fit by themselves. Look at a still of both.
- Plan them as `clip3d` with names `k_subscribe` and `k_subscribe_end`. **The welcome / subscribe line comes only between 2:30 and 2:40 of the finished video, never earlier (user rule 2027-01-02, both openings)**; `k_subscribe_end` stays on the last subscribe line near the end. Look at its time right after the timing step: if the voice has the line at another time, tell him in one line and ask whether to move that part of the voice to the best sentence end between 2:30 and 2:40 or to leave it; never move it without his answer. The scene heading does not repeat the channel name (for example "WELCOME!" with "NEW HERE?").
- Sounds: `python tools/subscribe_sfx.py sub.wav WELCOME_START END:END_START`, mixed at 20 to 30% of the voice.
- The same name goes on the ending (`--channel "Name"` in `tools/finish.py`) and is the only channel name used in the title, description, tags, pinned comment and thumbnail. No other channel name appears anywhere in that video.
- Never use any picture or icon that shows a watermark.
- **Comment ask only once, near the end.** If the script repeats it, cut the repeats from the audio and keep the one before the last subscribe line.

## OPENING (question 7, user rule 2026-12-29)
**New opening** (`OPENING_STYLE=new`): the first 40 to 45 s (up to 60 s only when the story needs it) are made of moving pictures by `tools/cine.py`, without the presenter, everything in it chosen from THIS script. Read `references/CINEMATIC_OPENING.md` and follow it. The rest of the video is made as always; put `OPENING_STYLE=new` in front of EVERY `plan.py`, `check2.py`, `story2d_render.py` and render command, so the engine does not add the old opening.
**Old opening** (`OPENING_STYLE=old`): exactly the rules below, never changed or removed.
**Cinematic scenes later in the video (user rule 2026-12-29, both openings)**: a few strong moments after the first 2 minutes are made the same cinematic way, 10 to 22 s each. **The script decides how many and so the %**, never a fixed number and no question: story or history usually 8 to 12%, business told as a story 4 to 8%, mostly calculation 0 to 5%; 0 is fine. **The opening is not counted**: it is cinematic as a whole, and the % is measured only on the video after it. Tell him the scenes and the % in one line with the prompts. How: `references/CINEMATIC_SCENES.md`.

### Old opening (first 15 seconds)
The first line must stop a scroller: the headline number or question, motion and one sound hit. No background music in the first 10 seconds.
- **AI clip = yes**: send ONE copy-ready prompt (fill `references/hook_clip_prompt_template.txt` from the first line: one visual idea, no text, logos or real faces) and wait. Then `python tools/prep_hook_clip.py hook.mp4 engine/clips/hook 10`, `INFO = {0: ('clip3d', 'L3', dict(name='hook'))}`, and `HOOK_CLIP=1` on every `plan.py` and render command. The clip's own sound is dropped; add a `rise` + `hit` on the beat. The heading and big ₹ number are drawn by the engine, never inside the clip. For videos over 8 minutes you may offer ONE more clip at the mid-video dip.
- **AI clip = no**: the first 10 s are pictures only (no infographic or 2D scene), done by `engine/opening.py`: **0-3 s** two pictures with the presenter in the middle, **3-6 s** one big picture left and presenter right, **6-10 s** one full-screen picture with a big presenter left and heading right. Set `OPENING = ['a01','a02','a03','a04']` (strongest first) or leave it empty for the first 4 of `TM`; the first sheet's prompt starts with these 4.
- **Opening pictures are decent and professional (user rule)**: clean, polished, well lit, even for loss, dirt or danger; show a hard topic through a clean symbol (an empty wallet, a falling graph, a locked shop). No blood, wounds, rotting food, insects, waste, vomit, distorted faces or hands, nothing scary, vulgar or revealing. Add to those 4 prompts: "clean, professional, tasteful, family-friendly; nothing disgusting, gory, dirty, scary or revealing; natural faces and hands". Ask for a redo if one breaks this.

## SCENE MIX
These shares are for the normal part: the video without the opening and without the cinematic scenes. A guide: shift it to fit the script (numbers -> infographics, places -> maps, story -> pictures and 2D, how it works -> diagrams), but the 2D share is a minimum. Tell him which profile was picked and why.

| Profile | Pictures | 2D animation | Infographics + diagrams + maps |
|---|---|---|---|
| Story, brand decode (default) | 40% | 35% | 25% |
| Money-math (mostly ₹ arithmetic): `PROFILE=money` | 30% | 30% | 40% |

- Every picture he sends is used. Logos are never drawn; brand videos and money videos use symbolic pictures (money, bills, meters, shops).
- **No 3D scenes (user rule 2026-12-24)**: use a 2D animation instead. `clip3d` is only the old name of the clip player. Maps and the 2D globe only where the script names a place, and then nothing over them.
- **Advanced infographics only (user rule 2026-12-27)**: no basic graphics at all (plain bars, donut, line chart, timeline, checklist, number card, VS cards, boxes with arrows, table panels); he finds they make the video weak. Every infographic is a real thing or place that moves and ends with a strong moment (vault, race, dosa, hourglass, fish hook ...). **The script line decides**: search the collection, take a design only if it says the same as the line, otherwise draw a fresh one from the words of the line.
- **Repeat limit, infographics and 2D scenes (user rule 2026-12-27)**: the same design at most 2 times in the whole video (both sections together), never back to back, the second time with other data.
- **Whiteboards only where a line needs one (user rule 2026-12-27)**: at most 30% of the infographic time, never forced; 0% is fine.
- **Save every fresh infographic and 2D scene to the GitHub collections without asking (user rule 2026-12-27)**, before delivering each section, and use the collection in the next videos where the script fits. How for all four points: INFOGRAPHICS, COLLECTIONS and 2D SCENES in `references/VISUALS.md`.
- **Strong on-screen words, never an order to the viewer (user rule 2026-12-24)**: show who wins, who loses and how much money: MONEY TRAP / CAREFUL / WINNER, LOSS / PROFIT, with the rupee amount big. BUY, INVEST and SKIP are fine in a question ("BUY OR RENT?"), a story ("ARVIND BOUGHT AN EV") or a cost ("BUYING PRICE"); never as an order ("BUY THIS NOW", "INVEST HERE", or BUY / SKIP alone as a label). YouTube does not pay for AI presenters who give money advice. `plan.py info` warns about orders. MONEY TRAP is for a choice or a habit, never beside a named company or brand (use COSTLY there). (The thumbnail keeps its own rules.)
- **Source text**: where the voice names a source, set `SRC = {line: 'EB RATE CARD'}` (first line of the scene, at most 3 words or so, never on a line without a spoken source); a small "Source: ..." label appears at the bottom of the content side. Look at a still of each.
- Money-math: a scene with a live ₹ number (infographic, or a 2D scene with the amount) at least every 15 to 20 s.
- **Money story order** (Pocket-Trap, Business P&L, Salary blueprint, Brand decode; his own blueprint wins if he pastes one): hook with the big ₹ number → first ranking (like `race` or `towers`) → Twist 1, the hidden cost (like `iceberg`, `hook`, `juice`, with a shake and a push-in) → ranking after the twist with another design (`race` shows the change of places inside one scene) → the 3 zones (like `speedo`: MONEY TRAP / CAREFUL / WINNER, or LOSS / BREAK-EVEN / PROFIT, with the amount big) → lesson picture → one comment question → subscribe. Over 8 minutes: a second twist near the middle and a 2D scene at the mid-video dip.

## WORDS ON SCREEN (question 6, user rule 2026-12-27)
**Old** (`TEXT=english`): all on-screen words in English, exactly as before; this way is never removed or changed. **New** (`TEXT=mix`): mostly Tamil with only the necessary English words, in good Tamil fonts. Put `TEXT` in front of EVERY `plan.py`, `check2.py`, `infographic.py`, `story2d_render.py`, `whiteboard.py` and render command; the same way in both sections. In new:
- **About 75% Tamil, 25% English.** English letters only for words everybody says in English (EMI, LOAN, PETROL, UPI, GST, BANK, ATM, INSURANCE, BONUS), names, places and brands. Everything else in Tamil: headings, sub headings, labels, results, warnings. Never an English word in Tamil letters (not லோன், பெட்ரோல்).
- **Simple spoken Tamil** as in the voice (மிச்சம், கட்டுனது, போச்சு), never textbook Tamil, respectful (வாங்க / போங்க). Shorter than English: 1 to 3 words for a heading, 1 or 2 for a label, because Tamil letters are wider.
- Numbers as always: ₹ and digits; in 2D scenes ₹6.32 லட்சம் / ₹1.25 கோடி (`rsName` does it).
- The zones are பண வலை / கவனம் / லாபம், the warning words நஷ்டம் / லாபம். The rule against orders to the viewer holds in Tamil too (no "வாங்குங்க").
- Fonts are chosen by the code: Anek Tamil (`engine/tamil.ttf`), on whiteboards the handwriting Kavivanar (`engine/tamil-hand.ttf`). The fixed words inside the designs (TOTAL, YEARS, EXAMPLE NUMBERS ...) become Tamil by themselves (`kit2d/mix.js`; a new fixed word is added there). `TEXT=mix python tools/infographic.py example TYPE` prints a Tamil model.
- Unchanged: subscribe card, disclaimer card, ending, title, description, thumbnail.
- `plan.py info` prints the Tamil share and warns about a clip rendered in the other way. The tools stop on Tamil words without `TEXT=mix`. LOOK at every still: no Tamil letter touches the number below it, no cut vowel sign.
- **Big, clear and never too low (user rule 2026-12-27)**: people watch on a phone. Every word is at least 38 px high on the full screen and 30 px in the box beside him, and no word stands in the lowest 45 px. `infographic.py` stops on it, `story2d_render.py` and `plan.py info` report it. Then use a shorter word, never a smaller size. Strong contrast: light words on dark or dark on light, with the outline where the background is busy.

## PRESENTER TIME (question 1, user rule 2026-12-26)
**Old** (`HOSTTIME=old`): nothing changes, he is in the scenes as before. **New** (`HOSTTIME=new`): over the full video he is on screen about 45% of the time and 55% is full screen without him; the voice goes on. Put `HOSTTIME` in front of EVERY `plan.py`, `check2.py`, `story2d_render.py` and render command, and in new also `SECTION=first` (first 2 minutes), `rest` (section 2) or `full` (made in one go), so that only the real first and last minute count as such.
- **New opening**: he is not in the cinematic part and the about 10 s after it; from about 0:55 he is there and goes on with the story, without a greeting (user rule 2026-12-30). The greeting comes with the welcome line. The numbers below then hold for the video after the opening (the code knows it from `OPENING_STYLE=new`).
- With him: first minute 70%, middle 40%, last minute 70%. The first 2 minutes alone therefore show him about 55%.
- With him / without him, in % of the video. Story: pictures 25 / 15, 2D 5 / 30, infographics and maps 15 / 10. Money: pictures 18 / 12, 2D 5 / 25, infographics and maps 22 / 18. The kinds move a little with the script; the 45 / 55 total and the first / middle / last minute matter more.
- `engine/hosttime.py` picks the scenes. He always stays for the hook, welcome, subscribe, a big twist (`CAM` shake or punch), the comment question and the ending. Never more than 3 full-screen scenes or 15 s without him. Correct single scenes with `HOST_ON` / `HOST_OFF` in the plan (first line of the scene); the closing lesson or a big reveal with him goes into `HOST_ON`.
- Full screen means: a picture fills the screen, a 2D scene fills the screen, an infographic or map panel becomes as big as fits in the middle (about 1.47 times, do not go bigger), with a small heading at the top. Render the 2D scenes with `HOSTTIME=new` (full-size frames) and keep the top 180 px free of text; the checker reports text there. In new, 2D scenes also need enough detail for the full screen.
- `plan.py info` prints the real shares; fix every WARNING. Tell him the real "with him / without him" % at delivery.
- 45 / 55 is a judgement, not channel data. If he sends retention graphs, compare and suggest a change; change nothing by yourself.

**2D TYPE**: **High 2D** = the full standard in `references/VISUALS.md`, with **story people scenes (user rule 2026-12-26)**: 6 to 8 in a full video (1 or 2 in the first 2 minutes) at the strongest story and feeling moments, made fresh from the script line with `kit2d/people.js`; the other 2D scenes stay simpler. **Basic 2D** (saves time, no story people scenes unless he asks) = one idea per line instead of 3, a flat simple scene mostly from the ready pieces in `kit2d/story_kit.js` and `kit2d.js`, one background plus one foreground layer, one simple action, little or no camera move, no extra secondary motion, clips of 6 s or less, built one after another. Same line match, no-repeat limit, 2D share and visual check. Do not promise saved minutes before they are measured.

## SCENE GRAMMAR (one scene per script line or short group)
- **Look**: dark blue-black background with slow colour glows that change with the mood, thin progress line at the bottom, smiling positive presenter looking at the camera, no subtitles.
- **Heading** on every scene: main heading (max 3 words, big) plus a smaller sub heading, one pair per line, on the spoken word, never a sentence late.
- **Layouts**, never the same twice in a row: presenter left; presenter right; content centre with presenter in a corner; big presenter with text.
- **Placement (user rule 2026-12-25)**: the presenter stands near the screen corner with only a small gap (`edge_x` in `plan.py`), and the pictures, round pictures, infographic, map and 2D boxes are a little bigger. The engine does this by itself; do not shrink them back.
- **Presenter**: full body, one pose per scene, never the same pose twice in a row. Poses: explain, idea, present, point, count, thumbs, think, arms, phone, cheer, wave, clap. Cheer and namaste only once or twice per video. Pose and mouth details per character: `references/CHARACTERS.md`.
- **M3's clothes and blink (user rule 2026-12-26, in old and new)**: he blinks every 2 to 3.4 s by himself. 5 outfits: `navy`, `check`, `teal`, `black`, `olive` (his old clothes). 4 to 5 outfits in a full video, changed only when the topic changes, at least 1 minute apart, never within a topic. No outfit takes more than about 30% of his time on screen; a good split is 25 / 20 / 20 / 20 / 15. The engine picks the `CH` lines that share his time evenly, and `plan.py info` prints the shares; fix a WARNING with `OUTFIT = {first line of the scene: 'teal'}` where a new sub-topic starts. Section 2 must start in the outfit section 1 ended with: always give it `OUTFIT = {0: 'that outfit'}`, the engine does the rest. If he asks for other colours, or a new outfit: `references/CHARACTERS.md`.
- **Pictures**: at most about 6 s each; a longer scene needs 2 or more. Zoom (max 10%, half in, half out, 30% none) and idle motion are automatic; never add a constant wobble. Vary the frames (neon, card, TV, film strip, polaroid, panel). A picture that would be small is shown as a pair. **One BIG plus one SMALL may be the same picture (a zoomed detail); two SMALL side by side are always different**, so give each its own prompt with a clearly different subject. Fill the gap between presenter and picture with a small widget.
- **ROUND FRAME (user rule 2026-12-23)**: allowed but rare: about 5% of the picture time, about 3 s each (max 4 s), at least 30 s apart. Prompts never ask for a round picture. Look at the finished pictures and list in `ROUND` only those whose main subject sits near the centre and loses nothing important in a circle, on lines of 4 s or less; the engine keeps the limits and `plan.py info` prints the share. Check a still of each.
- **Margins**: everything about 40 px above the bottom edge.
- **Effects are rare**: a shake on shocking lines, a slow push-in on key lines, one punch-in on the biggest twist. Sounds: soft pops, ticks, hits, chimes, rises (`samples/sfx_mix.py`), a whoosh on about one in five scene changes, a chime on map pins. No loud neon grid.

## PICTURE PROMPTS
**All prompts (pictures, characters, clips, thumbnail) go out as copy-ready text in chat, never as a file**: each complete prompt in its own code block, in order, with a one-line label above it ("SHEET 1 - wide, 10 pictures"). Full text every time: no summaries, placeholders, "same as before" or explanations inside the block. The New opening has its own prompts (`references/CINEMATIC_OPENING.md`); the count below is then for the part after it.
1. **Count from the time**: `python tools/picture_count.py --seconds 130 [--profile money] [--hook]` = section seconds x picture share (0.40 story, 0.30 money) / 5, rounded up, split into sheets. First 2 minutes: about 10 (story) or 8 (money). The other 11 minutes: about 53 (story) or 40 (money). Once the plan exists, count the lines that really show pictures instead. Add 1 or 2 only for a closing lesson or twist.
2. **Tell him the total first**: "First section: 2.1 min, 10 pictures (1 sheet)". Sheets hold up to 10 wide pictures (2 columns x 5 rows); 11 to 16 = one wide sheet plus one square sheet (3 x 2); more = extra sheets of up to 10. A sheet is its exact count, not padded, with a simple grid.
3. **Write them** from `references/picture_prompt_template.txt`: one image on pure white, clear white gaps, no text, logos, borders or real people's faces, cinematic semi-illustrated painterly style with neon accents, then a numbered list matching the script beats in time order, with symbolic pictures for money, failure, success and the closing lesson. Ask for exactly 16:9 pictures, not thin strips. Normal full pictures only: nothing about circles. Low resolution is fine; upscale instead of asking again.

## TIMING (never guess)
Use `python tools/align_words.py full.wav script.txt align.json`: TinyASR is the main tool (seconds); if it fails or misses a big piece, CTC forced alignment (`tools/ctc_align.py`, the old tool, recipe in LESSONS.md) does it by itself, same file. The line "made with" says which one. If a line looks off against the audio, run it again with `STT=whisper` in front: that forces the old one. faster-whisper is unreliable for this Tamil voice: whisper `tiny` (`tools/transcribe_align.py`) is only a rough fallback, and proportional or pause guesses drift by 9 s or more. Check 4 to 6 lines spread over each section against the audio (topic changes, the subscribe line, the comment line) and fix any drift before planning. Every heading and number lands on its spoken word; infographics take `at` and `total_at`, clips `off` and `warp` (see VISUALS.md).

## PRE-RENDER CHECK (never skip, for a section, the full video or a fix)
1. `python plan.py info` (money: `PROFILE=money` in front). **2D ANIMATION SHARE must say OK**; if TOO LOW, build 2D scenes for the strongest beats. Not counted as 2D: clips named `wb_...` (boards), `map_...`, `cine_...` (cinematic scenes) and `hook`, so name them that way. It also checks the repeats and the whiteboards: put `SECTION=first`, `rest` or `full` in front in every presenter mode, because section 2 counts what section 1 used (`engine/designs_first.json`, copied along with `engine2`). Fix every WARNING.
2. `python check2.py`: overlaps 0.
3. `python qa_panels.py my_plan_data.py`: 0 problems.
4. **Look at real stills of every scene** and follow `references/VISUAL_CHECK.md`: all text fully inside its box, nothing overlapping, clean curves, numbers equal to the voice. The tools do not replace looking.
5. Confirm: every picture used, music within its limits, the time estimate given.

## RENDER AND TIME REPORT
- **Always `tools/safe_render.py`, in the background** (a shell call dies at 300 s). Inside the engine folder: `CHAR=M3 PLACEMENT=old HOSTTIME=old setsid nohup python ../tools/safe_render.py --audio final_audio.wav --out ../final.mp4 > ../render.log 2>&1 &` (use the music mix as `--audio` when there is one), then wait for `final.mp4.done` or `final.mp4.failed`.
- It splits into chunks, checks each, retries once and joins only when all are good. On a failure read `seg/cNN.log`, fix, run the same command again: good chunks are reused if nothing changed. `--fresh` renders all again. Use another `--work` folder for section 2. Never join chunks by hand unchecked. For a small late fix use the overlay method in EDITING.md.
- **One time estimate**: `python ../tools/safe_render.py --estimate SECONDS` gives the render minutes. Before anything is measured it uses 1.5 min per video minute; section 1 measures the real speed and the estimate for the rest uses that. Add your own time for setup, pictures, 2D scenes and checks (about 10 to 20 min). Say the estimate at the start and the real minutes at the end.

## MUSIC (only if he said yes)
- **Only at key moments, at most 30% of the video, less is fine (user rule 2026-12-23)**: a big reveal, a twist, an emotional moment, the payoff. None under normal explanation, heavy calculations or serious stretches. If no moment needs it, use none.
- None in the first 10 seconds. Each block 15 to about 30 s, with clear gaps. Level 14% of the voice (user rule 2026-12-27). The mood follows the line.
- **A track is used in at most 2 videos, then a new one is composed (user rule 2026-12-24)**; never twice in one video, nor in two videos in a row. The tool counts it; look at `python tools/music.py list` while planning, so a new track is ready before the sound step.
- There are 8 moods. Before rendering show him the music plan: start, end, mood, the lines it sits under, total %. Moods, commands and new tracks: `references/MUSIC.md`.
- The tracks are on GitHub (see GITHUB). If they cannot be downloaded, say so in one line and ask: try again, or continue without music? Run `python tools/music.py save` before delivering each section with music.
- "No" = no background music at all. The 15 s ending always keeps its own music and is not counted.

## DISCLAIMER CARD (every video)
A **1.5 s** card with its own sound, **just before the welcome line, between 2:30 and 2:40 (user rule 2027-01-02, both openings)**: the card starts at 2:30 at the earliest, the welcome line by 2:40. Never at 45 s or in the first 2 minutes any more.
- It is added by `tools/finish.py` (see FINISH), which finds the welcome line in the lines json and warns when it is outside 2:30 to 2:40 (`--at T` = start of the welcome line by hand, always with the New opening, because its lines json starts after the opening). Once only, in the full video; section 1 is finished with `--no-disclaimer`. Chapters after it move 1.5 s later.
- It says: education purpose only, no company / brand / person targeted, Copyright Act, 1957 (India) Section 52 (fair dealing), trademarks belong to their owners. Do not add US law. Put the same text in the description.
- It does not by itself stop a complaint: say only facts with proof, avoid "scam" or "fraud" about a named company, label estimates and examples. To change the text: `tools/make_disclaimer.py`, then check a still.

## FINISH (the last step, one compression)
`python tools/finish.py clean.mp4 final.mp4 --lines engine/lines.json --ending --channel "Name"` (New opening: `--at T` in place of `--lines`; section 1: only `--no-disclaimer`). It adds the disclaimer card, the ending and the same volume for every video (-14 LUFS; the balance of voice, music and effects stays) in ONE pass. Always start from the clean render, never from a finished file. Run long ones in the background.
- **Ending (every full video)**: 15 s of "Thanks for watching" with its own music bars, no voice, also without background music. Never redesign it (`assets/ending/`). Check the join and the last frame.

## THE TWO LISTS ON GITHUB (user rule 2026-12-24)
`python tools/records.py` (its help shows the commands).
- **Video list** (old videos and how they did): optional, ONLY when he asks ("add this video", "save these results", "use my old results"). Never ask about old results and never add a row by yourself. He can send a YouTube Studio screenshot; read the numbers from it. When he asks to use them, look for a pattern over about 5 videos, not one. No earnings.
- **Mistakes list**: read it at the start of a video (`records.py mistakes`) and check those points. Add one only when he says to save it.
- Neither list ever changes a rule of this skill.

## AFTER THE FULL VIDEO
Ask exactly one question: **"Do you want the rest now (3 titles with the best pick marked, 1 thumbnail + 2 prompts, description, tags, pinned comment)? yes / no"**. Yes -> send all of it in one go from `references/UPLOAD_PACK.md`. No -> stop. Shorts cuts only if he asks.
**Title and thumbnail come first (user rule 2026-12-29)**: they are decided before the script is written (script writer) and the first shot of the New opening shows the thumbnail's scene. If the script came without them, decide both before the picture prompts and show them to him in 2 lines.
**Thumbnail alone**: "generate thumbnail" -> only the image (after the video); "thumbnail prompt" -> only the 2 prompts, also from a script and title without any video. Rules in `references/UPLOAD_PACK.md`, point 2.
