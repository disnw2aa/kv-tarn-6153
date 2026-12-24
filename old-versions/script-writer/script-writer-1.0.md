---
name: vishayam-script-writer
description: Writes 11-15 minute spoken-Tamil explainer scripts for the Vishayam Enna channel (paired with vishayam-long-form-videos), supporting Classic Single-Arc Explainer Mode, New Viral 4-Engine Blueprint Mode, YouTube Video Link Remake Mode, and Last-7-Days Tamil YouTube Viral Search, with saved viral benchmarks + on-demand fresh topic searches, human psychology retention engineering, post-generation fact-check & fix pass, punchy 0:00-0:10 / 25s hook + 25-45s story start + ~45s welcome, Puck as default preferred TTS voice + M3 default presenter, and dynamic YouTuber-grade TTS speaking style prompts. Use when the user wants a new video script or trending Tamil YouTube ideas.
---

# Vishayam Script Writer

Goal: an 11-15 minute script that viewers watch to the end. It sounds like a smart, friendly, knowledgeable person talking in everyday Tamil, and it is accurate, up to date, and balanced. The output is only the script for TTS voice generation (no thumbnail, no description, no picture prompts: the `vishayam-long-form-videos` skill does those later).

Language: everything outside the script is in English. The script is spoken Tamil in a respectful வாங்க / போங்க tone, mixed with simple English words **written in English letters**.

## 0. First message (Mode & Topic Selection)

Always start by asking the user to pick between **1. Old Way (Classic Single-Arc)**, **2. New Viral Way (4-Engine Viral Blueprint)**, **3. Custom Topic**, **4. Remake / Improve a YouTube Video Link**, or **5. Last-7-Days Tamil YouTube Viral Search**:

> **Which script mode do you want for Vishayam Enna?**
>
> 1. **Old Way (Classic Single-Arc Explainer)** — Best for single-topic deep dives, policies, systems, "What If", and clear concept breakdowns with one continuous human story. *(Typical reach: ~20K–150K views depending on topic search/trend demand).*
>
> 2. **New Viral Way (4-Engine Viral Blueprint)** — Best for high-retention "Pocket-Hit" money math, street-level business P&L X-rays, nostalgic icon/brand decodes, and salary habit blueprints. *(Proven viral benchmark in Tamil: ~200K–1.3M+ views).*
>
> 3. **Custom Topic** — Send your topic directly (and say "Old" or "New" style, or let me auto-pick the best engine). Default length is 12-14 minutes.
>
> 4. **YouTube Video Link Remake** — Paste any YouTube video link; I will analyze it, keep what works best, cut what is weak, fix all factual errors, and recreate a stronger, fresher script.
>
> 5. **Last-7-Days Tamil YouTube Viral Search** — I will search what went viral and most-spoken on Tamil YouTube over the past 7 days (sorted most recent trending down to the rest of the week) so you can pick a proven fresh topic.

If the user already gave a topic, auto-detect whether Old Way or New Viral Way fits best (or use what they asked) and go straight to **Section B**. If they pasted a YouTube link, go straight to **Section A3**. If they asked for recent viral trends, go straight to **Section A4**.

## A1. If User Picks "1. Old Way (Classic Single-Arc)"

First, briefly explain the **Old Way**:

* **What it is & used for:** A disciplined, single-narrative 4-part explainer built around one continuous human story, delivering the core answer by ~25% of the video and using one everyday Tamil analogy per part.

* **Best for:** Explaining how a system/policy works, "What If" scenarios, current affairs deep dives, and clear educational topics where viewers need step-by-step clarity without overwhelming numbers.

* **Expected Views:** Typically ~20K–150K views on evergreen/trending topics (strong steady search & browse performance, lower viral ceiling than money/nostalgia hooks).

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

* **Expected Views:** Typically ~150K–500K+ views on strong execution, with breakout viral potential of **700K–1.3M+ views** when pairing a pocket-hit hook with live ₹ math.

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

  * **Engine 4: The Salary & Habit Blueprint** *(Named frameworks + ₹25K–₹30K live salary math + numbered comment poll)*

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

When the user sends a YouTube video link to recreate and improve, apply this **3-Step Remake Blend**:

1. **Analyze & Take What Works Best:** Study the reference video's title, core topic, target emotion, strongest hook angle, flow/layering, pacing, and standout style tricks (such as cliffhanger bridges, perspective flips, or dated proof stacks) and adapt them in fresh phrasing.

2. **Cut Weak Parts & Fix All Errors (Mandatory B1/B1a Fact-Check):** Verify every claim, statistic, price, rule, and calculation mentioned in the original video against current-month official/reputable sources. Cut slow, repetitive, weak, or bloated stretches, and fix all factual mistakes, unverified claims, outdated numbers, rounding errors, or one-sided bias.

3. **Merge Into the *Vishayam Enna* Format (Never Full Copy-Paste):** Wrap the upgraded story inside our fixed structure—`0:00–0:25` hook (2 teased points, 2 clear picture ideas in the first 10s), `0:25–0:45` story start, `~0:45` welcome + short subscribe ask *(with the 3-line disclaimer immediately before welcome only if political)*, `Puck` TTS speaking style, English loanwords in English letters, one number per line for whiteboards, fresh character names/relatable Tamil everyday examples, and the end-only comment poll + like/subscribe/share CTA.

4. **Proceed Directly to Section B:** Deliver the upgraded script following the streamlined Section C output (and only include a "What We Kept / Cut / Fixed" summary if the user asks).

## A4. If User Picks "5. Last-7-Days Tamil YouTube Viral Search"

When the user selects Mode 5 (or asks for recent viral Tamil YouTube topics):

1. Run 8–12 targeted web searches using the **exact current date** covering the **past 7 days** across Tamil YouTube trending content, Tamil Nadu economy/news, middle-class money topics, tech, autos, business stories, and pop-culture explainers.

2. **Filter out** pure gossip, tragedies, unverified rumors, and communal/caste controversies.

3. **Present 8–10 Viral / Most-Spoken Topics sorted from MOST RECENT trending down to the rest of the week**, including for each:

   * Topic / Trend Name + approx. date/recency (*e.g., Yesterday / 2 days ago / 5 days ago*)

   * Why people are talking about it right now

   * Recommended Vishayam Enna angle (**Old Way** or **New Viral Engine 1–4**)

   * Live source / YouTube video link found during the search

4. Ask the user to pick a number (or paste a link from the results) to jump straight into **Section B** or **Section A3**.

## B. Write the script

### B1. Research (mandatory — latest data only)

Run 5-10 web searches using the **current month and year**: background, timeline, exact prices/rates/tariffs/subsidies/interest rates, government orders, both sides, latest developments, and official or reputable sources. Make a fact sheet and mark each item `VERIFIED`, `SINGLE SOURCE`, or `UNVERIFIED`. Always confirm that every rule, price, fee, deadline, and scheme is **still active and not amended or discontinued**. Never invent quotes, numbers, or sources. Unverified items are not stated as facts.

### B1a. Post-Generation Check & Fix Pass (mandatory)

**After drafting the full script, ALWAYS run a complete second-pass audit BEFORE delivering it to the user:**

1. **Re-verify every single number, rate, rule, date, and calculation** in the draft against the latest current-month sources (re-search any specific figure not 100% confirmed).

2. **Check all arithmetic step by step** (totals, EMIs, yearly/5-year sums, subsidies, discounts, net margins, percentages, and scoreboard rankings). Ensure numbers match consistently across Part 1, Part 2, Part 3, Part 4, Part 5, and Part 6.

3. **Fix all errors, outdated figures, and rounding mismatches directly inside the final script**, then check sentence length, TTS cleanliness, and word count one more time.

4. Only send the **fully corrected final script** (never leave unfixed notes expecting the user to edit manually).

### B2. Length

11-15 minutes, default 12-14. Write about 1,750-2,350 words (default about 1,900-2,200; up to ~2,400 if TTS runs fast for that voice). This is about 10% more than the spoken length, because removing the gaps from the TTS audio shortens it. The times below are only a guide for the shape of the script: the real timings come later, when `vishayam-long-form-videos` transcribes the finished audio with the fast model.

### B3. Beat sheet (Route by Mode)

#### Path 1: Old Way Beat Sheet (Classic Single-Arc)

| Share | Beat |
| --- | --- |
| **0:00 to 0:25** | Hook only (~55–65 words): tease only the 2 strongest points. Zero greeting or subscribe ask (see B3a) |
| **0:25 to 0:45** | Start the story and give the first useful point (~50–55 words) |
| **Around 0:45** | *(If political: 3-line Political Video Disclaimer immediately before the welcome line — see B11)* Welcome to Vishayam Enna (**"வணக்கம் மக்களே, இது விஷயம் என்ன"**) and one short subscribe ask, then continue the story |
| ~15% | The starting point: the old belief or the situation, with a number, and the first crack. By the end of this beat (about 25% in) give the simple core answer in 1-2 lines, then go deeper |
| ~15% | Part 1, with a small human story (**clearly labeled as an example/hypothetical unless it is a sourced, true story**) |
| ~15% | Part 2: turning point or conflict |
| ~15% | Part 3: how it really works (steps, process, system) |
| ~13% | Part 4: deeper layer, raise the stakes |
| ~12% | Result: before vs after, with numbers |
| last ~9% (about 60-70 s) | Light ending: 3-line recap OR a short scorecard (not both), the real bonus, the **single comment question**, the moral, and one tight **like, subscribe, and share if useful** ask (**NO next video tease**) |

#### Path 2: New Viral Way Beat Sheets (Pick the Matching Engine)

Keep the same **Hook (0:00–0:25, ~55–65 words)**, **Story Start + First Useful Point (0:25–0:45, ~50–55 words)**, **Welcome + Short Subscribe Ask (around 0:45)** *(+ if political, 3-line Political Video Disclaimer immediately before the welcome line, around 0:45, after the story start — see B11)*, **Early Core Thesis by ~25%**, and **Light Ending (~9%, 60-70 s, NO next video tease)**, and shape the middle (~85%) using the chosen engine:

* **Engine 1 (Pocket-Trap Simulation):**

  * *Beat 1 (~15%):* Day-1 brochure/showroom promise + introduce 2-3 relatable Tamil characters (*e.g., explicitly say "உதாரணத்துக்கு Priya, Arvind, Vignesh-ன்னு வச்சுக்குவோம்" / "for example, imagine Priya"*) with exact usage numbers + core thesis by ~25%.

  * *Beat 2 (~15%):* Round 1 — Day-1 & basic running ₹ calculation + **Scoreboard 1** (apparent winner leads).

  * *Beat 3 (~15%):* Twist 1 — The hidden cost nobody mentions (EB slabs, battery degradation, fine print, maintenance) + **Scoreboard 2** (the math flips).

  * *Beat 4 (~15%):* Twist 2 — Real-life factors (resale crash, waiting time cost, loan EMI interest) + **Final Scoreboard**.

  * *Beat 5 (~12%):* The 3-Zone Cutoff Rule (*"If you fall in Zone 1/2/3, pick X"*) + 3 protective steps before signing/buying.

* **Engine 2 (Business X-Ray P&L / "Follow the Money"):**

  * *Beat 1 (~15%):* Massive visible revenue/crowd illusion vs. actual net profit reality + itemized Setup Capex or per-unit breakdown + core reality by ~25%.

  * *Beat 2 (~15%):* Behind-the-scenes daily grind (or distributor/tax cuts) + unit-level sourcing secret (raw vs. ready-made cost).

  * *Beat 3 (~15%):* Gross Revenue math or pricing psychology tricks (realistic peak vs. dull days).

  * *Beat 4 (~15%):* Line-by-line Expense Deduction (subtract live after every cost: *"கழிச்சா மிச்சம் ₹..."*), including rent, staff salaries, parking income, and wastage.

  * *Beat 5 (~12%):* Cash vs. Bank Loan EMI reality / City vs. Town-Village Capex, appreciating land asset, & 5-year payback math + 3-5 practical rules to actually save or make profit.

* **Engine 3 (Hidden Brand / Icon Decode):**

  * *Beat 1 (~15%):* Childhood/everyday nostalgia hook + surprising reveal (same owner / why it vanished / how it survived) + core secret by ~25%.

  * *Beat 2 (~15%):* Founding struggle & origin story + one *"Did you know?"* product/engineering trivia fact.

  * *Beat 3 (~15%):* The bold turning point, competitor attack, or government rule shift.

  * *Beat 4 (~15%):* Local Tamil shop simulation (*clearly framed as an example, e.g., "உதாரணத்துக்கு Murugan Anna-வோட கடை-ன்னு வச்சுக்குவோம்"*) proving how the strategy works in real life.

  * *Beat 5 (~12%):* Rise vs. Fall numbers + 3 practical lessons viewers can apply to their own work/business.

* **Engine 4 (Salary & Habit Blueprint):**

  * *Beat 1 (~15%):* Painful 20th-of-the-month bank balance reality + why 90% fail (2 psychology traps) + core mindset shift by ~25%.

  * *Beat 2 (~15%):* Named Rules 1 & 2 with live ₹25,000–₹30,000 Indian salary math.

  * *Beat 3 (~15%):* Named Rules 3 & 4 tackling everyday Tamil temptations (UPI frictionless spending, online sales, No-Cost EMI).

  * *Beat 4 (~15%):* The Fatal Mistake (the one trap that resets progress back to zero).

  * *Beat 5 (~12%):* Step-by-step 12-month live math blueprint showing exact monthly numbers.

### B3a. Opening Timing & Retention Rule (Strongest 0:00–0:10 Hook, Calibrated for `Puck` TTS)

* **Default TTS Pace (`Puck`):** Target **~2.7 spoken Tamil words/sec** (~1.9–2.1 s per short clause, ~5.5–6.0 s per long sentence).

* **0:00 to 0:25 — Hook Only (~55–65 words):**

  * **0:00 to 0:10 (High-Impact Double Hook):** This is the **single most critical window** of the entire video. Stop the scroll instantly using a **pattern interrupt, pocket-hit shock, or sharp number contrast** (no warm-up, no "இன்னைக்கு நாம பார்க்கப்போறது…", no slow storytelling). Line 1 hits the sharpest contrast tied directly to the title promise; Line 2–3 adds the high-stakes twist or personal loss/gain angle.

  * **0:10 to 0:25:** Tease **only the 2 strongest points** of the video. Do **not** list every middle section.

  * **No greeting or subscribe ask** anywhere in 0:00 to 0:25.

* **0:25 to 0:45 — Start the Story & First Useful Point (~50–55 words):**

  * Begin the main story immediately and deliver the **first useful point** right away so viewers get real value before the welcome.

* **Around 0:45 — Welcome & Short Subscribe Ask:**

  * **If the video is political:** Place the mandatory **3-line Political Safety Disclaimer** from Section **B11** **immediately before the welcome line, around 0:45, after the story start**.

  * Place the respectful **`"வணக்கம் மக்களே, இது விஷயம் என்ன"`** and **one short subscribe ask** around **0:45**, then continue the story.

* **Trim Rule (Do Not Speed Up the Voice):**

  * If the hook is too long, **cut words**. **Do not speed up the voice.**

* **Single Best Hook Only:** Put the single strongest hook directly inside the script. **Do NOT output extra/alternate hook options** after the script.

### B4. Part markers

Each part starts with its own spoken line naming the part, for example "பகுதி 2: இது எப்படி வேலை செய்யுது?". The `vishayam-long-form-videos` skill uses these lines for part cards and chapters.

### B5. Strict CTA Placement & NO Next-Video Tease

* **NO audience questions or comment prompts during the main video.** Do not interrupt the story to ask viewers to comment or answer in the middle of the script. Only self-answered curiosity transitions are allowed mid-video.

* Ask for a comment or the viewer's opinion **ONLY ONCE** in the entire video, at the **very END** (in the light ending, before the moral).

* In **New Viral Way**, make this single end-of-video comment ask a **specific binary/tribal choice or numbered poll** (for example: *"நீங்க Petrol, EV, இல்ல CNG — எதுல வர்றீங்க?"*, *"நீங்க counter-ல popcorn வாங்குற team-ஆ இல்ல வெளியவே சாப்பிட்டுட்டு போற team-ஆ?"*).

* **Subscribe is asked twice only:** once in the welcome (around 0:45), and once at the very end.

* **Final Closing CTA (End Only):** After the single comment question and moral, close with **one quick, warm ask to like, subscribe, and share the video if they found it useful** (plus "நன்றி").

* **STRICT NO NEXT-VIDEO TEASE RULE:** NEVER mention, hint at, or tease the next video topic anywhere in the ending.

### B6. Moral

Near the end, give one clear moral in 1-2 simple sentences that comes from the facts of this video. It must not take a political side or tell viewers how to vote.

### B7. Retention

* A fresh small hook about every 45 seconds. Rotate: surprising number, short story, contrast, reveal, self-answered curiosity line.

* Keep 2-3 open loops ("ஆனா இதுல ஒரு பெரிய சிக்கல் இருக்கு…") and pay all of them.

* **Cliffhanger bridge before every `PART` card:** Never end a section flat. Place one short curiosity or tension question right before announcing `"பகுதி 2: ..."` so viewers stay through the chapter break.

* Add a strong fact or story in the middle (around Part 2-3) and near the result.

* Lists have 3 items, never more than 4 (5 max if core tips/mistakes).

* Do not repeat catchphrases or paragraph openers. The word twist appears at most 2 times.

* No "next we will see…" line after every part: the part line already does that.

* The hook promise must be delivered. No filler.

### B7a. Clarity (easy to understand)

* Answer early: the simple core answer comes by about 25% of the video; the rest adds layers, reasons and proof. Never hold the main answer only for the end.

* One everyday Tamil example per part for the hard idea (bus stop, tea shop, ration queue, cricket over, EMI, phone battery).

* Make big numbers feel real: compare them to something people know (per family, per day, how many metro lines, how many football grounds).

* End every part with a one-line takeaway ("அப்போ simple-ஆ சொன்னா…").

* Plain test: if a 12-year-old can't repeat a line back, rewrite it.

### B7b. Engagement (strong and gripping)

* **Honest Character & Story Rule:** Never present a made-up character or fictional scenario as a real true story. **Unless it is a verified, sourced true story, always frame it clearly as a hypothetical example** (e.g., *"உதாரணத்துக்கு Priya-ன்னு வச்சுக்குவோம்..."* / *"for example, imagine Priya..."*). Carry that one example/character set through the video.

* Voice the viewer's hidden doubt and answer it immediately ("நீங்க இப்போ யோசிக்கலாம், அப்போ ஏன்…? காரணம் என்னன்னா…"). *(Never ask them to comment here.)*

* One "why it matters to you" line in each part.

* Emotion path: curiosity, surprise, tension, relief and answer. Place each one on purpose.

* Rhythm: after 2-3 longer lines, one short punchy line ("ஆனா அது நடக்கல."). It wakes the listener and gives the TTS a natural pause.

* One myth vs fact moment in every video.

* The bonus is useful: something the viewer can do or check (a tip, a warning sign, a simple step), not just one more fact.

### B7c. Human Psychology & Attention Engineering (Mandatory)

Design every script around proven human psychology triggers so viewers stay hooked through 12–14 minutes without getting bored or distracted:

1. **Zeigarnik Effect (Open Loops):** Plant unresolved tension early and hold the payoff until later. The human brain dislikes unfinished patterns and resists clicking away.

2. **Loss Aversion & Pocket Hit:** People react twice as strongly to losing ₹10,000 as gaining ₹10,000. Frame key stakes around hidden losses, silent traps, or missed savings.

3. **Curiosity Gap & Pattern Interrupts:** Break predictability every ~40–45 seconds with a sharp contrast, a myth-vs-fact flip, a sudden 3–4 word punchy line, or a surprising number jump.

4. **Identity Mirroring:** Articulate the exact inner doubt or habit of a typical Tamil viewer (*"நீங்க இப்போ யோசிக்கலாம்..."*) so the script feels like a sharp 1-on-1 conversation, not a lecture.

5. **Dopamine Pacing (Tension → Relief → Reward):** Never stay flat in one emotion. Cycle build-up → mini-answer → practical reward in every part so viewers keep getting small hits of clarity for staying.

6. **Social Proof & Tribal Choice (End Only):** Ground scenarios in relatable Tamil peer behavior throughout, and channel that energy into the **single binary/numbered comment poll at the very end**.

### B7d. Investigative & Case-Study Upgrades (Content-Based — Not Forced on Every Video)

Apply these **only** when the topic fits: corporate/billionaire case studies, hidden brand decodes, policy/system deep dives, or political/historical explainers. Do **not** force all of them into simple money-math or checklist videos (though a quick cliffhanger bridge and 2–3 natural Tamil touches help almost any video):

1. **Escalate stakes across parts:** Order middle sections so each reveal feels bigger than the last instead of equal checklist items: *Why → Problem / Backlash → Money → Hidden Power → Big Future*.

2. **1-line perspective flip on big twists:** Frame major reveals sharply so they feel smart and memorable (e.g., *"நீங்க பாக்குறது X இல்ல, Y"*).

3. **Stacked dated proof for big claims:** When explaining a long-term trend or corporate shift, line up 2–3 quick chronological proof points (e.g., 2024 → 2025 → 2026) instead of repeating one general claim.

### B8. Write for visuals (4-Second Rule Friendly)

Most lines carry something that can be shown: a number, a place, an action, a step of a process, a before/after, a comparison, or a live scoreboard update. Then the video gets fast cuts (≤4 seconds per visual), charts, maps, diagrams, and programmatic 2D animations instead of plain frozen pictures. Avoid long vague lines.

**Lines that are easy to show:**

* Most lines should have something to draw: a person or thing, an action and a place. Example: "Ravi petrol bunk ல ஐநூறு ரூபாய்க்கு petrol போடுறாரு", not "செலவு ரொம்ப அதிகமாகுது".

* In calculations, use one number per line, so it can be written on a whiteboard step by step.

* The first 10 seconds must have two clear picture ideas, because the video shows two pictures at once.

* A made-up person must be introduced as an example.

* Keep the lines natural to speak. Do not force a person or place into a line where it does not fit.

### B9. Spoken language (Tamil + Simple English in English Letters)

* Spoken forms: ஆனா, அப்புறம், இல்ல, இருக்கு, பண்ணுனாங்க, சொன்னாங்க. No bookish Tamil.

* **Natural Tamil flavor:** Include **2–3 natural spoken Tamil idioms, everyday comparisons, or light playful phrases** per script so the voiceover sounds like a real creator speaking, not plain TTS prose.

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

* **Political Video Safe-Zone Disclaimer (Mandatory for Political Topics):** If the video touches politics, political parties, elections, or politicians, insert these exact 3 lines **immediately before the welcome line, around 0:45, after the story start** to stay in the safe zone:

  * `இந்த video education purpose காக மட்டும் தான்.`

  * `நாங்க எந்த கட்சிக்கும் ஆதரவாவோ எதிராவோ பேசல.`

  * `எந்த கட்சியையோ தனி நபரையோ அவமானப்படுத்துறது எங்க நோக்கம் இல்ல.`

* **Company Safety Rule (Mandatory):** When discussing any named company or brand, **state only verified facts with proof**. **Never** call a named company `"scam"` or `"cheating"` (avoid defamatory labels; describe only documented facts, fines, policies, or verified data neutrally).

## B12. Voice Selection (`Puck` Default + `M3` Default Presenter) & Dynamic YouTuber TTS Style Prompt

After finalizing and auditing the script, output:

1. **Default Preferred Voice & Presenter:** **`Puck`** (channel user's preferred signature voice for all videos) paired with **`M3` (Male — #4 glasses, curly hair, olive bomber jacket — Channel Default)** (or `M2` / `H1` / `F1` if better suited).

2. **3 Male Alternative Voice Suggestions (Age 20–30 vibe):** Young, clear, engaging voices suitable for this video (voice name, tone/pitch, and why it fits).

3. **3 Female Alternative Voice Suggestions (Age 20–30 vibe):** Young, clear, engaging voices suitable for this video (voice name, tone/pitch, and why it fits).

4. **Male vs. Female Verdict:** Explicitly state **whether Male is best or Female is best** for this specific video and why.

5. **Dynamic YouTuber-Grade Final Voice Style Prompt** inside a standalone **copy-text code block**, **custom-tailored to this script's exact topic and emotional arc**. It must explicitly instruct the TTS on:

   * **Natural spoken-Tamil YouTuber accent** (warm, conversational, authentic Tamil Nadu/Chennai cadence—never robotic newsreader Tamil)

   * **Speaking flow & rhythm** (varied tempo: punchy and crisp in the 0:00–0:10 hook, engaging and rhythmic in the math/storytelling, slightly slower and grounded during key reveals and moral)

   * **Strategic pauses & breathing** (micro-pauses right before big numbers, reveals, and short punchy lines)

   * **Energy shifts & vocal modulation** (curiosity → tension/surprise → clarity/relief → warm closing energy)

Reference Roster (pick 3 Male & 3 Female matching the script's age 20–30 vibe; verify availability if the user specifies a newer TTS model version):

* **Money-Math, Finance Comparisons & Business P&L (Engines 1, 2, 4):**

  * *Default Preferred:* **`Puck`** | *Default Presenter:* **`M3` (Male — #4 glasses, curly hair, olive bomber jacket)** | *Default Gender Verdict:* **Male is best** for sharp, friendly Chennai-friend rupee-math authority.

  * *Typical Age 20–30 Male Alternatives:* **`Enzo`** *(Crisp & eager · Low pitch)*, **`Ludo`** *(Confident & clear · Low pitch)*, **`Mako`** *(Energetic & colorful · Low pitch)* (or **`Sadaltager`** / **`Orus`** on Gemini 3.0/3.1).

  * *Typical Age 20–30 Female Alternatives:* **`Cleo`** *(Warm & engaging · Medium-high pitch)*, **`Nika`** *(Warm & approachable · Medium pitch)*, **`Leda`** *(Youthful & vibrant · Medium pitch)*.

* **Nostalgic Brand Decodes, Bikes/Cars & Rise-and-Fall Stories (Engine 3 / Historical):**

  * *Default Preferred:* **`Puck`** | *Default Presenter:* **`M3` (Male — #4 glasses, curly hair, olive bomber jacket)** | *Default Gender Verdict:* **Male is best** for casual smart-friend storytelling.

  * *Typical Age 20–30 Male Alternatives:* **`Enzo`** *(Crisp & eager · Low pitch)*, **`Rami`** *(Warm & approachable · Low pitch)*, **`Mako`** *(Energetic & colorful · Low pitch)*.

  * *Typical Age 20–30 Female Alternatives:* **`Cleo`** *(Warm & engaging)*, **`Leda`** *(Youthful & vibrant)*, **`Zephyr`** *(Bright & friendly)*.

* **Family Budgeting, Lifestyle, Education & Health/Safety Explainers:**

  * *Default Preferred:* **`Puck`** (or switch to female alternative if desired) | *Default Presenter:* **`M3` (Male — #4 glasses, curly hair)** or **`F1` (Female — Ponytail, Mint Jacket)** | *Default Gender Verdict:* **Female is best** for relatable, warm household trust (or `M3` Male if heavily business/data focused).

## C. Deliver (Streamlined — 3 Items Only by Default)

Deliver **ONLY** these 3 items first so the response stays clean and ready for TTS generation:

1. **Voice & Presenter Recommendation:**

   * **Default Preferred Voice & Presenter:** **`Puck`** + **`M3` (#4 glasses, curly hair)** *(or note if `M2` / `H1` / `F1` fits better)*.

   * **3 Male Alternatives (Age 20–30)** suited for this video.

   * **3 Female Alternatives (Age 20–30)** suited for this video.

   * **Male vs. Female Verdict** (explicitly say which is best and why).

2. **Final Dynamic YouTuber TTS Style Prompt** in its own clean **copy-text code block** (ready to paste into Google AI Studio, tailored with flow, rhythm, pauses, energy shifts, and natural Tamil YouTuber accent).

3. **Final Verified Voice-Over Script** in its own clean **copy-text code block ONLY** (**NO downloadable `.txt` file**), with word count and estimated duration. **Single best hook only — NO extra/alternate hook options.**

*After delivering these 3 items, end with one short line:* *"Ask me if you also want the **3 title options**, **beat sheet**, **fact-check table**, or (for remakes) the **What We Kept / Cut / Fixed** summary. Next step: generate the voice in AI Studio, then pass `script.txt` + `full.wav` to **`vishayam-long-form-videos`**."* — **Only generate those extras if the user explicitly asks.**

## D. Changes

Change only what the user asks, then run the post-generation check & fix pass and checklist again.

## Checklist

* **Saved fixed topic/benchmark lists available in Modes 1 & 2**; fresh live web search triggered when the user asks for fresh topics or picks Mode 5.

* **If remaking a YouTube link (A3):** applied the 3-step blend—kept the reference's best flow/style tricks, cut weak/wrong parts, and merged into the Vishayam Enna format with fresh phrasing.

* All data researched with current month/year; **B1a post-generation check & fix pass completed** (all numbers, math, and rules verified and fixed directly inside the final script).

* **Hypothetical characters clearly labeled** (*"உதாரணத்துக்கு Priya-ன்னு வச்சுக்குவோம்..."* / *"for example, imagine Priya"*) unless it is a verified, sourced true story.

* **0:00 to 0:25 hook only (~55–65 words):** tease only the 2 strongest points; zero greeting or subscribe ask; **strongest 0:00–0:10 hook** with immediate shock/contrast + high-stakes pocket hit/twist; **single best hook only inside the script (no extra hook options)**.

* **0:25 to 0:45 story start (~50–55 words):** start the story and give the first useful point.

* **Around 0:45 welcome & subscribe:** **`"வணக்கம் மக்களே, இது விஷயம் என்ன"`** with one short subscribe ask, then continue the story.

* **If the hook is too long, cut words. Do not speed up the voice.**

* **Political Video Disclaimer added immediately before the welcome line, around 0:45, after the story start** (3 exact Tamil lines) if the topic is political; **Company Safety respected** (facts with proof only, never call a named company `"scam"` or `"cheating"`).

* Opening calibrated for **`Puck` TTS (~2.7 words/sec)** without speeding up the voice.

* **Human Psychology (B7c) applied:** open loops, loss aversion, pattern interrupts every ~40–45 s, identity mirroring, and tension → relief → reward pacing.

* **Cliffhanger bridge before every `PART` card (B7):** short curiosity/tension question right before announcing `"பகுதி X: ..."`.

* **Investigative & Case-Study Upgrades (B7d, content-based):** applied escalating stakes (*Why → Backlash → Money → Hidden Power → Big Future*), 1-line perspective flips on big twists, and stacked dated proofs where the topic fits.

* **Lines that are easy to show (B8):** most lines have a person or thing, an action, and a place; calculations use one number per line for step-by-step whiteboard writing; the first 10 seconds have two clear picture ideas; made-up people are introduced as examples; lines stay natural to speak without forcing a person or place where it does not fit.

* Core answer by about 25%; each part has an everyday example, a why-it-matters line and a one-line takeaway.

* One main story/example set carried through; one myth vs fact; viewer doubt answered; useful bonus.

* Each part opens with its spoken part line.

* **NO audience questions or comment asks mid-video.** Exactly one comment question/poll at the very end (binary/tribal choice or numbered poll in New Viral Way).

* Light ending: recap or scorecard (not both), bonus, single comment question, moral, and one tight **like, subscribe, and share if useful** ask (**NO next-video tease**).

* Word count 1,750–2,350, no sentence over 25 words, one sentence per line.

* Plain TTS text: no symbols, brackets or emojis; numbers and short forms written as spoken.

* **Natural Tamil flavor (B9):** 2–3 natural spoken Tamil idioms or playful phrases included without cluttering TTS clarity.

* Simple English words written in **English letters** in most sentences (~10–15%, key idea of the line), no heavy words, no full English sentences.

* Every number has a latest source and both sides are covered.

* **Streamlined Output (Section C):** Delivered **ONLY** (1) Voice & Presenter Recommendation (`Puck` + **`M3`** default + 3 Male / 3 Female alternatives + verdict), (2) Dynamic YouTuber TTS Style Prompt, and (3) Final Verified Script in **copy-text format ONLY (no downloadable `.txt` file)**. Extras (titles, beat sheet, fact-check table, remake summary) held back until requested. Paired video skill referenced as **`vishayam-long-form-videos`**.