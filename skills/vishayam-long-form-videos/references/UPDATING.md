# Updating this skill: versions, backups and the record sheet
**Update only when he says "update".** Never by yourself, also not because of the mistakes list or video results. Before that: say your suggestions, show the plan as a short numbered list, and wait. All fixes of one chat are ONE version, not one each.

1. `add_repo` (disnw2aa/kv-tarn-6153, access `push`), then `python tools/github_repo.py get`. Copy `skills/vishayam-long-form-videos` from the GitHub copy to a work folder with the same name and edit that copy; the saved skill is read-only. If Claude's version and GitHub's differ, ask him first which one to start from.
2. Copy `infographics/infographics.js` and `infographics.json` from the GitHub copy into `kit2d/`, so the skill's own copy has the newest collection. Test what was changed (`tools/infographic.py test`, `qa_panels.py`).
3. `python tools/release.py diff WORK/vishayam-long-form-videos` and READ it: fill the record from what really changed, never from memory. A rule that disappeared is written under Removed, or put back if it was not meant to go.
4. `python tools/release.py publish WORK/vishayam-long-form-videos OUT --added "..." --changed "..." --removed "..." --why "..."` in short plain English, "Nothing" where it is nothing. It does the rest in order: saves the old version as `old-versions/long-form-<old>.skill`, gives the new number (1.1, 1.2 ... 1.9, 2, 2.1), replaces the copy in `skills/`, adds one row to `old-versions/version-records.csv`, uploads, and builds `OUT/vishayam-long-form-videos.skill`.
5. Send that file with SendUserFile and tell him the number, what was added, changed and removed, and that Claude keeps using the old one until he saves the new file. Always send the whole file, also when only SKILL.md changed, so the number stays right.

Old backups and old rows are never changed or deleted. Characters and music are not part of a version; GitHub's own history keeps their old files.

**Going back**: he names a version; download `old-versions/long-form-<number>.skill` and send it to him to save. To make it the current one on GitHub too, unzip it into a work folder and publish it as the next number with the reason "back to <number>". Version 1.1 also needs the two old skills for characters and music: `old-versions/1.1-partner-skills/README.md`.
