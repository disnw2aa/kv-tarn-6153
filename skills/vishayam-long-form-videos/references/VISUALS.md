# Visuals: how to build every scene type
Read before writing the scene plan. The shares per scene type are in SKILL.md (SCENE MIX).

## LAKH / CRORE RULE: 2D ANIMATION SCENES ONLY
- **In 2D animation scenes** (kit2d clips, `clip3d`, `story2d` painters, and the old `info2` scenes): any rupee amount of 1 lakh or more is written with its name: ₹6,32,000 -> **₹6.32 lakh**, ₹12,50,000 -> **₹12.5 lakh**, ₹1,25,00,000 -> **₹1.25 crore**. Below 1 lakh keep Indian commas (₹45,000). At most 2 decimals, trailing zeros dropped (₹2.5 lakh). Code: `info2.rs_name(n)`; `rs_name(n, exact=True)` gives full digits. Why: short text fits inside the small labels of an animation.
- **In infographics and on whiteboards**: do NOT shorten. Show the **full number in detail with Indian commas**, even above 1 lakh (₹6,32,000, ₹1,25,00,000); `info2.rs(n)` does this. Never write a dot as the separator (not ₹6.32.000).
- Inside any one box or scene keep one style for the same number. The on-screen amount must match the spoken amount.

## INFOGRAPHICS (user rule 2026-12-27: advanced only, the script decides)
**No basic graphics.** Plain bars, pie or donut, line chart, timeline, checklist, number card, VS cards, boxes with arrows, scoreboard and table panels are gone; `plan.py` stops on them. Every infographic is a real thing or place that a viewer in Tamil Nadu knows, it moves, it tells the point by what happens to it, and it has a clear ending (something opens, falls, wins, breaks, runs out).

**For every infographic line, in this order:**
1. **Read the line**: what is the message, what is counted, what feeling (loss, trap, win, risk)? One message per infographic.
2. **Search the collection**: `python tools/infographic.py list loan years` (words from the line, in English). Take a design only when its thing says the same as the line: 20 years of EMI = `hourglass`, a "free" offer = `hook`. Choose by meaning, never by turn and never because it is ready.
3. **Nothing says the same: draw a fresh one from the words of the line.** Write 3 ideas (which object, what happens to it, how it ends) and take the most surprising one that is still understood in 2 seconds with the sound off: "petrol price eats the salary" = a fuel nozzle sucking notes out of a wallet. Never force an old design and never fall back to a basic one.
4. **Limits for the whole video, both sections together**: the same design at most 2 times, never back to back, the second time with the data of its own line. `plan.py info` checks it.
5. **Save every fresh design** to the collection by yourself, see COLLECTIONS.

**The bar for every design, old or fresh** (redo it if one is missing):
- a full scene: background with depth (at least 3 layers), light, shadow, its own colours and mood; never an object on an empty dark page
- the thing itself carries the number: what moves, fills, breaks or wins changes with the amount
- a start, a build on each spoken word, and one strong ending moment; something small keeps moving
- every number readable at once in the box beside the presenter; nothing touches or covers another thing; correct physics (gates open upwards, wheels turn forwards)

**Collection now** (`list` shows it with the data; new ones are added all the time):

| design | the line is about |
|---|---|
| `vault` | one very big number |
| `road` | a story year by year |
| `race` | who wins, with a twist that changes the order |
| `dosa` | shares of one amount, where the money goes |
| `speedo` | safe, careful or trap: 3 zones and a result |
| `coaster` | a price or value going up and down over years |
| `machine` | how a price builds up step by step, a process |
| `domino` | one mistake that causes the next |
| `tree` | savings or money growing slowly, then fast |
| `bus` | X out of N people |
| `hook` | an offer that hides costs, a trap |
| `jenga` | risk: safety taken away piece by piece |
| `hourglass` | what a loan costs over the years |
| `gates` | ready or not: conditions to pass |
| `juice` | one income minus many expenses, what is left |
| `bill` | where the money went, hidden charges in a bill |
| `scale` | A or B, which one is heavier |
| `note` | who takes a part of one price |
| `pot` | income leaks away |
| `iceberg` | the price you see and the hidden cost |
| `towers` | growth over years, ranking of amounts |
| `phone` | salary day, EMI, daily spending |
| `snakes` | good and bad decisions, a business story (sparingly) |

**Build**
1. One JSON per scene, named after the content (`rent_leak.json`), in the project folder. `python tools/infographic.py example hourglass` prints a model.
2. Real numbers from the script only, never invented. `"example": true` puts EXAMPLE NUMBERS on it, an estimate is labelled ESTIMATE. Totals, balances and the rest are calculated by the tool. Labels of 1 to 3 short words (English, or the Tamil mix with `TEXT=mix`), no company or bank names or logos.
3. `"at"`: the spoken second of every item minus the scene start; `"total_at"` for the total; `"dur"`: the scene length. The scene needs at least 1.2 s after the total (`jenga` and `race` 2 s). Read the data column for designs with their own order of `at`.
4. A fresh design: `<spec>.js` beside the JSON: `Object.assign(S,{wallet:{cam:[x,y,w,h],beat:[1,.8],draw(t){...}}});`, its data in `D`, `cam` = the part shown in the box, `beat` = first item and step when there is no `at`. Use the helpers at the top of `infographics.js` (`T` text that fits, `RR`, `poly`, `coin`, `tag`, `roll`, `burst`, `glow`, `vig`, `key`, `IO`, `B`; `SET.shop / hall / desk / kitchen / city / bus / floor` are finished places to stand in front of, but a new place fits a new design better) and read one or two designs there first. Keep the top 180 px free for the heading.
5. `python tools/infographic.py stills x.json`, LOOK at both columns (full screen and box), then `render x.json` and `INFO = {i: ('clip3d', 'L1', dict(name='obj_x'))}`. The heading comes from `HD`. The engine adds soft ticks and one hit.
6. They count as infographics, not as 2D animation. They look best full screen without the presenter; with him they are shown in the box.
- The small gap widgets beside a picture (countdown, falling, shield, date, cost-down) stay as they are; they are no infographics. Places: see MAPS.

## COLLECTIONS ON GITHUB (user rule 2026-12-27, always without asking)
Every fresh infographic and every fresh 2D scene of a video is saved, so the next videos can choose from more. Do it before delivering each section (`add_repo` with access `push` first):
- `python tools/collection.py info x.json "what it is for" "its data"` and `python tools/collection.py 2d scene.js "what the line is about"`. Give them a COPY with English sample words and example numbers, also when the video used the Tamil mix (the tool refuses Tamil). The tool shows the words inside; read them, then run it again with `--ok`.
- `python tools/collection.py save "what is new"`. Say it is saved only when it prints "uploaded to GitHub".
- The repo is public: never a line of his script, his voice, a real person's or company's name, or the real numbers of an unpublished video.
- `infographics/infographics.js` holds all designs in one file, `2d-scenes/` one file per scene; `LIST.md` in each says what every one is for. A saved one is never overwritten; an improved version gets a new name.

## WHITEBOARD INFOGRAPHICS
**Only where the line needs one, never to fill a share (user rule 2026-12-27).** At most 30% of the infographic time of the video; 0% is fine. A line needs one when a calculation is worked out step by step and the steps themselves are the point, or when he explains like a teacher. In every other case a design of the collection is stronger. The same board drawing at most 2 times, never two boards back to back. Boards count as infographics, never as 2D animation.
- Boards: white, green, black. Change board and text colours from scene to scene; never the same board twice in a row.
- Numbers, words and small drawings write themselves (marker tip only, **no hand**). Each number starts on the spoken word (`at` = CTC time minus scene start).
- Add drawings that match the line: stall, teaglass, milkcan, cup, cylinder, house, moneybag, coins. For other things add a new shape in `icon()`.
- Full numbers with Indian commas, short words in the chosen way (English or Tamil mix), text size 80 or more (100 with the Tamil mix, so at most 4 or 5 rows), nothing overlapping (the tool stops with an error). Put `"note":"EXAMPLE NUMBERS"` only when the numbers are not from the script.
- Sound is soft and different per board (kalimba, marimba, vibraphone).
1. Write one JSON per board (model: `samples/whiteboard_example.json`), name it `wb_...`.
2. `python tools/whiteboard.py render board.json ...` then in `plan.py`: `INFO = {i: ('clip3d', 'L1', dict(name='wb_costs'))}`.
3. After `sfx.py`: `python tools/whiteboard.py mix final_audio.wav final_audio_wb.wav board.json@SCENE_START ...` and use `final_audio_wb.wav` for muxing (before finish.py).
4. Look at a still of every board before rendering. The panel is smaller than full screen, so keep each board to 5 or 6 rows at most.

## DIAGRAMS (use often, wherever the script explains how something works)
Animated diagrams count toward the infographics + diagrams + maps group and are drawn in kit2d, never as a still picture:
- **Labelled diagram**: the object or place in clean 2D (drone, dart gun, camera trap, fence, dam, engine…), parts get leader lines with labels that pop in one by one as the voice names them.
- **Process / step diagram**: the real things of each step (field, lorry, shop) with something travelling through them in order, the active step glows. Never plain boxes with arrows.
- **Cycle diagram**: steps on a circle with a moving dot going round (for repeating processes: water cycle, day–night patrol).
- **Cut-away / inside view**: outer shape slides open to show the inside layers or parts, with labels.
- **System diagram**: who connects to whom (team, tools, control room) with lines and moving packets/dots along them.
- **Cause → effect / tree**: one cause splits into effects, branches draw on one by one.
- **Compare diagram**: two sides with matching rows (VS), ticks and crosses pop in.
- **Map diagram**: map with zones, arrows of movement and labels (see MAPS).
Rules: one idea per diagram, max 5 labels on screen, short labels in the chosen way (English or Tamil mix), each element appears on the spoken beat, keep it moving (draw-on lines, glowing active part, slow camera push), arrows only where they mean something.

## 2D SCENES (one standard for every new 2D scene)
For **Basic 2D** see 2D TYPE in SKILL.md: it replaces the depth rules here. Maps and the subscribe card keep their own code.

**1. The script line decides, then collection or fresh (user rule 2026-12-27).** Look first: `python tools/collection.py list rent month end` (words from the line). Take a saved scene (`take NAME`) only when it truly tells the same thing as the line, and change its numbers, words, clothes and spoken beats to this line. In every other case make a fresh scene from the words of the line; never bend the line to a ready scene. No basic scenes: not the old painters (`station`, `evap`, `teashop`, `lease`, `income`) and not the examples in `samples/`, which only show the quality and how to use the pieces.
**2. No repeats.** The same scene at most 2 times in the whole video, never back to back; even 2 is the exception. `plan.py info` checks it over both sections. Save every fresh scene, see COLLECTIONS. Say in the delivery message how many are fresh, how many came from the collection and which repeat.
**3. The sentence decides the visual (user rule).** With or without characters, whichever tells the line best:
- characters acting
- objects that come alive (a ₹ note being nibbled, a basket emptying, a jar leaking, a bill growing)
- visual metaphor (money as melting ice, EMI as a chain, price as a climbing rocket)
- nature, animals or places (rain, seeds, city at night, inside a machine)
- a journey or cut-away (camera follows a coin, water, electricity, data)
- giant text and shapes in motion, when the line is one strong fact

For every 2D line write: sentence -> idea -> why this shows it. Think of 3 ideas and take the most surprising one that is still understood in 2 seconds with the sound off. Never the same idea twice in a row. Put the list (one line per scene) in the plan the user sees.
**4. Each scene is a small story, not a chart:**
- One-line brief: who does what, where, and what the viewer should understand, for example "a customer counts coins into a petrol pump while the meter runs faster than the litres".
- Something acts; the rest reacts (coins fly, jar fills, signs pass). Characters act with walk or run cycles and head turns; animals react; props animate.
- Its own set, actors and props that the line names, its own colour mood and motion. Do not repeat one layout (examples: street stall, night neon diagram, village monsoon, road trip).
- The camera moves (`cam=key(t,...)`: push-in, pan, follow, crane) over 3 to 5 parallax layers (`layer(depth,fn)`).
- Something changes with the story: time of day, weather, place or mood.
- Secondary motion: leaves and grass sway, dust, birds, smoke, water ripples, breathing, blinking lights. Something moves every 1.5 to 3 s. Mood grade and soft light.
- Key numbers and labels appear on the spoken word, in a clear place that covers no face or sign.
- Real shapes for every thing (vehicles, people, animals, homes, trees, rivers), never boxes or blobs. Arrows and highlight circles only a few times in the video, a few seconds each.

**5. Build:** one `.js` file per scene with `const DUR` (seconds), `const SFX=[[time,freq,len,gain,decay],...]` (few, gain 0.02 to 0.04) and `window.draw=t=>{...}`, using `kit2d/story_kit.js` (`person, face, coin, glass, palm, steam, layer, key, P, txt, rr, el, poly, ln, rs, rsName`); draw any missing object yourself.
- `python tools/story2d_render.py stills scene.js` -> open the stills and LOOK. Look at every CHECK line (a label held half off screen by the camera is a bug: reframe), and at what the checker cannot see: cut-off people, things on faces, signs or counters that do not match the story, washed-out flashes, a scene that looks flat or static (redo it).
- `python tools/story2d_render.py render scene.js` then `INFO = {i: ('clip3d', 'L1', dict(name='k2_scene'))}`. Set DUR to the scene length.
- After `sfx.py`: `python tools/story2d_render.py mix final_audio.wav out.wav scene.js@SCENE_START ...` (quiet; voice stays clear).
- With `HOSTTIME=new` the scene may fill the whole screen: put `HOSTTIME=new` in front of both commands (full-size frames, and the check for text under the heading: keep the top 180 px free of text and faces).
- The panel is about half screen size: text size 80 or more on the 1920x1080 canvas. Money from 1 lakh up uses `rsName`. Label invented numbers EXAMPLE NUMBERS and reduced diagrams SIMPLIFIED, without leaving out a step the script names.

**6. After the scene is approved by your own check** save it with `tools/collection.py`. New props and actors stay inside the scene file; they go into `kit2d/` only when he says "update". The bundled code is a starting point, not a limit.

## STORY PEOPLE SCENES (kit2d/people.js, user rule 2026-12-26)
Jointed people who walk, run, jump, ride, push, sit, give, wave, wipe sweat, sleep, cry, with feelings that change in the scene, in Tamil places. He approved this style ("new style"). For lines about what happens to a person.

**From the line to the scene** (the tool refuses a scene without it):
1. Split the line: WHO, DOES WHAT, with which OBJECT, FEELS what. All four must be seen on screen, understood with the sound off.
2. Write 3 different ideas. Not the first obvious one (a man standing beside text), but one with an action, a turn and a small surprise that is still true to the line (the empty pocket, a moth, the daughter's coin). Never the same idea twice in a video, never an idea from the example files.
3. Beats: what is seen at which spoken second (CTC time minus scene start). The main action lands on its spoken word; a new beat every 1.5 to 3 s; the feeling changes at least once.
4. The place, props, camera, time of day and the other people are new in every scene. The main person stays the same through the video: put him in `cast.js` beside the scene files (`const HERO=make(MAN,{shirt:'#2f7fd1'});`), it is loaded by itself. Clothes of the others differ; never two people who look the same. Skin medium brown, decent clothes, no real person's face.

**File** `name.js`: first line `// kit: people`, then
`const LINE={say:'...',who:'...',does:'...',object:'...',feels:'...',ideas:['used one','...','...'],beats:[[.6,'...'],[2.4,'...']]};const DUR=9;const SFX=[[t,freq,len,gain,decay]];window.draw=t=>{...}`
- **Order**: `sky(k,cam,t); layer(cam,.35,()=>far(k)); layer(cam,1,()=>{places; ground(k); people; props}); grade(k); example()`. `cam={x,y,z}` with `key(t,[[t,v],...])`: wide to show the place, close (z 1.5 to 2.2) on the key object or face, follow when he walks. `k`: 0 morning, .5 noon, 1 night. Indoors `room(k,{wall,floor,win})`.
- **People**: MAN YOUTH OFFICE SHOPMAN OLD FARMER LADY GRANDMA GIRL BOY, changed with `make(BASE,{...})`. `person(WHO,x,y,scale,facing,{t,...})`, scale about 1.42, children 1.5, y = `GY+20..50`.
- **Actions**: `const M=walk([[0,300],[2,900]])` then `person(HERO,M.x(t),...,{t,...M.gait(t)})` (feet never slide; children `walk(ks,1.5,46)`); `up`, `crouch` (crouch first, then jump, crouch on landing); `sit`, `seat`, `stool()`, `table()`; `...ride(t)` on `bike()`; `rot:-PI/2` lying; `hl`, `hr` hand targets from the chest, the 3rd number fades them in and out; `hold: notes / phone(colour) / bagHand()`; `pocket`, `lining`, `sweat`, `cry`. A missing action or prop is drawn in the scene file, and goes into the kit only when he says "update".
- **Feelings**: `e:emo(t,[[0,'calm'],[2.4,'shock'],[3.6,'worry']])`: calm happy joy soft worry sad cry shock angry sleep. Use `tilt`, `lean`, `gy` (look up or down) with them.
- **Movement**: anticipation before a big move, ease in and out, things react a moment later (hair `lag`, coins, dust), the hand reaches the object exactly (a hand in the air beside the thing it should hold is a bug), body weight when something heavy drops.
- **Money**: `box(x,y,pop(t,a),'RENT','- '+rs(9000),'#ff6474')`, `note()`, `coin()`; from 1 lakh up `rsName`. `example()` only when the numbers are not from the script. No company or bank names, no logos.
- **Text and heads**: keep the top 180 px free when the scene is full screen; nothing covers a face, a sign or a number.

**Build**: `python tools/story2d_render.py stills x.js`, then `render x.js` (`HOSTTIME=new` in front for full screen); `video` and `mix` work too. The stills are taken right on the beats: LOOK at each: is the action of the line visible, hands on the object, feet on the ground, nobody covering the key thing, feeling readable? Redo a scene that is only a person standing beside text. Examples of the quality (never copy them): `samples/people_examples/`.
**Limits**: no big crowds, fights, sports or detailed finger work; show those with an object or a metaphor.

## KIT2D PAGES (maps, diagrams, the subscribe card, older 2D pieces)
Use `kit2d/kit2d.js` in a browser page (Canvas 2D, every frame a pure function of t), rendered to frames with `python tools/clip_render.py page.html scene SECONDS clips/scene` and shown in the panel by the engine painter `clip3d` (`INFO = {i: ('clip3d', 'L1', dict(name='scene'))}`, frames in `engine/clips/scene/0000.jpg...`, 24 fps, 1068x588). The page exposes `async setup(name)`, `draw(t)` returning a JPEG dataURL, and `window.ready = true`.
- Look: flat vector explainer style, smooth motion with easing, 3 to 5 parallax layers (`stage().layer(depth, fn)`, camera `cam.x/y/zoom`), moods `MOOD.dawn/day/dusk/night/fog`, soft light rays, fog bands, vignette, ambient tint. Something moves every 1.5 to 3 s; slow camera pan or push on every shot.
- Scenery: `sky`, `cloud`, `hills`, `ground`, `path`, `tree`, `bush`, `grass`, `forestBand`, `rays`, `fogBand`, `vignette`, `tint`, `shadow`.
- Working example scenes for a whole video (escape, dense bush + dart clock, no clear shot, quiet team, camera traps, watch tower, bush run, drone scan, fog, homes nearby, no crowds, fake forwards, flowcharts, count-up, exact maps, map → place): `kit2d/scenes2d_example.html`. Copy it next to `kit2d.js`, `map2d.js`, `districts.json`, run `npm i d3-geo@3` there, and use an import map pointing at `node_modules/d3-geo/dist/d3-geo.mjs`, `node_modules/d3-array/dist/d3-array.mjs` and `node_modules/internmap/src/index.js`.
- Rigged actors (side view, walk/run cycles from a phase): `tiger(c,x,y,s,{ph,gait,face,lie,look})`, `elephant({ph,gait,face,rider,riderPose})`, `person({ph,gait,face,pose:'stand'|'walk'|'aim'|'binoc'|'point'|'hush'|'sit',col})`, `drone`, `jeep({siren})`, `house(lit)`, `camtrap(flash)`, `dart`, `fence(k)`, `tower`, `cage`, `heat`, `soundWaves`.
- Labels: `callout` (leader line + label), `counter`, `card`, `text`, `xMark`, `check`, `clock`. `barChart`, `lineChart`, `donut` and `flow` in the file are basic: do not use them.
- Keyframes: `key(t, [[t0, v0], [t1, v1, E.back], ...])`, `prog(t, a, b, ease)`, `rng(seed)` at build time only.

## MAPS (exact places only, always moving, never a static picture)
- Never use an unrelated India picture for a place. Show the real map, decided by the content: **which place does this line talk about?** Then:
  1. **Highlight first**: show India (or the country) with the main state filled in its own colour (gold glow, `highlight:'Tamil Nadu', hiAt:.3`), other states dimmed.
  2. **Zoom** smoothly into that state (`views` keyframes), state label appears after the zoom (`hiLabelAt`).
  3. **Pins** drop at the exact places with pulsing rings; a **route** draws between places with the animal or vehicle walking along it when the script talks about movement (`route:{from,to,t0,t1,walker}`).
  4. **The exact area** of the place gets a different colour from the state (cyan, moving dashed border): `area:{lon,lat,at,col}` colours the district that contains the place. Never write a district name from the 2011 data.
  5. A small caption card (top-left) changes with each beat ("TAMIL NADU" → "NILGIRIS → VANDALUR" → "VANDALUR").
  6. Keep the camera drifting slowly the whole time; something changes every 1 to 2 s.
  Working example: `kit2d/map_dynamic_example.html` (about 9 s).
  **When the whole video is already about one named state** (the normal case for these channels, e.g. a Tamil Nadu subsidy or cost video), skip steps 1-2's multi-second full-country dwell: pass `skipFullCountry:true` to `globeToState` (or `quick=True` to the Python `tn_zoom` painter in `engine/tnmap.py`) so the scene goes almost straight to the zoomed, highlighted state (a brief ~0.2-0.3s highlight flash, then push in) instead of sitting on a full-India establishing shot for several seconds first. Reserve the full highlight-then-zoom version above for a video that covers several states/regions and genuinely needs to orient the viewer first.
- **Globe only when the content needs it**: the story starts in another country, compares countries, or the very first "where in the world" moment. Then use the 2D globe: `loadWorld()` + `globe(c,W,H,{t,views:[[t,{lon,lat,r}]],highlight:'India',pins})` (rotates to the country, which is highlighted), or `globeToState(c,W,H,{t,state,lon,lat,span,pins,skipFullCountry})` for globe spin → India with the state highlighted → zoom into the state. Example: `kit2d/globe_example.html`. Data: `kit2d/world110m.json` (Natural Earth 110m countries).
- Use `kit2d/map2d.js` (d3-geo Mercator on real outlines: `districts.json`, 2011 census districts with state names). `draw(c, W, H, {views:[[t,{lon,lat,span}],...], highlight:'Tamil Nadu', pins:[{name,lon,lat,at}], route:{from,to,t0,t1,walker}})`.
- Coordinates: look up every place's latitude/longitude with a web search (official or Wikipedia coordinates) before placing a pin; never guess. Write the source next to each pin in the plan.
- d3 needs clockwise outer rings; `districts.json` is already fixed. If you add new outlines, rewind rings with positive planar area, or the map fills the whole frame.
- The district file is from 2011: districts created later (for example Chengalpattu, 2019) are not in it, so never label districts from it; label places with pins and names instead.
- Do not draw invented local maps (roads, forest shapes) as if they were real; if a schematic is needed, label it ILLUSTRATIVE MAP.

## MAP → PLACE (auto, from the script)
When a map zooms into an area, do not stop on the map: after the pin lands, zoom through into a 2D animation of that place (`mapThen(t, mapOpts, tSwitch, sceneFn)` in `kit2d/scenes2d_example.html`: map → white zoom-through crossfade → scene, about 0.6 s). Pick the scene from what the script says about the place:
- forest / reserve / sanctuary → forest scene (trees, bushes, the animal, camera traps or patrols if mentioned)
- city / town / suburb → town scene (houses, roads, vehicles, lights at night)
- village / farm → village scene (huts, fields, animals)
- river / dam / lake / coast → water scene
- zoo / park / campus / office → that place's scene (gates, enclosures, buildings)
Add whatever the script line mentions (camera traps, fences, crowds, police jeeps, schools). A map scene needs about 6 s or more for this (about 3 s map + 3 s place); shorter scenes keep the map only. Examples in the page: `mapToForest`, `mapToCity`.

## LIGHTING AND LOOK
Light touches on every scene type: soft light rays on day/dawn scenes, glow on headings and pins, a gentle vignette, a mood colour grade (dawn warm, night blue, fog grey), soft shadows under actors. Never stack heavy effects; the user dislikes effects on every scene.
