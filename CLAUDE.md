# IELTS course: 1-to-1 IELTS Academic preparation on Zoom

Maroine teaches one student (17, IELTS Academic, starting around Band 4–4.5, target 6.0, two 90-minute Zoom lessons a week). This repo holds her workbook and his teaching console. He works on it after each lesson.

**Read `docs/context.md` first**: who the student and her parent are, the schedule, what the family has been told, and the decisions behind this setup. Update it when any of that changes.

## What is where

| Path | What it is | Who sees it |
|---|---|---|
| `workbook/index.html` | Her workbook: lessons, homework, quick checks, My mistakes | Public at https://ielts.english-hills.com |
| `workbook/mistakes.js` | Her corrected mistakes (the My mistakes tab) | Public |
| `workbook/vercel.json` | Tells search engines not to index the site | |
| `console/index.html` | Teacher console: lesson plans, timers, answer keys, audio, lesson log | Maroine only. **Never deploy or link it publicly.** |
| `tests/check_pages.py` | Browser checks for both pages | |

Deploys: Vercel project `ielts-course` (team `english-hills-projects`), root directory `workbook`, deploys every push to `main`. Only `workbook/` is served. No build step.

## Rules

- **She is a minor and the workbook is public.** No names, phone numbers, school names or other personal details anywhere under `workbook/`. When adding her mistakes, keep her sentence but remove anything that identifies her or her family.
- **No answer keys in the workbook.** Self-marking quizzes are fine: answers appear only after "Check my answers". Keys, models and teacher notes live in the console.
- Each page is one self-contained HTML file: no framework, no build, no new external scripts (Google Fonts only).
- Workbook text is plain English for a Band 4 student. Short sentences.
- In JS strings use single quotes, and typographic apostrophes and quotes inside the text (’ “ ”) so they never break the string.
- She may use a phone: everything must work at 390 px wide.
- Run `python tests/check_pages.py` before every commit. It must print `All checks passed.`

## The usual request: after a lesson

Maroine pastes lines copied with the console's **Copy for her workbook** button, like:

```
  { lesson: 3, date: '9 Dec', wrong: 'I am agree with you.', code: 'Ag', right: '' },
```

1. Append them to `window.MISTAKES` in `workbook/mistakes.js`.
2. Fill each empty `right` with a correct, natural sentence that changes as little as possible of what she said. Check the code fits the mistake (codes: T tense, Ag agreement, WF word form, WW wrong word, A a/an/the, ^ missing word, WO word order, Sp spelling, P punctuation, Pr pronunciation, ? unclear) and fix it if not.
3. Remove personal details (see Rules).
4. Run the checks, commit (`Lesson 3 mistakes`), push. Tell him it's live in about a minute and she just needs to refresh.

Entries without a `right` sentence are hidden in the workbook.

## Workbook structure (`workbook/index.html`)

- `VOCAB.{edu, free, tech, exam}`: `[word, French, example]`.
- `LESSONS`: `{ n, week, title, html }`. Sections are `<h4>` headings. Each lesson ends with `<div class="lquiz" data-lquiz="q-lN"></div>` (its Quick check).
- `QUIZ` and `LQUIZ`: an item with `opts` and `a` (index) is multiple choice; an item with `a` as an array of accepted answers is typed (matching ignores case, accents and final punctuation).
- `HW[week]`: items of type `tick`, `score` (`max`), `quiz` (`quiz` id) or `words`; optional `help`, `link` (Writing journal), `mins` (timer), `text` (HTML shown with the item).
- `WEEKS[n].theme`. Tabs are Weeks 1–4 plus My mistakes. To add Week 5: add `WEEKS[5]`, lessons with `week: 5`, `HW[5]`, then update `renderTabs`, `TABORDER` and the `week([1-4])` / `lesson([1-8])` regexes in `route`.
- `CODES`: the correction codes (the same list is in the console).
- Her progress is saved in her browser under `ielts-workbook-v1`. Don't rename existing homework or quiz ids, or her ticks and scores are lost.

## Console structure (`console/index.html`)

- `S`: sessions `{ n, week, slot, title, theme, goal, stages, notes, audio, key, hw, log }`. Session 0 is the first call (20 min). Sessions 1–8 follow the 90-minute template in `RHYTHM`: Goal 5 · Language 15 · The task 10 · Short practice 15 · Break 5 · Speaking 20 · Error clinic 10 · Quick check and homework 10.
- Stage: `{ m, name, do, ask?, zoom?, errs?, l?, show? }`. `l` is the workbook lesson; `show` lists workbook section names separated by ` · ` and should match `<h4>` headings in that lesson.
- Helpers: `Z` (Zoom reminders), `SPEAK`, `BREAK`, `CLINIC(n, extra)`, `CHECK(n, homework)`.
- `audio`: `{ id, title, lines: [[speaker, text]] }` or `{ id, title, items: [[shown, spoken]] }`, with `solo` / `once` flags.
- `WB` is the workbook address used for "Open in her workbook" links.
- `SLOTS` is Maroine's teaching week, shown in "My teaching week" on the console home (Morocco time; China is +8 h). `kind`: `core` (works from China too), `extra` (Morocco only, short courses), `catchup` (only for moved lessons). To book a student, add `who: 'Name · course'` to the slot; to free it, remove `who`. `ielts: true` marks this student's lessons and drives the "Next lesson" date on the home page. Keep the rules shown under the calendar in mind: twice-weekly students take Wednesday + Saturday or Wednesday + Sunday, never Saturday + Sunday.
- Saving and voices: opened as the claude.ai page, it uses the claude.ai database and voices. Opened anywhere else (for example the file on his computer), lessons save in that browser (`ielts-console-log`) and audio uses the computer's voices.
- There is a claude.ai copy of the console at https://claude.ai/artifact/Df7rv7b4Bb2Dz18EN1D43S. It does not update from git. After changing the console, remind Maroine that the claude.ai copy needs republishing from a Claude chat if he teaches from it.

## How the lessons are designed (keep this when adding sessions)

- At Band 4, language comes before exam practice: vocabulary and grammar first, then the question type, then short practice.
- Short sections in class. Long timed practice (full reading passages, full essays) is homework, with the timer.
- Elicit, don't explain: every stage gives questions for him to ask her.
- Speaking feedback comes after she speaks, never during. Mistakes go into Error notes, then the error clinic, where she fixes them herself using the codes.
- Every lesson ends with a 5-question Quick check.

## Planned next

- Weeks 5–8, written after the level-check results from Sessions 1–2.
- When there are more students, this moves into the English Hills admin platform (student logins). Until then it stays separate.
