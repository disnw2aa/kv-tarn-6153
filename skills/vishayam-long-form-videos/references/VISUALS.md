# Visuals: how to build every scene type
Read before writing the scene plan. The shares per scene type are in SKILL.md (SCENE MIX).

## LAKH / CRORE RULE: 2D ANIMATION SCENES ONLY
- **In 2D animation scenes** (kit2d clips, `clip3d`, `story2d` painters, and the `info2` scenes `station`, `evap`, `moneyflow`, `teashop`, `lease`, `income`): any rupee amount of 1 lakh or more is written with its name: ₹6,32,000 -> **₹6.32 lakh**, ₹12,50,000 -> **₹12.5 lakh**, ₹1,25,00,000 -> **₹1.25 crore**. Below 1 lakh keep Indian commas (₹45,000). At most 2 decimals, trailing zeros dropped (₹2.5 lakh). Code: `info2.rs_name(n)`; `rs_name(n, exact=True)` gives full digits. Why: short text fits inside the small labels of an animation.
- **In infographics** (bigstat, scoreboard, ledger, rupee_math, eq, bars, donut, compare, checklist, VS cards, charts, flows, timelines: the numbers drawn inside the panel): do NOT shorten. Show the **full number in detail with Indian commas**, even above 1 lakh (₹6,32,000, ₹1,25,00,000); `info2.rs(n)` does this. Never write a dot as the separator (not ₹6.32.000).
- Inside any one box or scene keep one style for the same number. The on-screen amount must match the spoken amount.

## INFOGRAPHICS (chosen from the script content)
- numbers or money: big count-up stat, or a small stat box
- money rankings and decisions (use for Pocket-Trap / Business P&L / Salary style videos): `scoreboard` (ranked bars that swap places after a twist, green ▲ / red ▼ rank badges), `cutoff_zones` (3 coloured zones MONEY TRAP / CAREFUL / WINNER with options dropping onto the bar then the winner lights up and its rupee amount counts up big: `win=dict(zone=2, amount=100000, label='SAVED IN 5 YEARS', at=spoken second)`; give every zone its own range text), `rupee_math` (live ₹ addition and subtraction line by line with a running total). Examples: `INFO = {4: ('scoreboard','L1',dict(rows=(('SOLAR',650000,310000),('EV BIKE',420000,520000)),title='5-YEAR SAVINGS',title2='AFTER THE TWIST',twist='PETROL RISES 12%',twist_at=.5))}`, `('cutoff_zones','L2',dict(options=(('OPTION A',.12,0),('OPTION B',.5,1),('OPTION C',.86,2)),verdict='C COSTS LESS'))`, `('rupee_math','L1',dict(lines=(('SALARY',50000),('RENT',-15000),('EMI',-18000))))`. Only real numbers from the script; if a value is an estimate, label it ESTIMATE.
- steps or a process: flow with 3 to 4 nodes
- years or history: timeline
- A versus B: comparison panel
- trends: line chart
- places: see MAPS (exact places only)
- small gap widgets: countdown, people, bonus, magnifier, falling, shield, three icons, names, failed X marks, calendar date, cost-down bars
Rules: an infographic scene has no picture over it; text inside boxes wraps to a new line at the same size and only shrinks if still too wide (see `samples/fit_text.py`).
- **Labels** on `vs` / `pct` cards are one or two words (about 9 characters in the title, 12 in the sub line; long names go in the heading). `vs` accepts `cols=(left_rgb,right_rgb)`, `kind='pct'`, `at`, `badge`; `pricetags` accepts `end=` text.
- **Only real facts from the script.** Never invent values; a shape without data is labelled ILLUSTRATIVE.
- More painters (`ledger`, `eq`, `donut`, `bars`, `checklist`, `compare`) are in `engine/info2.py`; `samples/info_full_all_painters.py` has every base painter.

## INFOGRAPHIC MOTION (go beyond basic charts; mix these, never the same motion twice in a row)
**Now coded in `kit2d.js`, not just described** - use these directly instead of hand-rolling basic bar/donut motion every time: `raceBars({x,y,w,h,rows,t,t0,title})` (bars grow AND re-order by rank live, with ▲▼ badges - the real "scoreboard" motion, not just growth), `gauge({x,y,r,val,max,t,t0,label})` (needle swings past the target and settles, for risk/time/difficulty meters), `iconArray({x,y,cols,rows,n,hi,draw,t,t0})` (icons pop in one by one, first `hi` highlighted - for "6 out of 10" style counts). All three use the new `E.elastic`/`E.bounce` eases in `kit2d.js` for livelier settle-in than the old `back`/`out` alone gave. Reach for these before reaching for a plain `barChart`/`donut` when the script calls for a ranking, a meter, or a count.
- **Bars**: grow with a bounce, then the winning bar glows and its number counts up; race bars that re-order; stacked bars that fill segment by segment.
- **Lines**: line draws on with a moving dot and trail, the area below fills, a label follows the dot, key points pop with a ring.
- **Donut / pie**: slices sweep in, the key slice pulls out and grows, centre number counts up.
- **Big numbers**: count-up with a ticking odometer roll, digits flip, a short shake and glow on the final value; "+1" style counters for live counts.
- **Icon arrays**: people, tigers, cameras etc. as rows of icons that fill in one by one, the highlighted ones change colour (good for "6 out of 10").
- **Gauges and meters**: a needle swings and settles, a progress ring fills, a thermometer rises (risk, time left, difficulty).
- **Timeline**: the camera slides along the line, each date card flips open as the voice reaches it; a clock or calendar page flip for days passing.
- **Comparison**: split screen wipes, VS card that slams in, scales that tip toward the heavier side, ticks and crosses stamping in.
- **Checklist / scorecard**: items tick with a pen-stroke check, a score bar fills, stars or grades stamp in.
- **Text motion**: key words slide and lock in, highlight sweep behind a word, word-by-word reveal on the beat, kinetic number punches.
- **Extras**: morphing shapes (circle → bar → icon), particles flowing along arrows, a magnifier zooming into one part of a chart, radar/scan sweep for searches, a stopwatch for time pressure, a heat-map that warms up.
Rules: one message per infographic, motion follows the voice beat, ease in and out (no linear moves), finish moving before the next line starts, keep text short and inside its box.

## OBJECT INFOGRAPHICS
Real things that show the money; understood in 2 seconds with the sound off. Pick by what the line says, never by turn:

| type | the line is about | data |
|---|---|---|
| `bill` | where the money went, hidden charges in a bill | `title, items [[label, amount]] 2-6, stamp` |
| `scale` | A or B, which one is heavier | `left / right {label, amount, icon: house, bag, coins, shop, bike, word}` |
| `note` | who takes a part of one price | `value, parts` 2-5, must add up to the value |
| `pot` | income leaks away | `in {label, amount}, leaks` 2-6 |
| `iceberg` | the price seen and the hidden cost | `top {label, amount}, hidden` 2-6, `note` |
| `towers` | growth over years, ranking of amounts | `items` 2-6 |
| `phone` | salary day, EMI, daily spending | `time, messages [[label, +/- amount, time]]` 2-5, `opening, spent, side [label, value]` |
| `snakes` | good and bad decisions, a business story (sparingly) | `ups, downs` 1-2 each |

1. One JSON per scene, named after the content (`rent_leak.json`), in the project folder. `python tools/object_info.py types` prints an example of each.
2. Real numbers from the script only. `"example": true` puts EXAMPLE NUMBERS on it. Totals, balances and the rest are calculated by the tool. Labels of 1 to 3 short English words, no company or bank names or logos, full numbers with Indian commas.
3. `"at"`: the spoken second of every item minus the scene start; `"total_at"` for the total; `"dur"`: the scene length. The scene needs at least 1.2 s after the total. For `snakes` the order is ups, then downs.
4. `python tools/object_info.py stills x.json`, LOOK at both columns (full screen and box), then `render x.json` and `INFO = {i: ('clip3d', 'L1', dict(name='obj_x'))}`. The heading comes from `HD`. The engine adds soft ticks and one hit.
5. They count as infographics, not as 2D animation. Each type once per video; `plan.py info` warns. For a new line idea you may draw a new object in `kit2d/objects.js` (same rules), saved to the skill only when he says "update".

## WHITEBOARD INFOGRAPHICS
**40 to 50% of the number infographics (by screen time) are hand-written boards.** The rest stay the usual animated infographics. Boards count as infographics, never as 2D animation.
- Boards: white, green, black. Change board and text colours from scene to scene; never the same board twice in a row.
- Numbers, words and small drawings write themselves (marker tip only, **no hand**). Each number starts on the spoken word (`at` = CTC time minus scene start).
- Add drawings that match the line: stall, teaglass, milkcan, cup, cylinder, house, moneybag, coins. For other things add a new shape in `icon()`.
- Full numbers with Indian commas, English text, text size 80 or more, nothing overlapping (the tool stops with an error). Put `"note":"EXAMPLE NUMBERS"` only when the numbers are not from the script.
- Sound is soft and different per board (kalimba, marimba, vibraphone).
1. Write one JSON per board (model: `samples/whiteboard_example.json`), name it `wb_...`.
2. `python tools/whiteboard.py render board.json ...` then in `plan.py`: `INFO = {i: ('clip3d', 'L1', dict(name='wb_costs'))}`.
3. After `sfx.py`: `python tools/whiteboard.py mix final_audio.wav final_audio_wb.wav board.json@SCENE_START ...` and use `final_audio_wb.wav` for muxing (before finish.py).
4. Look at a still of every board before rendering. The panel is smaller than full screen, so keep each board to 5 or 6 rows at most.

## DIAGRAMS (use often, wherever the script explains how something works)
Animated diagrams count toward the infographics + diagrams + maps group and are drawn in kit2d, never as a still picture:
- **Labelled diagram**: the object or place in clean 2D (drone, dart gun, camera trap, fence, dam, engine…), parts get leader lines with labels that pop in one by one as the voice names them.
- **Process / step diagram**: boxes or icons joined by arrows that draw on in order (step 1 → 2 → 3), the active step glows (`flow`).
- **Cycle diagram**: steps on a circle with a moving dot going round (for repeating processes: water cycle, day–night patrol).
- **Cut-away / inside view**: outer shape slides open to show the inside layers or parts, with labels.
- **System diagram**: who connects to whom (team, tools, control room) with lines and moving packets/dots along them.
- **Cause → effect / tree**: one cause splits into effects, branches draw on one by one.
- **Compare diagram**: two sides with matching rows (VS), ticks and crosses pop in.
- **Map diagram**: map with zones, arrows of movement and labels (see MAPS).
Rules: one idea per diagram, max 5 labels on screen, labels in short English, each element appears on the spoken beat, keep it moving (draw-on lines, glowing active part, slow camera push), arrows only where they mean something.

## 2D SCENES (one standard for every new 2D scene)
For **Basic 2D** see 2D TYPE in SKILL.md: it replaces the depth rules here. Maps and the subscribe card keep their own code.

**1. Fresh for every line, never a template.** Never copy, re-skin or replay a finished scene: not from an earlier video, not from `samples/2d_examples/*.js` (tea_shop, upi, rain, bike, price_rise_no_people), not `station`, `evap`, `teashop`, `lease`, `income`, `moneyflow` or the kit2d example scenes. They only show the quality and how to use the pieces. If a line is truly about the same thing, redraw it with a new layout, action, camera and numbers.
**2. No repeats.** The same clip is never used more than 2 times in a video, and even 2 is the exception. List the 2D scenes by name, count them across both sections, and build a new scene instead of a 3rd use. Say in the delivery message how many are new and which repeat.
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

**6. After the video** add genuinely new reusable pieces (a prop, an actor, an infographic painter) to `kit2d/` or `engine/`, not whole scenes. The bundled code is a starting point, not a limit.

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
- Motion graphics: `barChart`, `lineChart`, `donut`, `flow` (nodes pop in, dashed arrows draw on), `callout` (leader line + label), `counter`, `card`, `text`, `xMark`, `check`, `clock`.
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
