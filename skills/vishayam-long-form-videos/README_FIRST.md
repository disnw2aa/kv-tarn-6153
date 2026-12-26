# Vishayam long-form video skill
1. `SKILL.md` = the flow and the main rules, each written once. The detail files in `references/` are read at the step that needs them.
2. `engine/`, `tools/`, `kit2d/`, `samples/`, `assets/` = code and files the rendering uses (Python, ffmpeg, Chrome).
3. The presenter pictures, the background music, the old versions and the full record of updates (`old-versions/version-records.csv`) are in the GitHub repo `disnw2aa/kv-tarn-6153`. `VERSION` = the number of this version.

## Latest changes (from 1.2 on, the record sheet on GitHub has them all)
- 2.8, 2026-12-26: M3 is the presenter of every video, the character question and picture are gone; another character only when he names it.
- 2.7, 2026-12-26: story people scenes for High 2D: jointed people with feelings and actions (`kit2d/people.js`), script-match check in `tools/story2d_render.py`, examples in `samples/people_examples/`.
- 2.6, 2026-12-26: 8 object infographics (bill, scale, note, pot, iceberg, towers, phone, snakes): `tools/object_info.py`, `kit2d/objects.js`, examples in `samples/objects/`.
- 2.5, 2026-12-26: infographics without the presenter about 8% bigger; M3 wears 4 to 5 outfits, none more than about 30% of his time, change points chosen by `outfits.plan`.
- 2.4, 2026-12-26: `rupee_math`: the total box keeps a gap to the bottom border.
- 2.3, 2026-12-26: new question "Presenter on screen: old or new?" (`engine/hosttime.py`, new = about 45% with him, 55% full screen); M3 has 5 outfits and blinks (`engine/outfits.py`).
- 2.2, 2026-12-26: the channel question offers Profit Logic Tamil in place of Vithai Enna.
- 2, 2026-12-24: the channel question offers Vithai Enna, Vishayam Untold or a typed name, with no default; the picked name is used on the card, the ending and the upload texts, and is compared with the welcome line of the script.
- 1.9, 2026-12-24: new thumbnail style: 5 layouts chosen from the script, new people and reactions every time, two-line Tamil + English money question, one real number and one hidden "₹?", dark red against teal blue; 2 different prompts each time.
- 1.8, 2026-12-24: click rules for the thumbnail and its prompt (one trigger, one face, one object, short text inside the prompt); "generate thumbnail" gives only the image, "thumbnail prompt" only the prompt, also from a script and title; title and description from the script chat are kept and get their chapters.
- 1.7, 2026-12-24: titles up to 95 characters, 2 as `Tamil + English mix | English search words` and 1 long mix without `|`; `tools/title_check.py` counts them and stops orders to the viewer; source links in the description. Thumbnail rules unchanged.
- 1.6, 2026-12-24: zones are MONEY TRAP / CAREFUL / WINNER with the winning amount counted up big; BUY / INVEST / SKIP allowed in questions, stories and costs, only orders are stopped; the panel checker now also checks the money graphics; scoreboard without paise and without overlapping rows.
- 1.5, 2026-12-24: on-screen words show results, never orders (zones are COSTLY / DEPENDS / SAVES MORE); small source text (`SRC` in `engine/plan.py`).
- 1.4, 2026-12-24: music fills its whole block and ends exactly with it (`tools/music.py`, `fit`); a track is used in at most 2 videos, then a new one is composed.
- 1.3, 2026-12-24: no 3D scenes; `engine/setup.py` links the folders by itself; `tools/finish.py` adds disclaimer, ending and one volume in a single compression (replaces the two old tools); video list (only when he asks) and mistakes list on GitHub (`tools/records.py`); 8 music moods, blocks close with the track's own ending; the skill is never updated without his "update".
- 1.2, 2026-12-24: characters and music come from GitHub (`tools/github_repo.py`), are saved there by themselves; versions, backups and record sheet (`tools/release.py`, `references/UPDATING.md`); character instructions now in `references/CHARACTERS.md`. The two separate skills are no longer needed.
- 2026-12-23: background music moved to its own skill `vishayam-music` (tracks, record of use, composers); `tools/music.py` works on a copy in the project and packs the updated skill. The 15 s ending music and the disclaimer sound stay here.
- 2026-12-23: characters moved to their own skill (`tools/get_characters.py`); one signboard subscribe card with only the name for every channel (`kit2d/subscribe.html`; phone card removed); music at most 30%, only at key moments; round frame about 5% of picture time, about 3 s, only for centred pictures, and no circle prompts; one render estimate measured in the project (`safe_render.py --estimate`); full-screen target 40% in the planner too; SKILL.md split into a short main file plus reference files.
- 2026-12-23 (earlier): first 2 minutes, then all the rest; direct video always; subscribe card follows the script line; disclaimer at about 45 s; no PART cards.
