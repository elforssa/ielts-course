# IELTS course

One-to-one IELTS Academic preparation on Zoom: her workbook and your teaching console.

- **Her workbook:** https://ielts.english-hills.com
- **Your console:** https://claude.ai/artifact/Df7rv7b4Bb2Dz18EN1D43S (or open `console/index.html` from your computer)
- **Her Writing journal:** https://docs.google.com/document/d/1YP24yEvf9g4r6FJ_tyWm9q-fn_j-3t1TNr4ZA6-2_-M/edit

## After each lesson (about 5 minutes)

1. In the console, open the session and press **Save lesson**.
2. In **Error notes**, press **Copy for her workbook**.
3. Open this project in Claude Code, paste, and say: *add these to her mistakes*.
4. Claude Code fills in any missing corrections, runs the checks and pushes. Her workbook updates in about a minute; she refreshes the page.

## Improving the lessons

Ask Claude Code in plain words, for example *“make the Lesson 5 reading shorter”* or *“add Week 5 about the environment”*. It edits the files, runs the checks and pushes. `CLAUDE.md` tells it how everything is built.

## Two ways to open the console

- **The claude.ai page** (best during lessons): better voices for the listening audio, and your lesson log is saved in your Claude account. It doesn't update from this repo: after console changes, ask Claude in a chat to republish `console/index.html` to your IELTS console page.
- **The file on your computer:** pull the repo, then double-click `console/index.html`. Works offline. Lessons save in that browser only, and audio uses your computer's voices.

Never put the console online: it has the answer keys.

## How it's hosted

Vercel project `ielts-course` (team English Hills' projects). Only the `workbook` folder is published. Every push to `main` deploys.

## Checks

```
pip install playwright
python -m playwright install chromium
python tests/check_pages.py
```
