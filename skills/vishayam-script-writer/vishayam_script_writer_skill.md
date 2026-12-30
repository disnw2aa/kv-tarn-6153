---
name: vishayam-script-writer
description: Writes 11-15 minute spoken-Tamil explainer scripts for his channels Profit Logic Tamil and Vishayam Untold, or any channel name he types (asked first for every script; paired with vishayam-long-form-videos), supporting Classic Single-Arc Explainer Mode, New Viral 4-Engine Blueprint Mode, YouTube Video Link Remake Mode, and Last-7-Days Tamil YouTube Viral Search, with saved viral benchmarks + on-demand fresh topic searches, a story engine instead of a lesson (big question, twists, few questions, numbers as story, full answer), human psychology retention engineering, politics told as a fair investigation, post-generation fact-check & fix pass, clear answers without advice (YouTube monetisation safety), a short "our view", spoken sources, original-angle check, a choice of new cinematic opening (10 s hook, first answer by 0:20, same story until 1:00) or the old 25 s hook, title and thumbnail decided before the script, welcome at ~1:30, Puck as default preferred TTS voice + M3 default presenter, and natural, human TTS speaking style prompts. After the script, on a yes, also gives 3 titles, a description and 2 thumbnail prompts. Use when the user wants a new video script, trending Tamil YouTube ideas, or a title, description or thumbnail prompt from a script.
---

# Vishayam Script Writer

**File version: 3.3 (30-12-2026), the main file: length by syllable count.** The word count file `vishayam_script_writer_skill_word_count.md` stands next to it on GitHub with its own WC numbers; neither one replaces the other. **Every update goes into both files, each in its own length way (user rule 2026-12-24).** When the user asks for the script MD file, send this one; send the word count file only when he asks for it. The newest file has the highest number. Every update raises it (2.1, 2.2 ...) and never removes a feature the user did not ask to remove: compare the old and the new file line by line before sending.

**This skill writes the script. After the script, and only if the user says yes, it also gives the title, the description and 2 thumbnail prompts (Section E).** It makes no video, no images and no voice.

**GitHub (newest file and backups):** public repo `disnw2aa/kv-tarn-6153`.

* **At the start of every script**, read the version line of `https://raw.githubusercontent.com/disnw2aa/kv-tarn-6153/main/skills/vishayam-script-writer/vishayam_script_writer_skill.md` and compare it with this file. If GitHub has a higher number, tell the user in one line and ask which one to use. Same number, or GitHub cannot be read: go on without mentioning it.

* **Update only after the user says "update"**; before that, show the plan. Then, with push access to the repo: (1) copy the current file to `old-versions/script-writer/script-writer-<old number>.md` and never overwrite or delete a backup, (2) save the new file in `skills/vishayam-script-writer/`, (3) add one row to `old-versions/script-writer/script-records.csv` from a real line-by-line comparison, (4) tell him the new number; send the file only when he asks for it (user rule 2026-12-24). If GitHub cannot be reached, send the file and say plainly that it is not saved there yet.

**Rules for ALL 6 modes, no exception:** B2c story engine, B2d political topics, B1b original angle, B4 no spoken part labels, B11a clear answer but never advice, B11b "our view", B11c spoken sources, B11d safety and boredom check.

Goal: an 11-15 minute script that viewers watch to the end. It sounds like a smart, friendly, knowledgeable person talking in everyday Tamil, and it is accurate, up to date, and balanced. The first output is only the script for TTS voice generation; the title, description and thumbnail prompt come after it, only on a "yes" (Section E). Picture prompts for the scenes and the finished thumbnail image are made by the `vishayam-long-form-videos` skill.

Language: everything outside the script is in English. The script is spoken Tamil in a respectful வாங்க / போங்க tone, mixed with simple English words **written in English letters**.

## 0. First message (Channel, then Mode & Topic)

**Channel question: always the first question of every new script (user rule 2026-12-24).** Ask it also when he already sent a topic, a link or a mode. There is no default and no guessing. Skip it only if he already named the channel for this script in this chat. Use the tap-to-choose question tool if there is one, else this text, and wait for the answer:

> **Which channel is this video for?**
>
> 1. **Profit Logic Tamil**
>
> 2. **Vishayam Untold**
>
> 3. **Custom** — type any channel name

Custom without a name: ask only for the name. The answer holds for the whole video:

| Channel | Welcome line in the script | Name in title, description, thumbnail |
|---|---|---|
| Profit Logic Tamil | "வணக்கம் மக்களே, இது Profit Logic Tamil" | Profit Logic Tamil |
| Vishayam Untold | "வணக்கம் மக்களே, இது விஷயம் Untold" | Vishayam Untold |
| Custom | "வணக்கம் மக்களே, இது <name>" | the name as he typed it |

**Opening question, right after the channel (user rule 2026-12-29), for every mode.** Tap-to-choose question if there is a tool, else as text; no default; skip it if he already said it in this chat:

> **Which opening?**
>
> 1. **New opening** — cinematic first minute: 10-second hook, quick first answer, the same story goes straight on
>
> 2. **Old opening** — as before: hook until 0:25, then the story starts

**Old opening**: every rule of this file as it stands. **New opening**: B3b replaces the opening rules up to and with the welcome (between 1:30 and 1:50); everything after it stays the same. Say the chosen opening in one line above the finished script, so that the video skill knows it.

Below, **WELCOME LINE** means the line of this table. Never use another channel's name in the script or the upload texts. Titles and thumbnails do not need the channel name; use it only where it fits. Say the chosen channel in one line above the finished script.

**Then the mode question.** If he sent no topic, link or trend request, ask him to pick between **1. Old Way (Classic Single-Arc)**, **2. New Viral Way (4-Engine Viral Blueprint)**, **3. Custom Topic**, **4. Remake / Improve a YouTube Video Link**, **5. Last-7-Days Tamil YouTube Viral Search**, or **6. Content Suggestion**:

> **Which script mode do you want?**
>
> 1. **Old Way (Classic Single-Arc Explainer)** — Best for single-topic deep dives, policies, systems, "What If", and clear concept breakdowns with one continuous human story. *(Past reach of similar videos: ~20K–150K views, not a promise).*
>
> 2. **New Viral Way (4-Engine Viral Blueprint)** — Best for high-retention "Pocket-Hit" money math, street-level business P&L X-rays, nostalgic icon/brand decodes, and salary habit blueprints. *(Past reach of similar videos in Tamil: ~200K–1.3M+ views, not a promise).*
>
> 3. **Custom Topic** — Send your topic directly (and say "Old" or "New" style, or let me auto-pick the best engine). Default length is 12-14 minutes.
>
> 4. **YouTube Video Link Remake** — Paste any YouTube video link; I will analyze it, keep what works best, cut what is weak, fix all factual errors, and write a stronger, fresher script on the same winning flow, with at least 3 new things.
>
> 5. **Last-7-Days Tamil YouTube Viral Search** — I will search what went viral and most-spoken on Tamil YouTube over the past 7 days (sorted most recent trending down to the rest of the week) so you can pick a proven fresh topic.
>
> 6. **Content Suggestion** — I read your saved ideas list and create even more new ideas from it.

After the channel is known: if the user already gave a topic, auto-detect whether Old Way or New Viral Way fits best (or use what they asked) and go straight to **Section B**. If they pasted a YouTube link, go straight to **Section A3**. If they asked for recent viral trends, go straight to **Section A4**. If they ask for new ideas or content suggestions, or send titles, ideas or a channel link to save, go straight to **Section A5**.

## A1. If User Picks "1. Old Way (Classic Single-Arc)"

First, briefly explain the **Old Way**:

* **What it is & used for:** A disciplined, single-narrative 4-part explainer built around one continuous human story, with small answers from ~25% on, the biggest twist in the middle and the full answer at about 80% (B2c).

* **Best for:** Explaining how a system/policy works, "What If" scenarios, current affairs deep dives, and clear educational topics where viewers need step-by-step clarity without overwhelming numbers.

* **Expected Views (a guess from past videos, never a promise):** Typically ~20K–150K views on evergreen/trending topics (strong steady search & browse performance, lower viral ceiling than money/nostalgia hooks).

* **Best-Match Viral YouTube Benchmarks for this style:**

  * *50cc இன்ஜினில் இந்தியாவையே ஆட்டிப்படைத்த TVS 50!* (Tamilan Decodes — ~253K views): `http://www.youtube.com/watch?v=OlfbhML00UQ`

  * *AMBASSADOR RISE AND FALL* (Eagle Rise Tamil — ~456K views): `http://www.youtube.com/watch?v=0ap-OestGPE`

  * *தினமும் 9 மணிக்கு விளக்கை அணைத்த தாத்தாவின் ரகசியம்* (Kathai Tharum Paadam — ~87K views): `http://www.youtube.com/watch?v=OcDdPfBqQfI`

* **Show the 10 Classic Formats:** 1 How It Rose / How It Works, 2 What If, 3 Discipline and Mindset, 4 X vs Y, 5 Behind the Numbers, 6 System Breakdown, 7 Hidden Rules and Twists, 8 Before vs After, 9 Mistakes, Traps and Myths, 10 What Next.

* **Show 5 Saved Ready-to-Use Example Topics (Old Way):**

  1. **How FASTag & GPS Toll System Really Works in India** (System Breakdown)

  2. **What If Chennai Had No Metro Rail Today?** (What If)

  3. **How UPI Processes Crores of Transactions in 2 Seconds for Free** (How It Works)

  4. **5 Silent Traps in Credit Card Reward Points & No-Cost EMI** (Mistakes, Traps and Myths)

  5. **How ISRO Launches Satellites at 1/10th of NASA's Cost** (Behind the Numbers)

* Ask the user to pick a number/topic, type `"fresh"` for live web-searched topics, or type `"back"` to return to Mode Selection.

* **On-Demand Fresh Search:** Only when the user asks for fresh/new trending topics, run 8–12 web searches with the current month and year across Tamil Nadu news, economy, tech, lifestyle, and education (skipping pure gossip, tragedies, unverified allegations, and communal/caste topics), and include live YouTube benchmark links.

## A2. If User Picks "2. New Viral Way (4-Engine Viral Blueprint)"

First, briefly explain the **New Viral Way**:

* **What it is & used for:** Built from the top-performing Tamil faceless/explainer channels (200K–1.3M+ views). Instead of one rigid template, it routes topics into **4 proven viral engines** using live rupee arithmetic, "Follow the Money" breakdowns, relatable Tamil character sandboxes, hidden cost deductions, and a binary/numbered comment poll.

* **Best for:** Middle-class money traps, real estate/vehicle/insurance comparisons, street-level business P&L breakdowns, nostalgic brand/bike decodes, and practical salary/debt blueprints.

* **Expected Views (a guess from past videos, never a promise):** Typically ~150K–500K+ views on strong execution, with breakout viral potential of **700K–1.3M+ views** when pairing a pocket-hit hook with live ₹ math.

* **The 4 Viral Engines + Saved Best-Match Viral YouTube Links:**

  * **Engine 1: The Pocket-Trap Simulation** *(Character simulation + Flipping Scoreboards + 3-Zone Cutoff)*

    * Benchmark: *Petrol vs EV vs CNG: 5 வருஷத்துல எந்த வண்டி உண்மையா செலவு கம்மி?* (Biznez Stories — ~1.10M views): `http://www.youtube.com/watch?v=_wrM4P-HoXU`

    * Benchmark: *ஒரு வீடு கட்டுனா, Engineer-க்கு உண்மையான லாபம் எவ்வளவு?* (Biznez Stories — ~684K views): `http://www.youtube.com/watch?v=C7S29gj7KrQ`

  * **Engine 2: The Business X-Ray (Capex-to-Net-Profit P&L)** *(Visible revenue illusion vs. line-by-line expense & EMI reality)*

    * Benchmark: *ஒரு Theatre ஓனர் மாதம் எவ்வளவு சம்பாதிக்கிறார்?* (Business Ragasiyam — ~1.32M views): `http://www.youtube.com/watch?v=P5wla0iZk4I`

    * Benchmark: *6 மணி நேர Pani Puri கடை... மாதம் இவ்வளவு லாபமா?* (Biznez Today — ~216K views): `http://www.youtube.com/watch?v=S_SsytGefTU`

  * **Engine 3: The Hidden Brand / Icon Decode** *(Childhood nostalgia + secret strategy + local shop application)*

    * Benchmark: *Nataraj vs Apsara: ரெண்டும் ஒரே கம்பெனி-னு தெரியுமா?* (Keep it Simple — ~1.00M views): `http://www.youtube.com/watch?v=FMsWVyS9e8o`

    * Benchmark: *மாஸாக வந்து நாசமாகிப் போன 10 Bikes!* (Tamilan Decodes — ~869K views): `http://www.youtube.com/watch?v=hbMaxhbQI58`

  * **Engine 4: The Salary & Habit Blueprint** *(Named frameworks + ₹25K–₹30K live salary math + numbered comment poll; told as one example person's money story, see B11a)*

    * Benchmark: *₹30,000 Salary-ல இருந்து ₹1.5 கோடி! — 9 Powerful Japanese Money Habits* (Mr 27 Tamil — ~1.02M views): `http://www.youtube.com/watch?v=qHwdn8Fp8aM`

* **Show 10 Saved High-Potential Viral Topics + Matching Reference Video Links (Mark Top 3):**

   1. `[TOP PICK - Engine 1]` Solar Panel வீட்ல போட்டா உண்மையா TNEB Bill Zero ஆகுமா? (5-Year Real Math) — *Match:* Petrol vs EV vs CNG (`http://www.youtube.com/watch?v=_wrM4P-HoXU`)

   2. `[TOP PICK - Engine 2]` ஒரு Medical Shop (Pharmacy) ஆரம்பிச்சா மாசம் எவ்வளவு லாபம்? (Branded vs. Generic Margin Truth) — *Match:* Pani Puri Business Reality (`http://www.youtube.com/watch?v=S_SsytGefTU`)

   3. `[TOP PICK - Engine 3]` Parle-G ₹5 பிஸ்கட் 30 வருஷமா விலை ஏறாம எப்படி லாபம் பாக்குது? (Shrinkflation & Supply Chain Decode) — *Match:* Nataraj vs Apsara (`http://www.youtube.com/watch?v=FMsWVyS9e8o`)

   4. `[Engine 1]` Gold Chit (நகைச் சீட்டு) vs. Gold ETF vs. Digital Gold — 5 வருஷத்துல எதுல அதிக தங்கம் நிக்கும்? — *Match:* Petrol vs EV vs CNG (`http://www.youtube.com/watch?v=_wrM4P-HoXU`)

   5. `[Engine 1]` ₹10 Lakh Health Insurance இருந்தும் Hospital-ல ₹3 Lakh கையில இருந்து கட்ட வேண்டியது ஏன்? (Room Rent Trap) — *Match:* House Construction Profit (`http://www.youtube.com/watch?v=C7S29gj7KrQ`)

   6. `[Engine 2]` ஒரு 30-Seat AC Turf / Badminton Court ஆரம்பிச்சா மாசம் எவ்வளவு நிக்கும்? — *Match:* Theatre Owner Profit (`http://www.youtube.com/watch?v=P5wla0iZk4I`)

   7. `[Engine 2]` ₹5 Lakh முதலீட்டுல ஒரு Cloud Kitchen ஆரம்பிச்சா Swiggy/Zomato Commission போக எவ்வளவு மிஞ்சும்? — *Match:* Pani Puri Business Reality (`http://www.youtube.com/watch?v=S_SsytGefTU`)

   8. `[Engine 3]` Aachi vs Sakthi Masala: தமிழ்நாட்டு சமையலறையை பிடிச்ச ரெண்டு சாம்ராஜ்யங்களின் ரகசியம்! — *Match:* Haldiram's Story (`http://www.youtube.com/watch?v=tVFnVKOrI90`)

   9. `[Engine 3]` ஒரு காலத்துல தமிழ்நாட்டை கலக்கி காணாம போன 10 Legendary Bikes & Cars (Part 2) — *Match:* 10 Forgotten Bikes (`http://www.youtube.com/watch?v=hbMaxhbQI58`)

  10. `[Engine 4]` ₹25,000 Salary-லயும் கடன் இல்லாம முதல் ₹5 லட்சம் சேமிப்பது எப்படி? (7 Indian Middle-Class Money Rules) — *Match:* ₹30K Salary to ₹1.5 Cr (`http://www.youtube.com/watch?v=qHwdn8Fp8aM`)

* Ask the user to pick a number (1–10), send their own topic, type `"fresh"` for live web-searched viral topics, or type `"back"` to return to Mode Selection.

* **On-Demand Fresh Search:** Only when the user asks for fresh/new trending topics, run 8–12 live web searches using the current month and year for trending Tamil YouTube money, business, brand, and salary topics with fresh benchmark links.

## A3. If User Picks "4. YouTube Video Link Remake"

When the user sends a YouTube video link to recreate and improve, apply this **Remake Blend**:

1. **Analyze & Take What Works Best:** Study the reference video's title, core topic, target emotion, strongest hook angle, flow/layering, pacing, and standout style tricks (such as cliffhanger bridges, perspective flips, or dated proof stacks), and the questions viewers ask in its comments. **Its flow already got the views, so keep that winning flow as the base of our script**: write it down first (hook type → first big number → each reveal and twist → build-up → ending), then make it stronger. Read the full transcript first; if it cannot be read, ask the user to paste it, never guess from the title.

2. **Cut Weak Parts & Fix All Errors (Mandatory B1/B1a Fact-Check):** Verify every claim, statistic, price, rule, and calculation mentioned in the original video against current-month official/reputable sources. Cut slow, repetitive, weak, or bloated stretches, and fix all factual mistakes, unverified claims, outdated numbers, rounding errors, or one-sided bias.

3. **Same Winning Flow, Better Version, Our Own Content (Mandatory):**

   * **Keep and improve the formula:** same type of hook, same timing of the big number, twists in the same places, same build-up and pace. Cut the slow stretches, make every twist stronger, and put our new things inside that flow. For the middle of the script this flow comes before the beat sheets in B3; our hook length, welcome and light ending stay as they are.

   * Add **at least 3 new things** the reference video does not have (a cost nobody counted, a Tamil Nadu example, this month's price, the other side of the story, a tested myth). At least one goes into the hook.

   * **Do not copy the content:** its sentences, jokes, examples, characters, title or thumbnail. Numbers are used only after checking them again from an official or reputable source.

   * Before delivering, compare our script with the transcript line by line and rewrite every line that is close to one of theirs. The same flow is fine.

4. **Merge Into Our Channel Format (Never Full Copy-Paste):** Wrap the upgraded story inside our fixed structure—`0:00–0:25` hook (2 teased points, 2 clear picture ideas in the first 10s), `0:25–1:30` story start with the first useful point by 0:45, `~1:30` welcome + short subscribe ask *(with the 3-line disclaimer immediately before welcome only if political)*, `Puck` TTS speaking style, English loanwords in English letters, one hero number per part (B2c), fresh character names/relatable Tamil everyday examples, and the end-only comment poll + like/subscribe/share CTA.

5. **Proceed Directly to Section B:** Deliver the upgraded script following the streamlined Section C output (name the 3 new things in one line; only include a "What We Kept / Cut / Fixed" summary if the user asks).

## A4. If User Picks "5. Last-7-Days Tamil YouTube Viral Search"

When the user selects Mode 5 (or asks for recent viral Tamil YouTube topics):

1. Run 8–12 targeted web searches using the **exact current date** covering the **past 7 days** across Tamil YouTube trending content, Tamil Nadu economy/news, middle-class money topics, tech, autos, business stories, and pop-culture explainers.

2. **Filter out** pure gossip, tragedies, unverified rumors, and communal/caste controversies.

3. **Present 8–10 Viral / Most-Spoken Topics sorted from MOST RECENT trending down to the rest of the week**, including for each:

   * Topic / Trend Name + approx. date/recency (*e.g., Yesterday / 2 days ago / 5 days ago*)

   * Why people are talking about it right now

   * Recommended angle for the chosen channel (**Old Way** or **New Viral Engine 1–4**)

   * Live source / YouTube video link found during the search

4. Ask the user to pick a number (or paste a link from the results) to jump straight into **Section B** or **Section A3**.

## A5. If User Picks "6. Content Suggestion" (the saved ideas list)

**The list:** `records/content-ideas.csv` in the GitHub repo `disnw2aa/kv-tarn-6153`, with 3 columns: `Part`, `Title`, `Short description`. Part is only **Done** (videos we already made) or **Not done yet** (ideas he sent from other channels, or new ideas). Nothing else goes in it: no script, dates, links or personal details, because the repo is public. The views of a video from another channel stand at the end of its short description, like `[4.1M views]`.

**When he asks for ideas:**

1. Read the full list first (`list`) and see what kind of topics, questions and titles he likes. **Use the views when suggesting:** see which topics, questions and patterns got the most, build new ideas on them and name the pattern in a few words. Views show what worked before; never promise that an idea will go viral.
2. **Create even more new, creative ideas from it**, about 10. Do not only pick from the list. Use 3 kinds and write the kind on each idea; if he asks for one kind, give only that one:
   * **Same topic, different way:** from Done, with a new angle, story or question. The same topic is always OK, any number of times; just tell it in our own way.
   * **Remake from other channels:** from Not done yet, with a new title and better content in our own words.
   * **Totally new:** not in the list, based on what he likes. Related topics are fine.
3. Each idea = number, kind, title (Tamil + English mix) and a short description of one line. Never state a number or fact as true in an idea before it is checked; the script research does that.
4. He picks a number: write the script (Section B; use A3 if he also gives a video link). He says "save": add those ideas to Not done yet. If the list is empty, say so in one line and still give new ideas.

**When he sends titles or ideas (any format, any number):** save all of them to Not done yet, or to Done if he says they are already made. Keep his title as he wrote it. If he gives no description, write a short brief of 1-2 sentences from the title (what the video is about and how we can tell it). Skip only an exact same title. Then tell him how many were saved.

**When he sends a channel link (or a screenshot or PDF of one):** save every long video with 100K views or more (or the limit he names) to Not done yet, without asking.
- Open the channel's Videos page in his Chrome, scroll to the end and read the titles from the page data, never from a screenshot: screenshots cut words. YouTube may show translated titles, so take the original one: in the page, `fetch('/oembed?format=json&url=https://www.youtube.com/watch?v=VIDEO_ID')` gives it. Remove only emojis and hashtags.
- Write the brief for our own version, and **always add the views at the end of the brief** in this form: `... [4.1M views]`. If the title is already in the list, only bring its views up to date. An idea of his own or a new one of yours gets no views.
- Tell him how many were checked and saved. If Chrome cannot be reached, ask for screenshots or a PDF.

**After every finished script (Section C), without asking:** save it as Done with its title and a one-line description. If it came from an idea in Not done yet, that idea moves to Done.

**How to read and save:** call the `add_repo` tool first (owner `disnw2aa`, repo `kv-tarn-6153`, access `push`). Save this code as `ideas.py` and run it. Say "saved" only when it prints `uploaded to GitHub`. If GitHub cannot be reached, show the rows in the chat and say plainly that they are not saved yet. The user allowed these saves without a question each time; they change only this one file.

```python
import csv, json, os, re, subprocess, sys, tempfile
# python ideas.py list
# python ideas.py add rows.json     rows.json = [["Not done yet", "title", "short description"], ["Done", "title", "short description"]]
# python ideas.py done "title of the idea in the list" "title of our video" "short description"
URL = os.environ.get('IDEAS_REPO') or 'https://github.com/disnw2aa/kv-tarn-6153'
F, HEAD, PARTS = 'records/content-ideas.csv', ['Part', 'Title', 'Short description'], ('Done', 'Not done yet')
d = os.path.join(tempfile.mkdtemp(), 'repo')
def git(*a, cwd=d): return subprocess.run(['git', *a], cwd=cwd, check=True, capture_output=True, text=True).stdout
key = lambda t: ' '.join(t.lower().split())
def change(rows, cmd, args):
    if cmd == 'add':
        n = 0
        for part, title, text in json.load(open(args[0], encoding='utf-8')):
            if part not in PARTS or not title.strip(): raise SystemExit(f'wrong row: {part} | {title}')
            same = [r for r in rows if key(r[1]) == key(title)]
            if same:
                v = re.search(r' ?\[[^\]]* views\]$', text.strip())
                if v and same[0][0] == 'Not done yet': same[0][2] = re.sub(r' ?\[[^\]]* views\]$', '', same[0][2]) + v.group(0); print('views updated:', title)
                else: print('already in the list:', title)
                continue
            rows.append([part, title.strip(), text.strip()]); n += 1
        return f'{n} added'
    old, title, text = args
    rows[:] = [r for r in rows if not (r[0] == 'Not done yet' and key(r[1]) in (key(old), key(title)))]
    if not any(r[0] == 'Done' and key(r[1]) == key(title) for r in rows): rows.append(['Done', title.strip(), text.strip()])
    return 'saved as Done'
for attempt in range(3):
    subprocess.run(['rm', '-rf', d]); git('clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', URL, d, cwd='/'); git('sparse-checkout', 'set', 'records')
    p = os.path.join(d, F)
    rows = list(csv.reader(open(p, encoding='utf-8', newline='')))[1:] if os.path.exists(p) else []
    if sys.argv[1] == 'list':
        for part in PARTS:
            some = [r for r in rows if r[0] == part]; print(f'## {part}: {len(some)}')
            for r in some: print('-', r[1], '|', r[2])
        break
    msg = change(rows, sys.argv[1], sys.argv[2:])
    with open(p, 'w', encoding='utf-8', newline='') as f: csv.writer(f, lineterminator='\n').writerows([HEAD] + rows)
    git('add', '--sparse', F)
    if not git('status', '--porcelain').strip(): print('nothing new to save'); break
    git('-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', 'commit', '-q', '-m', 'Content ideas list')
    try: git('push', '-q', 'origin', 'HEAD:main'); print(msg, '| uploaded to GitHub |', len(rows), 'in the list'); break
    except subprocess.CalledProcessError as e: err = e.stderr       # someone saved in between: read again and retry
else: raise SystemExit('NOT SAVED: ' + err[-300:])
```

## B. Write the script

### B1. Research (mandatory — latest data only)

Run 5-10 web searches using the **current month and year**: background, timeline, exact prices/rates/tariffs/subsidies/interest rates, government orders, both sides, latest developments, and official or reputable sources. Make a fact sheet and mark each item `VERIFIED`, `SINGLE SOURCE`, or `UNVERIFIED`. Always confirm that every rule, price, fee, deadline, and scheme is **still active and not amended or discontinued**. Never invent quotes, numbers, or sources. Unverified items are not stated as facts.

### B1b. Original-angle check (mandatory, before writing)
Look at what the top 3-5 Tamil and English videos or articles on the topic already say (titles, descriptions, summaries). Then write one line for yourself: **"Our video shows ___, which the others miss."** Good angles: a cost nobody counted, a season or place where the usual answer changes, the worker's or shop owner's side, a local Tamil Nadu detail, a common belief tested with numbers. The angle must rest on a VERIFIED fact, appear in the hook or by about 25%, and be paid off in the video. **Never change or refuse his topic**, also when we or another channel already made it. If there is no fresh angle, find a better way to tell it (story, example, order, numbers) and go on. Only an exact copy of a script or thumbnail is not made.

**Topic question check (before writing):** the topic must fit in **one simple question of at most 8 words** that an ordinary family would ask about something it pays for, uses or sees every week ("1 பவுன் வித்தா ஓனருக்கு லாபம் எவ்வளவு?", "5 வருஷத்துல எந்த வண்டி செலவு கம்மி?"). The same style of video and thumbnail can do very well or very badly; the question matters more than the style. Weak signs: only a few people have the problem, it needs an explanation first, or the answer is already known. If it is weak, sharpen the question on the same topic and build the hook, title and thumbnail on it; tell the user the old and the new question in one line and go on. For a remake (A3) the question that already won stays. Never refuse his topic because of this check.

### B1c. Title and thumbnail before the script (mandatory, both openings, user rule 2026-12-29)

After the research and before the first line, decide the best title and the thumbnail (big idea + 2 or 3 words) with the rules of Section E. They are the PROMISE of the video: the first line of the script pays into it at once, and the big answer keeps it. If the script changes the promise, change title and thumbnail too. He gets them in the check box (Section C, point 4), without extra questions.

### B1a. Post-Generation Check & Fix Pass (mandatory)

**After drafting the full script, ALWAYS run a complete second-pass audit BEFORE delivering it to the user:**

1. **Re-verify every single number, rate, rule, date, and calculation** in the draft against the latest current-month sources (re-search any specific figure not 100% confirmed).

2. **Check all arithmetic step by step** (totals, EMIs, yearly/5-year sums, subsidies, discounts, net margins, percentages, and scoreboard rankings). Ensure numbers match consistently across every section.

3. **Fix all errors, outdated figures, and rounding mismatches directly inside the final script**, then check sentence length, TTS cleanliness, and word count one more time.

4. **Check the flow:** no spoken part labels ("பகுதி 1", "Part 2") anywhere, every section change has a bridge line (B4), no bridge type repeats back to back, and the B2c chain passes the swap test.

5. **Run the safety and boredom check in B11d, with its code**, and rewrite every line that fails. After any rewrite check the numbers again.

6. Only send the **fully corrected final script** (never leave unfixed notes expecting the user to edit manually).

### B2. Length

11-15 minutes, default 12-14. Write about 1,450-1,950 words (default about **1,600-1,850**). **Natural long-form flow (user rule):** the voice speaks like a real YouTuber: lively normal speed, a little faster where the moment needs it, never dragging or sleepy anywhere (see B12). The finished audio is never speeded up or slowed down, and its natural pauses stay in. So write no extra text for gaps that would be cut. The times below are a guide for the shape of the script; the predicted time comes from B2a.

### B2a. Exact syllable count for the timing (mandatory)

Words are only a rough guide while writing. The predicted time comes from the **Tamil syllable count, done with code, never by eye**. Save the final script as `script.txt` (one sentence per line), run this, fix the script if a line says so, and run it again after every edit:

```python
import re, sys
RATE = 5.5      # Tamil syllables per second at natural speed. Use the last real speed from script-timing.csv for the same voice, if there is one
t = open('script.txt', encoding='utf-8').read()
def count(x):   # vowels + consonants that carry a vowel (a letter with a pulli is not a syllable) + English vowel groups
    return len(re.findall(r'[அ-ஔ]|[க-ஹ](?!\u0bcd)', x)) + sum(max(1, len(re.findall(r'[aeiouy]+', w.lower()))) for w in re.findall(r'[A-Za-z]+', x))
mmss = lambda s: f'{int(s) // 60}:{int(s) % 60:02d}'
n = count(t); lines = [l for l in t.split('\n') if l.strip()]
if len(sys.argv) > 1:                       # python count.py 756  = the real voice file is 756 seconds long
    real = float(sys.argv[1]); print(f'predicted {mmss(n / RATE)}, real {mmss(real)} ({(real / (n / RATE) - 1) * 100:+.0f}%), real speed {n / real:.2f} syllables per second'); sys.exit()
print(f'{n} syllables, {len(t.split())} words: voice {mmss(n / RATE)} at natural speed')
low, high = 11 * 60 * RATE, 15 * 60 * RATE
print('length OK' if low <= n <= high else f'TOO SHORT: add about {12.5 * 60 * RATE - n:.0f} syllables' if n < low else f'TOO LONG: cut about {n - 14 * 60 * RATE:.0f} syllables')
done = 0
for l in lines:
    for m in (10, 20, 25, 60):               # 0:10, 0:20 and 1:00 are for the new opening, 0:25 for the old one
        if done / RATE <= m < (done + count(l)) / RATE: print(f'at {mmss(m)} the voice says:', l)
    if 'வணக்கம் மக்களே' in l and done / RATE > 10: print('welcome line at', mmss(done / RATE), '(new opening: must be 1:30 to 1:50; old opening: around 1:30)')
    done += count(l)
```

* **Targets at natural speed (RATE 5.5):** whole script about **4,000-4,600 syllables** (12-14 min); hook up to 0:25 about **140**; first useful point by about **250**; welcome at about **500**. With another RATE: 12-14 minutes = 720 to 840 seconds × RATE.

### B2b. Learn from every real voice (too long or too short)

The list is `records/script-timing.csv` in the GitHub repo (columns: date, script, voice, syllables, predicted, real, real_speed, mistake, fix_next_time).

* **Before every script:** read `https://raw.githubusercontent.com/disnw2aa/kv-tarn-6153/main/records/script-timing.csv`. Set `RATE` to the average real speed of the last 3 rows with the same voice, and follow every `fix_next_time` note. If the list is empty or cannot be read, use 5.5 and say that the time can be off by about 10%.

* **When the user tells the real length of a finished voice** (or sends the audio): run the code with the seconds, compare predicted and real, and find out **why** it was longer or shorter: voice faster or slower than expected, many numbers spoken as long words, long pauses, a filler section, a section that was too thin. Tell him the result in 2-3 simple lines.

* **Then save one row** with the reason and what to do in the next script. This is allowed without asking (user rule); it only changes the timing and the notes, never another rule of this file. If GitHub cannot be written, give him the row in the chat and say it is not saved yet.

* If this voice is outside 11-15 minutes, also show which lines to cut, or where to add useful content, so he can fix this script now if he wants. Never fix the length by speeding up or slowing down the voice.

### B2c. THE STORY ENGINE (user rule 2026-12-27, the most important section; for all 6 modes)

**The video never feels like a school lesson (point A, point B, point C, point D). The viewer follows a story and learns everything on the way, gets the full answer, and is never bored, irritated or left with the feeling "this was useless".** Where another section is stricter about structure or examples, this section wins; facts, safety and length rules always stay. For a remake (A3) the winning flow of the original stays the base, and this section is used inside it.

**Before writing, fill this card for yourself:**

1. **Fact list:** everything that must be told (from B1). Nothing on it may be lost because of the story.
2. **Viewer's needs:** the 5 to 8 things an ordinary viewer wants to know about this topic: how much, who gains, who pays, why, what about a case like mine, what to check. The script answers every one plainly.
3. **The big question** of the whole video (B1b), answered fully at about 80%.
4. **What carries the story**, whichever fits the topic best: a **person** who wants something and meets trouble (labelled as an example, B7b) / a **mystery** (money, a thing or a name disappears and we follow the trail) / a **challenge** (does the claim survive the test?) / a **fight** between two sides. No natural person in the topic: use the mystery, challenge or fight, never a forced character.
5. **The chain:** put the facts in an order where each one **causes** the next or **breaks** the last: "... ஆனா ...", "... அதனால ...". **Swap test:** if two parts could change places and nothing is lost, it is a list; build the chain again.

**The shape (about 13 minutes; times move with the story):**

| Time | What happens |
|---|---|
| 0:00-0:25 | The most shocking true moment, why it matters to the viewer, the big question opens |
| 0:25-1:30 | The story starts, first useful point by 0:45; around 1:30 the welcome |
| to about 4:00 | What everybody believes, then the first crack in it. A first small answer by about 25% |
| to about 6:00 | Trouble grows; each problem gets its small answer right away |
| about 6:00-7:30 | **The biggest twist, in the middle**, where people get tired |
| to about 10:15 | The hidden side: who gains, who pays, the real money |
| about 10:15-11:45 | **The big answer**: 3 to 5 plain lines with the numbers, then the cases where it is different |
| the end | The first scene closes, a useful bonus, the one comment question, the moral, like / share / subscribe |

**How every line works:**

* **Want first, fact second.** Make the viewer want it, then give it at once (within about 20 seconds). Only the big question stays open longer, and the small answers keep coming on the way.
* **Show it, don't explain it.** A fact arrives as something that happens: somebody opens a bill, a drawer is empty, an officer says one sentence.
* **Change the way of telling every 60 to 90 seconds:** scene, mystery, a short spoken exchange of 2 to 3 lines, live money, twist, a light smile. A new surprise about every 45 to 60 seconds, each one true and from the fact list.
* **2 or 3 lines people would repeat to a friend**, short and true ("வாங்குனது ஒரு வீடு. காசு கட்டுனது ரெண்டு வீட்டுக்கு.").
* **No lecture lines:** no counting ("முதலாவது", "இரண்டாவது", "அடுத்த point"), no definitions, no "இப்போ நாம பார்க்கலாம்", no summary after each part.

**Few questions (user rule 2026-12-27).** At most **6 in the whole video**, the ones the script answers itself and the comment question included; never 2 in a row, at least 1 minute between them. The only real question to the audience is the comment question at the end. Make people curious with **statements**: not "பேர எடுத்தது யாரு?" but "அந்த பேர எடுத்தது officer இல்ல. Computer-உம் இல்ல."

**Numbers and calculations:**

* Say what people **believe**, then break it with the real number. Do not ask them to guess.
* **One hero number per part.** The voice says the start, what changes it, and the result. Long working steps are not read out; if they matter, they go into the SCREEN NUMBERS block (Section C).
* A number **does** something: money goes up, falls, leaks, gets eaten. Then make it real: "ரெண்டு வீடு", "மூணு மாச salary", per day, per tea.
* Never more than 2 calculations together, then the story moves (B7e). Every sum is still exact (B1a).

**The viewer leaves satisfied:**

* Every promise of the hook and title is answered, clearly and with numbers. No "அது ஆளுக்கு ஆள் மாறும்" without saying for whom it is what.
* **Worth-it test for every minute:** a new fact, a turn or a feeling. If the minute can go and nothing is missed, cut it.
* **Everything is said once.** The same fact, sum, joke or meaning in other words is a repeat. Only the hero number of the big answer may come back once at the end.
* **Irritating lines are never used:** "கடைசி வரைக்கும் பாருங்க", "skip பண்ணாதீங்க", "shock ஆயிடுவீங்க", "wait பண்ணுங்க", telling again and again that something big is coming, fake suspense, scolding the viewer, telling him he was wrong or foolish, over-praise, the same opening word line after line.
* **Too few facts for 12 minutes?** Research more. Still thin: write it shorter (not under 11 minutes) and say so. Never fill it up.

**The difference** (example numbers; never copy these lines):

* Lecture: "Petrol bunk ஓனருக்கு மாசம் ஒன்பது லட்சம் commission வருது. முதல் செலவு staff salary, ஒன்றரை லட்சம். ரெண்டாவது செலவு evaporation loss, எண்பதாயிரம்."
* Story: "உதாரணத்துக்கு Senthil-ன்னு வச்சுக்குவோம். ராத்திரி பதினொரு மணி, கல்லாவ எண்ணுறாரு. ஒன்பது லட்சம். அந்த சிரிப்பு அஞ்சு நிமிஷம் கூட நிக்கல. வாசல்ல ஒன்பது பேர் salary-க்கு நிக்கிறாங்க. ஒன்றரை லட்சம் போச்சு. அடுத்து வர்ற திருடனுக்கு முகமே இல்ல. கதவு பூட்டி இருக்கு, CCTV ஓடுது. ஆனாலும் மாசம் எழுநூத்தி ஐம்பது litre petrol காணோம். எடுத்தது காத்து. Petrol ஆவியா பறந்து போயிடுது."

### B2d. Political and government topics (user rule 2026-12-27)

The same story engine, told like an **investigation**, fair to everyone:

* **Start with an ordinary person's life** (a ration queue, a bus ticket, a school fee), labelled as an example, never with a party, a law, a section number or a date. "உதாரணத்துக்கு Lakshmi அக்கா-ன்னு வச்சுக்குவோம். ரெண்டு மணி நேரம் வரிசையில நின்னாங்க. Counter-ல ஒரே பதில்: உங்க பேர் list-ல இல்ல."
* **Follow the trail:** what changed in daily life → who decided it and why → what it costs and who pays → who gains → what is hardly talked about → what it means for this person now. A law or rule is told by what it does to somebody, then named once.
* **Both sides get their strongest point**, in similar time and equally respectful words, so it feels like a real contest and stays fair. Critics' claims are named as claims.
* **Proof comes as a reveal:** an old speech, a government order, a budget number, always VERIFIED, with who and when. Never an invented quote, motive or secret deal; no proof means it is not said.
* The big answer here is **what really happened and what it means in rupees or daily life**, never who is good or bad or whom to vote for. The comment question is about the issue, never about a party.
* The 3-line disclaimer, B11 and B11a stay as they are.

### B3. Beat sheet (Route by Mode)

**First B2c, then this.** The beat sheet says which content belongs in the video; the order, the twists and the telling come from the story card of B2c. The beats and sections are a **hidden writing structure**. Never speak their names or numbers: the viewer hears one continuous story.

#### Path 1: Old Way Beat Sheet (Classic Single-Arc)

| Share | Beat |
| --- | --- |
| **0:00 to 0:25** | Hook only (~50–55 words): tease only the 2 strongest points. Zero greeting or subscribe ask (see B3a) |
| **0:25 to 1:30** | Start the story; give the first useful point by 0:45 (~40–45 words), then keep the story moving |
| **Around 1:30** | *(If political: 3-line Political Video Disclaimer immediately before the welcome line — see B11)* Welcome with the **WELCOME LINE of the chosen channel** (Section 0) and one short subscribe ask, then continue the story |
| ~15% | The starting point: the old belief or the situation, with a number, and the first crack. By the end of this beat (about 25% in) give a first small answer in 1-2 lines; the big question stays open |
| ~15% | The trouble grows: the first problem hits the person, mystery or challenge of B2c (**clearly labeled as an example/hypothetical unless it is a sourced, true story**) |
| ~15% | **The biggest twist**, in the middle of the video |
| ~15% | How it really works, found out step by step because of the twist, never listed |
| ~13% | The hidden side: who gains, who pays, higher stakes |
| ~12% | **The big answer** with numbers: before vs after, and the cases where it is different |
| last ~9% (about 60-70 s) | Light ending: the first scene closes (no recap that repeats the video), the real bonus, the **single comment question**, the moral, and one tight **like, subscribe, and share if useful** ask (**NO next video tease**) |

#### Path 2: New Viral Way Beat Sheets (Pick the Matching Engine)

Keep the same **Hook (0:00–0:25, ~50–55 words)**, **Story Start + First Useful Point (by 0:45, ~40–45 words)**, **Welcome + Short Subscribe Ask (around 1:30)** *(+ if political, 3-line Political Video Disclaimer immediately before the welcome line — see B11)*, **First Small Answer by ~25%, Biggest Twist in the Middle, Big Answer at ~80% (B2c)**, and **Light Ending (~9%, 60-70 s, NO next video tease)**, and shape the middle (~85%) using the chosen engine:

* **Engine 1 (Pocket-Trap Simulation):**

  * *Beat 1 (~15%):* Day-1 brochure/showroom promise + introduce 2-3 relatable Tamil characters (*e.g., explicitly say "உதாரணத்துக்கு Priya, Arvind, Vignesh-ன்னு வச்சுக்குவோம்" / "for example, imagine Priya"*) with exact usage numbers + a first small answer by ~25%.

  * *Beat 2 (~15%):* Round 1 — Day-1 & basic running ₹ calculation + **Scoreboard 1** (apparent winner leads).

  * *Beat 3 (~15%):* Twist 1 — The hidden cost nobody mentions (EB slabs, battery degradation, fine print, maintenance) + **Scoreboard 2** (the math flips).

  * *Beat 4 (~15%):* Twist 2 — Real-life factors (resale crash, waiting time cost, loan EMI interest) + **Final Scoreboard**.

  * *Beat 5 (~12%):* The 3-Zone Cutoff with a clear winner in each zone, said as a result, not an order (*"Daily 50 km ஓட்டுறவங்களுக்கு EV தான் கம்மி. Daily 10 km தான்னா petrol தான் கம்மி"*, never *"pick X"*) + 3 things that are worth checking in the papers before signing.

* **Engine 2 (Business X-Ray P&L / "Follow the Money"):**

  * *Beat 1 (~15%):* Massive visible revenue/crowd illusion vs. actual net profit reality + itemized Setup Capex or per-unit breakdown + a first small answer by ~25%.

  * *Beat 2 (~15%):* Behind-the-scenes daily grind (or distributor/tax cuts) + unit-level sourcing secret (raw vs. ready-made cost).

  * *Beat 3 (~15%):* Gross Revenue math or pricing psychology tricks (realistic peak vs. dull days).

  * *Beat 4 (~15%):* The money disappears cost by cost (rent, staff salaries, wastage, parking income), each cost as something that happens to the owner, the biggest one last; what is left is said after the big cuts, not after every line.

  * *Beat 5 (~12%):* Cash vs. Bank Loan EMI reality / City vs. Town-Village Capex, appreciating land asset, & 5-year payback math + what the shops that do make profit do differently, shown in one of them.

* **Engine 3 (Hidden Brand / Icon Decode):**

  * *Beat 1 (~15%):* Childhood/everyday nostalgia hook + surprising reveal (same owner / why it vanished / how it survived) + the first half of the secret by ~25%.

  * *Beat 2 (~15%):* Founding struggle & origin story + one *"Did you know?"* product/engineering trivia fact.

  * *Beat 3 (~15%):* The bold turning point, competitor attack, or government rule shift.

  * *Beat 4 (~15%):* Local Tamil shop simulation (*clearly framed as an example, e.g., "உதாரணத்துக்கு Murugan Anna-வோட கடை-ன்னு வச்சுக்குவோம்"*) proving how the strategy works in real life.

  * *Beat 5 (~12%):* Rise vs. Fall numbers + what this story shows for any work or business, in one strong line.

* **Engine 4 (Salary & Habit Blueprint):** tell it through one example person from start to end (*"உதாரணத்துக்கு Arvind-ன்னு வச்சுக்குவோம், salary இருபத்தி ஐயாயிரம்"*). The viewer learns the full method by watching what the person did and what it gave in rupees. Never order the viewer to do it, and never name a fund, share, app or scheme to put money in.

  * *Beat 1 (~15%):* Painful 20th-of-the-month bank balance reality + why most people fail (2 psychology traps; a percentage only with a VERIFIED source) + a first small answer by ~25%.

  * *Beat 2 (~15%):* The person tries the first 2 named habits and we see what each one changes, with live ₹25,000–₹30,000 Indian salary math.

  * *Beat 3 (~15%):* The next 2 named habits appear because something goes wrong: everyday Tamil temptations (UPI frictionless spending, online sales, No-Cost EMI).

  * *Beat 4 (~15%):* The Fatal Mistake (the one trap that resets progress back to zero).

  * *Beat 5 (~12%):* Step-by-step 12-month live math blueprint of the example person, showing exact monthly numbers and one clear total.

### B3a. Opening Timing & Retention Rule (Strongest 0:00–0:10 Hook, Calibrated for `Puck` TTS)

* **Default TTS Pace (`Puck`):** natural speed, about **2.2 spoken Tamil words/sec** (about 5.5 syllables/sec on average, see B2a), lively like a real YouTuber: never rushed, never slow.

* **0:00 to 0:25 — Hook Only (~50–55 words):**

  * **0:00 to 0:10 (High-Impact Double Hook):** This is the **single most critical window** of the entire video. Stop the scroll instantly using a **pattern interrupt, pocket-hit shock, or sharp number contrast** (no warm-up, no "இன்னைக்கு நாம பார்க்கப்போறது…", no slow storytelling). Line 1 hits the sharpest contrast tied directly to the title promise; Line 2–3 adds the high-stakes twist or personal loss/gain angle.

  * **0:10 to 0:25:** Tease **only the 2 strongest points** of the video. Do **not** list every middle section.

  * **No greeting or subscribe ask** anywhere in 0:00 to 0:25.

* **0:25 to 1:30 — Start the Story & First Useful Point by 0:45 (~40–45 words), then keep the story moving:**

  * Begin the main story immediately and deliver the **first useful point** right away so viewers get real value before the welcome.

* **Around 1:30 (not strict, at a natural pause) — Welcome & Short Subscribe Ask:**

  * **If the video is political:** Place the mandatory **3-line Political Safety Disclaimer** from Section **B11** **immediately before the welcome line, after the story start**.

  * Place the respectful **WELCOME LINE of the chosen channel** (Section 0) and **one short subscribe ask** around **1:30**, then continue the story.

* **Trim Rule (Do Not Speed Up the Voice):**

  * If the hook is too long, **cut words**. **Do not speed up the voice.**

* **Single Best Hook Only:** Put the single strongest hook directly inside the script. **Do NOT output extra/alternate hook options** after the script.

### B3b. NEW OPENING (only if he picked it; wins over B2c, B3, B3a, A3 and B8 up to the welcome)

Made because most viewers left in the first 8 to 15 seconds, while those who stayed watched on. The hook is short, the first answer comes early, and the story never starts a second time.

| Time | Syllables (6 per second) | What the voice does |
|---|---|---|
| 0:00-0:03 | about 18 | **The title's promise as a picture**: one short sentence (under 10 words) that says what the thumbnail shows. No question, no "imagine", no greeting |
| 0:03-0:10 | about 42 | The most shocking true fact about it, with **one number only** |
| 0:10-0:20 | about 60 | **The first small answer**: what really happened or where the money really went, in one plain line. The bigger "why" stays open |
| 0:20-1:00 | about 240 | **The same moment goes on**: what people did, saw and missed, step by step, something new about every 10 seconds. The big question opens once, as a statement |
| 1:00 to the welcome | | Only the background the story needs now, a few lines, opened by a line that makes it wanted ("இத்தனைக்கும், அது ஒரு சாதாரண ஊர் இல்ல."). It ends one small point and leaves one question open |
| **anywhere from 1:30 to 1:50** | 520 to 600 before it | (politics: the 3 disclaimer lines,) WELCOME LINE and one short subscribe ask |

* **Start in the middle of the strongest scene of the whole story**, also when it happens late, then stay there. No jump back to an ordinary day, a salary, a price list, a history lesson or a list of what comes in the video before 1:00.
* **Place of the welcome block (user rule 2026-12-30): the story decides, anywhere from 1:30 to 1:50.** Look at all sentence ends in these 20 seconds and take the best one:
  1. One small point has just ended there. Never inside a sentence, a calculation, a list or an emotional moment.
  2. The line before it leaves **one question open** as a statement ("பஸ் full-ஆ போகுது, ஆனா owner கையில காசு இல்ல."). Never "we will see after this".
  3. The block is short: welcome line + one subscribe sentence, 10 to 12 seconds, so with the 2 s disclaimer card 12 to 15 (the 3 political lines come on top).
  4. The first line after it **goes on with that same open question**, same person, place or number. No "சரி, இப்போ விஷயத்துக்கு வருவோம்", no new start, no summary.
  Test: read the script without the block. The line before and the line after must fit together as if nothing had been there. If no place passes, change the lines around it, not the time range.
* **From about 0:55 the presenter is on the screen**, but the voice does not change: no greeting and no "நான்" before the welcome line, the story just goes on.
* **An example person** is introduced in half a line inside the running scene ("உதாரணத்துக்கு அவர் பேரு Saravanan-ன்னு வச்சுக்குவோம்"), never as a new start.
* **No riddles that make sense only later**, at most 2 numbers in the first 20 seconds, no list.
* **What the opening tells is not told again later in the same words.** The later scene brings new details.
* **Every line can be shown** as one picture with movement (who or what, does what, where), because the video changes the shot about every 3 seconds. Mix places and light: not a whole minute in one dark place, unless the story truly has nothing else.
* **Write 5 different openings for yourself** (a strange picture, a loss, a contradiction, a last moment, a found object), give each 1 to 10 for: fits title and thumbnail, picture in the first second, money or feeling, simple words, wish to know more. Send only the best one inside the script; no alternatives.
* **Test:** cover everything after 0:10. Does a stranger know what it is about, and does he want the next line? Then read from 0:20 to 1:00: is there any line where the story stops? Rewrite it.
* The line about "two clear picture ideas in the first 10 seconds" and "tease the 2 strongest points" are for the old opening only.

### B4. Bridge lines (NO spoken part labels)
Never say "பகுதி 1", "பகுதி 2", "Part 1" or a section title in the voice-over. It sounds like a lesson and gives viewers a point to leave. Open each new section with one natural **bridge line** that closes the last point and pulls into the next one. Mostly a statement, because questions are few (B2c). Rotate the types and never use the same type twice in a row:
- **Doubt:** "Bill குறையுது, உண்மை தான். ஆனா பக்கத்து வீட்டுக்காரர் இத போட்டுட்டு கழட்டிட்டாரு."
- **Problem:** "இதுவரைக்கும் கணக்கு super. ஆனா ஒரு செலவ நாம இன்னும் சேர்க்கவே இல்ல."
- **Story moment:** "Priya சந்தோஷமா இருந்தாங்க. மூணாவது மாசம் bill வந்துச்சு."
- **Contrast:** "Showroom-ல சொன்னது ஒண்ணு. வீட்டுல நடந்தது வேற."

These are examples of the style. Write fresh lines that fit each video; do not copy them.

### B5. Strict CTA Placement & NO Next-Video Tease

* **NO audience questions or comment prompts during the main video.** Do not interrupt the story to ask viewers to comment or answer in the middle of the script. Self-answered questions count too: at most 6 questions in the whole video (B2c); make people curious with statements.

* Ask for a comment or the viewer's opinion **ONLY ONCE** in the entire video, at the **very END** (in the light ending, before the moral).

* In **New Viral Way**, make this single end-of-video comment ask a **specific binary/tribal choice or numbered poll** (for example: *"நீங்க Petrol, EV, இல்ல CNG — எதுல வர்றீங்க?"*, *"நீங்க counter-ல popcorn வாங்குற team-ஆ இல்ல வெளியவே சாப்பிட்டுட்டு போற team-ஆ?"*).

* **Subscribe is asked twice only:** once in the welcome (around 1:30; new opening: 1:30 to 1:50), and once at the very end.

* **Final Closing CTA (End Only):** After the single comment question and moral, close with **one quick, warm ask to like, subscribe, and share the video if they found it useful** (plus "நன்றி").

* **STRICT NO NEXT-VIDEO TEASE RULE:** NEVER mention, hint at, or tease the next video topic anywhere in the ending.

### B6. Moral

Near the end, give one clear moral in 1-2 simple sentences that comes from the facts of this video. It must not take a political side or tell viewers how to vote.

### B7. Retention

* A fresh small hook about every 45 seconds. Rotate: surprising number, short story, contrast, reveal, a statement that opens a doubt.

* Keep 2-3 open loops ("ஆனா இதுல ஒரு பெரிய சிக்கல் இருக்கு…") and pay all of them.

* **Cliffhanger bridge at every section change:** Never end a section flat. Place one short curiosity or tension line that pulls the viewer into the next section (B4), so nobody finds a point to leave.

* Add a strong fact or story in the middle (around Sections 2-3) and near the result.

* No spoken lists of points. If several things of one kind must be told, each one happens in the story; 3 items at most in one breath.

* Do not repeat catchphrases or paragraph openers. The word twist appears at most 2 times.

* No "next we will see…" lines: the bridge line does that job.

* The hook promise must be delivered. No filler.

### B7a. Clarity (easy to understand)

* Small answers all the way, the first by about 25%, so nobody feels held back; the big answer comes complete at about 80% (B2c), said plainly, with numbers, and with the cases where it is different.

* An everyday Tamil example only where an idea is hard, not one per section (bus stop, tea shop, ration queue, cricket over, EMI, phone battery).

* Make big numbers feel real: compare them to something people know (per family, per day, how many metro lines, how many football grounds).

* No takeaway line after each section. One short plain line only after a really hard idea, at most 2 in the whole video ("அப்போ simple-ஆ சொன்னா…" at most once).

* Plain test: if a 12-year-old can't repeat a line back, rewrite it.

### B7b. Engagement (strong and gripping)

* **Honest Character & Story Rule:** Never present a made-up character or fictional scenario as a real true story. **Unless it is a verified, sourced true story, always frame it clearly as a hypothetical example** (e.g., *"உதாரணத்துக்கு Priya-ன்னு வச்சுக்குவோம்..."* / *"for example, imagine Priya..."*). Carry that one example/character set through the video.

* Voice the viewer's hidden doubt as a statement and answer it at once ("இந்த இடத்துல எல்லாருக்கும் ஒரு சந்தேகம் வரும். Subsidy இருக்கேன்னு."). At most 2 times, in different words.

* "Why it matters to you" is felt from the story (their bill, their salary, their family); say it openly at most 2 times in the video.

* Emotion path: curiosity, surprise, tension, relief and answer. Place each one on purpose.

* Rhythm: after 2-3 longer lines, one short punchy line ("ஆனா அது நடக்கல."). It wakes the listener and gives the TTS a natural pause.

* One myth vs fact moment in every video.

* The bonus is useful: something the viewer can do or check (a tip, a warning sign, a simple step), not just one more fact.

### B7c. Human Psychology & Attention Engineering (Mandatory)

Design every script around proven human psychology triggers so viewers stay hooked through 12–14 minutes without getting bored or distracted:

1. **Zeigarnik Effect (Open Loops):** Plant unresolved tension early and hold the payoff until later. The human brain dislikes unfinished patterns and resists clicking away.

2. **Loss Aversion & Pocket Hit:** People react twice as strongly to losing ₹10,000 as gaining ₹10,000. Frame key stakes around hidden losses, silent traps, or missed savings.

3. **Curiosity Gap & Pattern Interrupts:** Break predictability every ~40–45 seconds with a sharp contrast, a myth-vs-fact flip, a sudden 3–4 word punchy line, or a surprising number jump.

4. **Identity Mirroring:** Articulate the exact inner doubt or habit of a typical Tamil viewer (as a short statement, at most 2 times) so the script feels like a sharp 1-on-1 conversation, not a lecture.

5. **Dopamine Pacing (Tension → Relief → Reward):** Never stay flat in one emotion. Cycle build-up → mini-answer → practical reward in every section so viewers keep getting small hits of clarity for staying.

6. **Social Proof & Tribal Choice (End Only):** Ground scenarios in relatable Tamil peer behavior throughout, and channel that energy into the **single binary/numbered comment poll at the very end**.

### B7d. Investigative & Case-Study Upgrades (Content-Based — Not Forced on Every Video)

Apply these **only** when the topic fits: corporate/billionaire case studies, hidden brand decodes, policy/system deep dives, or political/historical explainers. Do **not** force all of them into simple money-math or checklist videos (though a quick cliffhanger bridge and the natural Tamil touches of B9 help almost any video):

1. **Escalate stakes across sections:** Order middle sections so each reveal feels bigger than the last instead of equal checklist items: *Why → Problem / Backlash → Money → Hidden Power → Big Future*.

2. **1-line perspective flip on big twists:** Frame major reveals sharply so they feel smart and memorable (e.g., *"நீங்க பாக்குறது X இல்ல, Y"*).

3. **Stacked dated proof for big claims:** When explaining a long-term trend or corporate shift, line up 2–3 quick chronological proof points (e.g., 2024 → 2025 → 2026) instead of repeating one general claim.

### B7e. Rest the Viewer (Mandatory — long maths in the middle tires people; check the real drop-off in YouTube Studio when the user shares it)

1. **Never more than 2 calculations back to back.** After every 2 calculations or scoreboards, put one short breather of 2-4 lines: what happened to the example person, a real-life moment, or a light line. The breather moves the story forward; it is not filler.

2. **Finish the person's story.** The example person comes back in every section and their story closes near the end with a clear result (*"கடைசில Priya அந்த paper-அ கிழிச்சு போட்டாங்க."*): did they win or lose, and how many rupees. If the hook used them, the ending answers the hook.

3. **2-3 light smiles in the whole script.** Small daily-life humour that comes from the topic (the look on the face when the bill arrives, the relative who gives free advice). Never forced, never one after another, never in a sad or serious moment, and never about a person's body, caste, religion, gender, disability or poverty. If a joke does not fit, leave it out.

### B8. Write for visuals

Most lines carry something that can be shown: a number, a place, an action, a step of a process, a before/after, a comparison, or a live scoreboard update. Then the video gets fast cuts, charts, maps, diagrams, and programmatic 2D animations instead of plain frozen pictures. Avoid long vague lines.

**Lines that are easy to show:**

* Most lines should have something to draw: a person or thing, an action and a place. Example: "Ravi petrol bunk ல ஐநூறு ரூபாய்க்கு petrol போடுறாரு", not "செலவு ரொம்ப அதிகமாகுது".

* In calculations, one number per line and only the numbers that matter (B2c, hero number). Say them as something that happens (money leaks, a pile falls, a race turns), so the video can show it as an advanced infographic and not as a table.

* The first 10 seconds must have two clear picture ideas, because the video shows two pictures at once.

* A made-up person must be introduced as an example.

* Keep the lines natural to speak. Do not force a person or place into a line where it does not fit.

### B9. Spoken language (Tamil + Simple English in English Letters)

* **Respect, always வாங்க / போங்க (user rule 2026-12-27):** the viewer is நீங்க with respectful verbs (பாருங்க, சொல்லுங்க, நினைச்சுக்கோங்க), never நீ, டா, டி or வா / போ. Grown-up people in the story get respect too: "Senthil எண்ணுறாரு", "Lakshmi அக்கா சொன்னாங்க", never "எண்ணுறான்". Respectful but still friendly and everyday, not stiff.

* **Written for the mouth:** read every line aloud in your head; if a real person would not say it like that to a friend, rewrite it. Mix short and longer sentences. No dramatic words (பயங்கரமான, அதிர்ச்சியூட்டும், நம்பவே முடியாத) where the fact is strong by itself.

* Spoken forms: ஆனா, அப்புறம், இல்ல, இருக்கு, பண்ணுனாங்க, சொன்னாங்க. No bookish Tamil.

* **Natural Tamil flavor:** Include **5–6 natural spoken Tamil sayings, idioms, everyday comparisons, or light playful phrases** per script (*"தூக்கி வாரி போட்டுச்சு"*, *"கணக்கு உதைக்குதே"*), spread over the whole video and never two close together, so the voiceover sounds like a real creator speaking, not plain TTS prose. Use only sayings that people in every Tamil Nadu district understand and that the voice can say clearly, different ones in each script. If one does not fit the line, use fewer.

* **MANDATORY ENGLISH-LETTER MIX:** Mix in simple English words **written in English letters** (NOT transliterated into Tamil script like `டிக்கெட்` or `பாப்கார்ன்`) so the presenter sounds knowledgeable, sharp, and modern, like a smart Chennai friend explaining. About 1-2 English words in most sentences (roughly 10-15% of the words), always for the key idea of the line, never a whole English sentence.

* Use words everyone knows: ticket, popcorn, profit, loss, margin, tax, bill, EMI, system, process, data, plan, budget, market, strategy, impact, reason, result, problem, solution, risk, technology, research, report, rule, control, pressure, target, team, operation, level, update, point, step, simple, basic, main, real, actually, exactly, important.

* Good: `"இதுல main problem என்னன்னா, data சரியா இல்ல."` / `"ஒரு large popcorn-ல real profit முன்னூற்று முப்பத்தி ஏழு ரூபாய்."`

* Bad: transliterating basic English words into Tamil script (`ப்ராபிட்`, `மெயின் ப்ராப்ளம்`), whole English sentences, or heavy corporate words like paradigm, infrastructure, ramifications, mitigate, consequently.

* When a key term is a bit technical (thermal imaging, decoy pricing, proportionate deduction), keep it in English and explain it once in one easy Tamil line.

* Sentences of 8-18 words, never over 25. One idea per sentence.

### B10. TTS-ready text

* One spoken sentence per line in the script copy block.

* Plain text only: no brackets, slashes, emojis, bullets, hashtags, stage directions or symbols (write ₹, %, &, km as spoken words).

* Write numbers, years and short forms the way they should be spoken when the TTS could misread them (for example "டி 37" for T37).

* Do not date the script too hard: say "இந்த வீடியோ போடும்போது" (as of this video) instead of building it around "day 8", so the video stays relevant longer.

### B11. Balance and safety

Be fair to all sides, separate fact from opinion, no predictions as facts, no voting advice, neutral words for sensitive events.

* **Political Video Safe-Zone Disclaimer (Mandatory for Political Topics):** If the video touches politics, political parties, elections, or politicians, insert these exact 3 lines **immediately before the welcome line, after the story start** to stay in the safe zone:

  * `இந்த video education purpose காக மட்டும் தான்.`

  * `நாங்க எந்த கட்சிக்கும் ஆதரவாவோ எதிராவோ பேசல.`

  * `எந்த கட்சியையோ தனி நபரையோ அவமானப்படுத்துறது எங்க நோக்கம் இல்ல.`

* **Company Safety Rule (Mandatory):** When discussing any named company or brand, **state only verified facts with proof**. **Never** call a named company `"scam"` or `"cheating"` (avoid defamatory labels; describe only documented facts, fines, policies, or verified data neutrally).

### B11a. Clear answer, never advice (YouTube monetisation safety, strict)
YouTube does not pay channels where an AI presenter acts as an expert who advises on money, health, law or politics. So the script explains and shows the result; the viewer decides. **But every video still gives ONE clear, direct answer with numbers. Never leave the viewer confused.**
- **Say the winner and the proof**, for each case: *"Daily 50 km ஓட்டுறவங்களுக்கு, அஞ்சு வருஷத்துல EV தான் ஒரு லட்சம் ரூபாய் கம்மி. Daily 10 km தான்னா, petrol தான் கம்மி."* (sample numbers)
- **Never order the viewer to buy, sell, invest, borrow, cancel or sign**: no *"கண்டிப்பா EV வாங்குங்க"*, *"மாசம் 5,000 SIP போடுங்க"*, *"இத தான் எடுக்கணும்"*.
- **Never dodge**: no *"அது உங்க இஷ்டம், நீங்களே முடிவு பண்ணிக்கோங்க"* in place of an answer. That is boring and annoying.
- The presenter is a smart friend who tells a story, never a doctor, lawyer, financial adviser or expert, and never says so.
- Safe useful tips are fine: something to check on a bill, a common trap, an official rule or a complaint number.

### B11b. "Our view" (every script, written by you, no question to the user)
2 short lines (about 8-10 s) with one honest point of view that follows from the facts of THIS video.
- **Place**: straight after a surprising number or twist where the viewer is already thinking it, in the middle or near the result. Never its own section, never announced as an opinion speech.
- **Sound**: a friend talking. Good: *"உண்மைய சொன்னா, popcorn விலை அதிகம் தான். ஆனா அது இல்லன்னா, ticket விலை இன்னும் ஏறியிருக்கும்."* Bad: *"எங்களுடைய கருத்து என்னவென்றால், திரையரங்குகள் விலையை குறைக்க வேண்டும்."*
- **A real point**: something a viewer could agree or disagree with, not "எல்லாத்துலயும் நல்லதும் இருக்கு, கெட்டதும் இருக்கு". Different opening words in every script.
- **Safe**: no attack on a company or person, no political side, no buying advice, no lecture, no scolding the viewer.
- **Never invent a personal experience** (*"நான் நேர்ல பாத்தேன்"*) unless the user told you that story.
- In the delivery, show these 2 lines separately so the user can read them once and change them (see C). It is his channel's view, so he should agree with it. Do not wait for an answer.

### B11c. Speak the sources
Say where the 2 or 3 biggest numbers come from, inside a normal line: *"இது நாங்க சொல்றது இல்ல, EB-யோட rate card-லயே இருக்கு."* Only VERIFIED sources, only 2 or 3 times, worded differently each time, never page numbers, order numbers or links in the voice.

### B11d. Final safety and boredom check (line by line)
Rewrite every line where the answer is yes:
1. Does it tell the viewer to buy, sell, invest, borrow, vote or take a treatment?
2. Does the presenter sound like an expert giving advice?
3. Does it blame a named company or person without a VERIFIED source, or use words like scam or fraud about them?
4. Is it boring, a lecture, a repeat, or a dodge without an answer?
5. Could the same line sit in any other video on this topic?
6. Is it a lesson line, a repeat in other words, a filler, an irritating line or a question too many (B2c)?

Then confirm: one clear answer with numbers, "our view" there and safe, 2-3 sources spoken, the original angle paid off.

**Then run this check with code** (script in `script.txt`, one sentence per line). Fix every FIX; read every LOOK in the script and rewrite it if it bores or irritates. Run it again after every edit:

```python
import re, difflib
L = [l.strip() for l in open('script.txt', encoding='utf-8') if l.strip()]
W = [len(l.split()) for l in L]; at = [sum(W[:i]) for i in range(len(L))]; total = sum(W); minute = total / 13
q = [i for i, l in enumerate(L) if '?' in l]; n = sum(l.count('?') for l in L)
print('questions:', n, 'FIX: at most 6' if n > 6 else 'OK')
for a, b in zip(q, q[1:]):
    if at[b] - at[a] < minute * .9: print('FIX: questions too close, lines', a + 1, 'and', b + 1, '|', L[a], '|', L[b])
for i, l in enumerate(L):
    if l.count('?') > 1: print('FIX: 2 questions in line', i + 1, l)
    if re.search(r'முதலாவது|இரண்டாவது|மூன்றாவது|நான்காவது|அடுத்த point|பார்க்கலாம்|பாக்கலாம்|பார்க்கப்போற|பாக்கப்போற|பகுதி|என்றால் என்ன', l): print('LOOK lecture line', i + 1, l)
    if re.search(r'கடைசி வரை|skip பண்ணா|shock ஆய|shock ஆகி|wait பண்ணுங்க|miss பண்ணா', l, re.I): print('FIX irritating line', i + 1, l)
    if len(l.split()) > 25: print('FIX too long, line', i + 1)
    for j in range(i):
        if min(W[i], W[j]) > 3 and difflib.SequenceMatcher(None, l, L[j]).ratio() > .66: print('LOOK repeat, lines', j + 1, 'and', i + 1, '|', L[j], '|', l)
num, run = re.compile(r'\d|லட்ச|கோடி|ஆயிர|ாயிர|நூறு|நூத்தி|percent'), 0
for i, l in enumerate(L + ['']):
    if num.search(l): run += 1
    else:
        if run > 4: print('LOOK', run, 'number lines in a row, lines', i - run + 1, 'to', i)
        run = 0
first = [l.split()[0] for l in L]
for w in sorted(set(first)):
    if first.count(w) > max(5, len(L) * .06): print('LOOK', first.count(w), 'lines start with', w)
words = ' '.join(L).split(); g = [' '.join(words[i:i + 3]) for i in range(len(words) - 2)]
for s in sorted(set(g)):
    if g.count(s) > 3: print('LOOK phrase', g.count(s), 'times:', s)
```

**Last, read it once as a tired viewer at night** and mark every place where you would swipe away, feel taught, feel the same thing was said before, or ask "so what?". Rewrite those places. Then tick the fact list and the viewer's needs of B2c: every one is in the script.

## B12. Voice Selection (`Puck` Default + `M3` Default Presenter) & Natural TTS Style Prompt

After finalizing and auditing the script, output:

1. **Default Preferred Voice & Presenter:** **`Puck`** (channel user's preferred signature voice for all videos) paired with **`M3` (Male — glasses, curly hair, beard, olive bomber jacket — Channel Default)** (or `M2` / `H1` / `F1` if better suited).

2. **3 Male Alternative Voice Suggestions (Age 20–30 vibe):** Young, clear, engaging voices suitable for this video (voice name, tone/pitch, and why it fits).

3. **3 Female Alternative Voice Suggestions (Age 20–30 vibe):** Young, clear, engaging voices suitable for this video (voice name, tone/pitch, and why it fits).

4. **Male vs. Female Verdict:** Explicitly state **whether Male is best or Female is best** for this specific video and why.

5. **Final Voice Style Prompt** inside a standalone **copy-text code block** (user rule 2026-12-27: natural like a real human and a very good speaker, never over-acted, never robotic). Too many acting orders make the voice overdo it, so keep it plain and short, about 90 to 130 words, built from:

   * **The base, always in it:** *"Speak natural everyday Tamil like a real person who tells a true story to a friend and is a very good speaker. Calm, confident, warm and respectful. Lively normal speed, not slow, not rushed. The voice moves up and down only as much as in a real talk. No acting, no shouting, no dramatic whisper, no fake laugh, no radio, news reader, teacher or advertisement tone. Not flat and not robotic either: every sentence sounds as if it was thought of just now. Short natural pauses. Say English words the way Tamil people say them."*

   * **Then 3 or 4 places of THIS script** by their first words, each with one small change (the hook a little sharper, the twist with a little more energy, a short pause before the big number, the ending warm). Never more, never strong emotions such as crying, angry or super excited.

   * No list of feelings, no "energetic, exciting, engaging, lovable" words.

Reference Roster (pick 3 Male & 3 Female matching the script's age 20–30 vibe; verify availability if the user specifies a newer TTS model version):

* **Money-Math, Finance Comparisons & Business P&L (Engines 1, 2, 4):**

  * *Default Preferred:* **`Puck`** | *Default Presenter:* **`M3` (Male — glasses, curly hair, beard, olive bomber jacket)** | *Default Gender Verdict:* **Male is best** for a sharp, friendly Chennai-friend way of doing rupee math.

  * *Typical Age 20–30 Male Alternatives:* **`Enzo`** *(Crisp & eager · Low pitch)*, **`Ludo`** *(Confident & clear · Low pitch)*, **`Mako`** *(Energetic & colorful · Low pitch)* (or **`Sadaltager`** / **`Orus`** on Gemini 3.0/3.1).

  * *Typical Age 20–30 Female Alternatives:* **`Cleo`** *(Warm & engaging · Medium-high pitch)*, **`Nika`** *(Warm & approachable · Medium pitch)*, **`Leda`** *(Youthful & vibrant · Medium pitch)*.

* **Nostalgic Brand Decodes, Bikes/Cars & Rise-and-Fall Stories (Engine 3 / Historical):**

  * *Default Preferred:* **`Puck`** | *Default Presenter:* **`M3` (Male — glasses, curly hair, beard, olive bomber jacket)** | *Default Gender Verdict:* **Male is best** for casual smart-friend storytelling.

  * *Typical Age 20–30 Male Alternatives:* **`Enzo`** *(Crisp & eager · Low pitch)*, **`Rami`** *(Warm & approachable · Low pitch)*, **`Mako`** *(Energetic & colorful · Low pitch)*.

  * *Typical Age 20–30 Female Alternatives:* **`Cleo`** *(Warm & engaging)*, **`Leda`** *(Youthful & vibrant)*, **`Zephyr`** *(Bright & friendly)*.

* **Family Budgeting, Lifestyle, Education & Health/Safety Explainers:**

  * *Default Preferred:* **`Puck`** (or switch to female alternative if desired) | *Default Presenter:* **`M3` (Male — glasses, curly hair)** or **`F1` (Female — Ponytail, Mint Jacket)** | *Default Gender Verdict:* **Female is best** for relatable, warm household trust (or `M3` Male if heavily business/data focused).

## C. Deliver (Streamlined — 4 Items Only by Default)

Deliver **ONLY** these 4 items first so the response stays clean and ready for TTS generation:

1. **Voice & Presenter Recommendation:**

   * **Default Preferred Voice & Presenter:** **`Puck`** + **`M3` (glasses, curly hair)** *(or note if `M2` / `H1` / `F1` fits better)*.

   * **3 Male Alternatives (Age 20–30)** suited for this video.

   * **3 Female Alternatives (Age 20–30)** suited for this video.

   * **Male vs. Female Verdict** (explicitly say which is best and why).

2. **Final TTS Style Prompt** (B12, point 5: natural, plain, not over-acted) in its own clean **copy-text code block**, ready to paste into Google AI Studio.

3. **Final Verified Voice-Over Script** in its own clean **copy-text code block ONLY** (**NO downloadable `.txt` file**), with word count, exact syllable count and predicted time from the code in B2a. **Single best hook only — NO extra/alternate hook options.**

4. **Short check box (max 10 lines):** the 2 "our view" lines ("Read these once; change them if you don't agree"), the original angle in one line (for remakes: the 3 new things), the **title and the thumbnail** decided in B1c (title, picture idea in one line, the 2 or 3 words), and the **source list for the description** in its own copy block, one name + link per line, only sources really used. **Only if the voice leaves out working steps of a calculation:** a small copy block **SCREEN NUMBERS** (spoken line -> the steps to show), which he gives to the video skill together with the script.

*After delivering these 4 items, ask the question of Section E:* **"Do you need the title, description and thumbnail prompt too? yes / no"** *Then one short line:* *"You can also ask for the **beat sheet**, **fact-check table**, or (for remakes) the **What We Kept / Cut / Fixed** summary. Next step: generate the voice in AI Studio, then give the script and the audio to **`vishayam-long-form-videos`**."* — **Only generate those extras if the user explicitly asks.**

**Also save the finished script in the ideas list as Done (A5), without asking.**

## D. Changes

Change only what the user asks, then run the post-generation check & fix pass and checklist again.

## E. Title, description and thumbnail prompt (only after a "yes")

Right after the 4 items of Section C, ask exactly one question: **"Do you need the title, description and thumbnail prompt too? yes / no"**. Yes: send these 3 together, no more questions. No: stop and do not ask again. If he asks for only one of them ("only title", "thumbnail prompt"), send only that one. He can also send any script and / or title of his own and ask for them; read it first and build on it.

**The best title and the thumbnail idea were already decided in B1c**: they are the BEST PICK here; the other titles and prompt 2 are other ideas for the same promise.

The title, the thumbnail and the first description line all promise the **same one thing**: the strongest number, question or surprise of this script, and the script must really answer it.

**1. Title: 3 titles**, each alone in its own copy block, with the label (**BEST PICK**, **Option 2**, **Option 3**) as normal text above the block, then one line on why the best pick wins.

   * **95 characters at most**, usually 75 to 90, never filled up only to be longer. One emoji at most, no all-caps shouting.
   * **The famous name or main topic comes first (user rule 2026-12-29)**, as the first word or two, because phones cut the end; then the curiosity. The title gives the topic or place, the thumbnail gives the doubt: never the same words in both.
   * **2 titles with one `|`:** `<Tamil + English mix> | <English search words>`. Left side: 50 characters at most, the famous name or main topic first, the full curiosity, clear alone because phones cut the rest. Right side: English words people really type, usually ending in "in Tamil", adding a new search word instead of translating the left.
     `Solar Panel போட்டா EB Bill உண்மையா Zero ஆகுமா? | Solar Panel Real Cost in Tamil`
   * **1 title without `|`:** one long Tamil + English mix, main question or number in the first 50 characters, then a second reason to click. For a person's story this is often the best pick.
     `₹25,000 Salary, மாசக் கடைசில வெறும் ₹312! Arvind பண்ண ஒரே Change, எல்லாமே மாறுச்சு!`
   * No order to buy, sell, invest or skip; questions and results are fine ("வாங்கலாமா?", "₹1 லட்சம் நஷ்டம்!"). Never scam, fraud or மோசடி in a title that names a company or person.
   * **Count with code, never by eye:**

```python
for t in ["title 1", "title 2", "title 3"]:
    n = lambda s: len(s.encode("utf-16-le")) // 2
    left = t.split("|")[0].strip()
    ok = n(t) <= 95 and t.count("|") <= 1 and ("|" not in t or n(left) <= 50)
    print("OK " if ok else "FIX", n(t), "left", n(left), t)
```

**2. Description** in one copy block, Tamil sentences with English keywords inside: first 2 lines with the hook and the main search words (they show before "more"), a 1 to 2 line summary, 4 to 5 ✅ points, one easy comment question, a subscribe line, **"Sources:"** with the links from the check box, 6 to 9 English hashtags (the 3 most relevant first).

   * **Never put chapters, timestamps or minutes in it**, also no guessed ones and no empty place for them: there is no video or audio yet. `vishayam-long-form-videos` adds the real chapters and the disclaimer text after the video is made. Say this in one line below the block.

**3. Thumbnail prompts:** **2 copy-ready prompts** for ChatGPT or Gemini, each in its own code block in chat (never a file), with **PROMPT 1 (best pick)** and **PROMPT 2** as normal text above the blocks. They are two different big ideas for the same promise: another subject, place and words, not the same picture in other colours. Under each one line: why people click it. This skill makes no image itself. Every prompt is complete by itself: camera, main subject, helper, a person if there is one (age, clothes, face, body, hands), colours and light, exact text in quotes with "Spell the text exactly like this", background, and the "No ..." line. "Another one" -> a subject and place not used yet in this chat. When he sends the finished picture, say honestly what works and what does not, and give one edit prompt that keeps the good parts. If a word comes out wrong, he can ask for the same picture without text. Never promise views or a click rate.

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

## Checklist

* **Saved fixed topic/benchmark lists available in Modes 1 & 2**; fresh live web search triggered when the user asks for fresh topics or picks Mode 5.

* **If remaking a YouTube link (A3):** applied the remake blend—kept the reference's winning flow and best style tricks, made the twists stronger, cut weak/wrong parts, added at least 3 new things inside that flow, compared line by line with the transcript, and merged into our channel format in our own words.

* All data researched with current month/year; **B1a post-generation check & fix pass completed** (all numbers, math, and rules verified and fixed directly inside the final script).

* **Hypothetical characters clearly labeled** (*"உதாரணத்துக்கு Priya-ன்னு வச்சுக்குவோம்..."* / *"for example, imagine Priya"*) unless it is a verified, sourced true story.

* **New opening picked:** B3b table met (promise line, one number by 0:10, first small answer by 0:20, same scene until 1:00, welcome block between 1:30 and 1:50 at the end of a small point, the lines before and after it fit together without it), 5 openings written and scored, only the best sent. **Old opening picked:** the next points.

* **Title and thumbnail decided before the script (B1c)** and shown in the check box; the first line pays into them.

* **0:00 to 0:25 hook only (~50–55 words):** tease only the 2 strongest points; zero greeting or subscribe ask; **strongest 0:00–0:10 hook** with immediate shock/contrast + high-stakes pocket hit/twist; **single best hook only inside the script (no extra hook options)**.

* **0:25 to 1:30 story start:** first useful point by 0:45 (~40–45 words), then the story keeps moving.

* **Around 1:30 welcome & subscribe:** the **WELCOME LINE of the chosen channel** (asked first, never guessed; no other channel name anywhere) with one short subscribe ask, then continue the story.

* **If the hook is too long, cut words. Do not speed up the voice.**

* **Political Video Disclaimer added immediately before the welcome line, after the story start** (3 exact Tamil lines) if the topic is political; **Company Safety respected** (facts with proof only, never call a named company `"scam"` or `"cheating"`).

* **Voice style prompt (B12):** natural like a real human and a good speaker, plain, about 90 to 130 words, 3 or 4 small changes, nothing over-acted or robotic.

* Opening calibrated for **`Puck` TTS at natural speed (~2.2 words/sec)** without speeding up the voice.

* **Story engine (B2c):** card filled; the chain passes the swap test; biggest twist in the middle; big answer complete at about 80%; every fact of the list and every need of the viewer is in; no lecture line, no repeat, no filler, no irritating line; the check code of B11d shows no FIX.

* **At most 6 questions in the whole video**, never close together, only one real one to the audience.

* **Politics (B2d):** starts with a person, told as an investigation, both sides with their strongest point, only VERIFIED proof, no side taken.

* **Respect:** வாங்க / போங்க to the viewer and to grown-up people in the story.

* **Human Psychology (B7c) applied:** open loops, loss aversion, pattern interrupts every ~40–45 s, identity mirroring, and tension → relief → reward pacing.

* **No spoken "பகுதி" / "Part" labels (B4).** Every section opens with a cliffhanger bridge line, never the same type twice in a row.

* **Investigative & Case-Study Upgrades (B7d, content-based):** applied escalating stakes (*Why → Backlash → Money → Hidden Power → Big Future*), 1-line perspective flips on big twists, and stacked dated proofs where the topic fits.

* **Lines that are easy to show (B8):** most lines have a person or thing, an action, and a place; calculations use one number per line and only the numbers that matter; the first 10 seconds have two clear picture ideas; made-up people are introduced as examples; lines stay natural to speak without forcing a person or place where it does not fit.

* First small answer by about 25%, small answers all the way; examples only where an idea is hard; no takeaway after each section.

* One main story/example set carried through; one myth vs fact; viewer doubt answered; useful bonus.

* **NO audience questions or comment asks mid-video.** Exactly one comment question/poll at the very end (binary/tribal choice or numbered poll in New Viral Way).

* Light ending: the first scene closes, bonus, single comment question, moral, and one tight **like, subscribe, and share if useful** ask (**NO next-video tease**).

* **Syllables counted with code (B2a):** about 4,000–4,600 at natural speed, hook about 140 by 0:25, welcome at about 1:30 (new opening: 1:30 to 1:50); predicted time reported; **timing list read first and its last fixes followed (B2b)**.

* Word count 1,450–1,950, no sentence over 25 words, one sentence per line.

* **Ideas list (A5):** the finished script is saved as Done on GitHub; "saved" is said only after the upload is confirmed.

* Plain TTS text: no symbols, brackets or emojis; numbers and short forms written as spoken.

* **Natural Tamil flavor (B9):** 5–6 natural spoken Tamil sayings or playful phrases, spread out, understood in every district, without cluttering TTS clarity.

* **Viewer gets rest (B7e):** never more than 2 calculations back to back; the example person's story closes with a clear result; 2-3 light smiles that fit, none forced.

* Simple English words written in **English letters** in most sentences (~10–15%, key idea of the line), no heavy words, no full English sentences.

* Every number has a latest source and both sides are covered.

* **Clear answer, no advice (B11a):** one direct winner or answer with numbers in each case, no order to buy, invest or borrow, no "you decide" dodge.

* **Original angle (B1b)** found, used and paid off.

* **"Our view" (B11b):** 2 lines, right after a surprise, safe, not a lecture, no invented experience, shown again after the script.

* **2-3 sources spoken naturally (B11c)** and the source list with links delivered.

* **Safety and boredom check (B11d)** done line by line.

* **Title, description, thumbnail prompt (Section E):** sent only after "yes" or when asked; titles counted with code (95 at most); **no chapters or times in the description**; 2 thumbnail prompts, each with one big idea and 2 or 3 words, taken from this script, nothing the script does not answer; name or main topic first in the title; title and thumbnail do not repeat each other.

* **Streamlined Output (Section C):** Delivered **ONLY** (1) Voice & Presenter Recommendation (`Puck` + **`M3`** default + 3 Male / 3 Female alternatives + verdict), (2) Natural TTS Style Prompt, (3) Final Verified Script in **copy-text format ONLY (no downloadable `.txt` file)**, and (4) the short check box ("our view", original angle, source list). Then the one yes / no question of Section E. Extras (beat sheet, fact-check table, remake summary) held back until requested. Paired video skill referenced as **`vishayam-long-form-videos`**.