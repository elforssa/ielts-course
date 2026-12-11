# IELTS course: 1-to-1 IELTS Academic preparation on Zoom

Maroine teaches one student (17, IELTS Academic, starting around Band 4–4.5, target 6.0, two 90-minute Zoom lessons a week). This repo holds her workbook and his teaching console. He works on it after each lesson.

**Read `docs/context.md` first**: who the student and her parent are, the schedule, what the family has been told, and the decisions behind this setup. Update it when any of that changes.

## What is where

| Path | What it is | Who sees it |
|---|---|---|
| `workbook/index.html` | Her workbook: today's lesson and homework, earlier lessons, My mistakes | Public at https://ielts.english-hills.com (`?preview` shows every lesson) |
| `workbook/mistakes.js` | Her corrected mistakes (the My mistakes tab) | Public |
| `workbook/vercel.json` | Tells search engines not to index the site | |
| `console/index.html` | Teacher console: lesson plans, timers, answer keys, audio, lesson log | Maroine only, at https://teach.english-hills.com behind Vercel login. **Never serve or link it from the workbook site.** |
| `tests/check_pages.py` | Browser checks for both pages | |

Deploys (team `english-hills-projects`, every push to `main`, no build step):
- `ielts-course`: root directory `workbook`, public at ielts.english-hills.com. Only `workbook/` is served.
- `ielts-console`: root directory `console`, at teach.english-hills.com, with Vercel Authentication on every URL (only team members get in).

## Rules

- **She is a minor and the workbook is public.** No names, phone numbers, school names or other personal details anywhere under `workbook/`. When adding her mistakes, keep her sentence but remove anything that identifies her or her family.
- **No answer keys in the workbook.** Self-marking quizzes are fine: answers appear only after "Check my answers". Keys, models and teacher notes live in the console.
- Each page is one self-contained HTML file: no framework, no build, no new external scripts (Google Fonts only).
- Workbook text is plain English for a Band 4 student. Short sentences.
- In JS strings use single quotes, and typographic apostrophes and quotes inside the text (’ “ ”) so they never break the string.
- She may use a phone: everything must work at 390 px wide.
- Run `python tests/check_pages.py` before every commit. It must print `All checks passed.`

## The usual request: after a lesson

Maroine pastes lines copied with the console's **Save and copy for her workbook** button (in Finish lesson) or **Copy for her workbook** (in Error notes), like:

```
  { lesson: 3, date: '9 Dec', wrong: 'I am agree with you.', code: 'Ag', right: '' },
```

1. Append them to `window.MISTAKES` in `workbook/mistakes.js`.
2. Fill each empty `right` with a correct, natural sentence that changes as little as possible of what she said. Check the code fits the mistake (codes: T tense, Ag agreement, WF word form, WW wrong word, A a/an/the, ^ missing word, WO word order, Sp spelling, P punctuation, Pr pronunciation, ? unclear) and fix it if not.
3. Remove personal details (see Rules).
4. Run the checks, commit (`Lesson 3 mistakes`), push. Tell him it's live in about a minute and she just needs to refresh.

Entries without a `right` sentence are hidden in the workbook.

## Workbook structure (`workbook/index.html`)

- `LESSON_AT`: the date and time of each lesson, Morocco time (`'2026-12-16 13:00'`). A lesson appears from the start of its lesson day; a lesson with no date stays hidden. **The console has the same `LESSON_AT`: when a lesson moves, change both.** `?preview` in the address shows every lesson (for Maroine only; the console's "Open in her workbook" buttons use it). `?date=2026-12-16` (or `?date=2026-12-16T13:00`) shows exactly what she sees on that date; the console's "Her view on" picker on Home uses it.
- Layout (both computer and phone, minimal): a top bar (Today, Earlier lessons, My mistakes, Writing journal). On a computer, two panes: the list on the left (the lesson’s steps, then its week’s homework, with ticks and “Send my homework to my teacher”), and one thing at a time on the right (the lesson’s start card, one step, or one homework task). On a phone (under 900 px) the list is the home screen and an item opens full screen with a back link. Each `<h4>` section of a lesson is one step, with Back / Next; Next marks it done (saved under `steps`). A homework task page shows its help as numbered steps, the timer, the text (beside the questions on a wide screen, folded on a phone) and Previous / Next. Future lessons, weeks and tasks never appear; a link to one goes back to Today.
- Routes: `#today`, `#earlier`, `#mistakes`, `#codes`, `#homework`, `#weekN`, `#lessonN`, `#lessonN/section-slug` (opens the step whose `<h4>` slug matches best), `#task/homework-id`. `#weekN` for a past week opens its first task.
- `VOCAB.{edu, free, tech, exam}`: `[word, French, example]`, shown as tap-to-reveal cards (a sideways swipe row on a phone).
- `LESSONS`: `{ n, week, title, html }`. Sections are `<h4>` headings, and each one becomes a step, so start the html with an `<h4>` and keep steps short. Put a label after the heading text: `<span class="where">On paper</span>`, `In your journal`, `Out loud`, or `<span class="where here">Type here</span>`. `<span class="blank"></span>` becomes a box she can type in (saved). Each lesson ends with `<div class="lquiz" data-lquiz="q-lN"></div>` (its Quick check).
- `QUIZ` and `LQUIZ`: an item with `opts` and `a` (index) is multiple choice; an item with `a` as an array of accepted answers is typed (matching ignores case, accents and final punctuation). A quiz is not marked until she has answered something; the best score is kept; answers are saved as she goes.
- `HW[week]`: items with `after` (the lesson it follows; it appears when that lesson opens and is grouped under "After Lesson N") and type `tick`, `score` (`max`), `quiz` (`quiz` id) or `words`; optional `help`, `link` (Writing journal, opens in a new tab), `mins` (timer), `text` (HTML shown with the item; with a quiz it sits beside the questions on a computer). In the checklist a label's final `(…)` is shown as the small grey line under it, so put the time there: `Reading practice: “X” (20 minutes, before Lesson 2)`. A `help` with two or more sentences is shown as numbered steps.
- Timers keep running across tabs and reloads (`ielts-workbook-timers`), show in a bar at the top, and chime and vibrate at zero.
- `WEEKS[n].theme`. To add Week 5: add `WEEKS[5]`, lessons with `week: 5`, `HW[5]` with `after`, and their dates in `LESSON_AT` (both files). Nothing else to change.
- `CODES`: the correction codes (the same list is in the console).
- **My progress** (`#progress`, linked from each lesson's home): her Quick check and homework scores as bars, from her own browser, plus the **60-second word sprint** (`#sprint`: French meaning shown, she types the English word; words from `VOCAB` sets whose lesson is open, see `SPRINT_SETS`; best score in `S.sprint`). No band estimates here: those stay in the console.
- Charts and maps are inline SVG in a `<figure class="chart">` (styled by the page colours): `CHART1` (Task 1 bar chart, Week 4 homework) and the Lesson 7 map.
- Her progress is saved in her browser under `ielts-workbook-v1` (`ticks`, `scores`, `quiz`, `words`, `ans`, `gaps`, `steps`). Don't rename existing homework or quiz ids, or her ticks and scores are lost.

## Console structure (`console/index.html`)

- Look: same as her workbook (Spectral titles, Inter text, white, blue accent, minimal). Top bar of plain links: Home, Lessons ▾ (menu of all lessons), Calendar, Student, Guide.
- Lesson page: steps listed on the left (Before · The lesson · After and reference); the middle pane shows one thing at a time (`setView`: the current step, the Zoom setup, or one reference box); Error notes on the right (below the step under 1280 px). Under 900 px the step list folds into one line. The slim timer bar appears only when the big clock is scrolled out of view.
- Pages: Home (`#home`: next lesson by date, last lesson's notes), lessons `#s1`–`#s8`, Calendar (`#week`), Student (`#student`: all lessons including the first call `#s0`, starting level, lesson log, export/import), Guide (`#guide`).
- `LESSON_AT`: the same dates as the workbook (plus `0` for the first call). Home's next lesson is the first lesson that hasn't ended yet.
- `S`: sessions `{ n, week, title, theme, goal, stages, notes, audio, key, log }`. Session 0 is the first call (20 min). Lessons 1–8 follow the 90-minute template in `RHYTHM`: Goal 5 · Language 15 · The task 10 · Short practice 15 · Break 5 · Speaking 20 · Error clinic 10 · Quick check and homework 10. Use "Lesson" in all text, not "Session".
- Minutes can shift between stages for a lesson, but every lesson still totals 90. Lesson 1 sets them in its stages; Lessons 2–8 in `MINS[n]` (one number per stage). Rule of thumb at Band 4: listening practice and vocabulary steps run short; speaking runs short unless it has a second round (keep the minutes, add a retry); the error clinic and the first lessons' setup run long.
- Guide helpers: `gGoal`, `gListen`, `gClinic`, `gCheck` build the common guides.
- Teaching guides: `GUIDE[n][i]` is the minute-by-minute guide for stage i of lesson n, `{ t: [[from, to, text]], early, late }`, shown as a collapsible box above the Zoom setup, with the current minute highlighted while the timer runs. Rows must run from 0 to the stage's `m` with no gaps (the checks test it). `BREAK` carries its own. When a stage's minutes change, change its guide rows too.
- Answers, step by step (decided 11 Dec 2026): each step has a closed **Answers for this step** box with only that step's answers (`STEPANS[n][i]`), and each guide row where he asks her something has a closed **Her answer** line (`HER[n][i][from minute]`; helpers `gListen`, `gClinic`, `gCheck` carry their own as a 4th row item). Exact answers for short questions; a 3-sentence model at her level for speaking. An item starting with `#` pulls the answer-key paragraph with that bold label (`'#Quick check'`), so the full key under After and reference stays the only copy. When a guide row moves to another minute, move its `HER` entry too; the checks report answers that point at nothing. Console only, never in the workbook.
- Stage: `{ m, name, do, ask?, zoom?, errs?, l?, show?, play?, zs?, g? }`. `do` is shown as 2–4 numbered steps (split at sentences). `l` is the workbook lesson; `show` lists workbook section names separated by ` · ` and should match `<h4>` headings in that lesson (the first one becomes the section link). `play` lists audio ids whose Play buttons appear on that stage. 
- Zoom setup: every stage shows a **Zoom setup** panel (who shares: nobody / you share one window / computer audio only / she shares; what he has open, what she has open, what she sees, tips). It comes from `zsFor(stage, lesson)` by the kind of stage; a stage can set its own with `zs: { share, what, you, her, sees, tips }` (Lesson 1 does). `ZT` holds the reusable tips, `BEFORE` the "Before the lesson" checklist. Rule: he only ever shares the window with her workbook (or the slides), never his screen, so the console can't appear.
- Helpers: `Z` (Zoom reminders), `SPEAK`, `BREAK`, `CLINIC(n, extra)`, `CHECK(n, homework)`.
- `audio`: `{ id, title, lines: [[speaker, text]] }` or `{ id, title, items: [[shown, spoken]] }`, with `solo` / `once` flags. Pause/Resume, and click a script line to play from there.
- Recorded voices (ElevenLabs): one mp3 per script line or item in `console/audio/<id>-<NN>.mp3`, played from teach.english-hills.com. `REC` in the console lists the recorded tracks and how many files each has; a track not in `REC`, or a file that fails to load, falls back to the speech voices. Voices per speaker are set in `tools/audio_tracks.json` (British premade voices: George, Alice, Lily). To add or change a track: update the script in the console and in `tools/audio_tracks.json`, delete the old mp3s of that track, run `python3 tools/make_audio.py --key-file <key file> --only <id>` **on Maroine's Mac** (cloud sessions can't reach api.elevenlabs.io; his key is in his EH project), then update `REC`. Never commit the key (`.elevenlabs-key` is ignored).
- Timer: counts from the real clock and survives a reload (`ielts-console-timer-N`). No arrow-key shortcut; Space starts or pauses. Restart lesson is under More and asks first. Chime at zero; the browser tab title shows the countdown.
- Student page **Her progress**: starting level (`diag`) plus band checks he adds (doc `bands`, `{ checks: [{ label, date, Listening, Reading, Writing, Speaking }] }`), drawn as an overall-band line against the 6.0 target.
- Error notes: one row per mistake (sentence, code, optional correction), saved under `ielts-console-errs-N`. Copying warns once about rows without a code.
- `WB` is the workbook address. Teacher links add `?preview`; "Copy link for her" does not.
- `SLOTS` is Maroine's teaching week, shown on the Calendar page (Morocco time; China is +8 h). `kind`: `core` (works from China too), `extra` (Morocco only, short courses), `catchup` (only for moved lessons). To book a student, add `who: 'Name · course'` to the slot; to free it, remove `who`. Keep the rules shown under the calendar in mind: twice-weekly students take Wednesday + Saturday or Wednesday + Sunday, never Saturday + Sunday.
- Saving and voices: opened as the claude.ai page, it uses the claude.ai database and voices. Anywhere else (teach.english-hills.com, or the file), it opens on a login page (`#gate`) and shows nothing until he signs in; lessons then save to the English Hills website Supabase project (`qfdektgfjivrqsouteuh`), schema `ielts` (table `ielts.docs`), through the RPCs `ielts_list`, `ielts_put`, `ielts_whoami`. Only the user id in `ielts.settings` key `teacher_id` may use them. If the database can't be reached after an earlier sign-in, lessons save in that browser (`ielts-console-log`) and move to the database at the next sign-in. The Vercel login stays as the outer lock. Export log / Import log / Paste log move lessons between copies. Never use the admin-platform Supabase project for this.
- **Maroine teaches from the claude.ai copy** at https://claude.ai/artifact/Df7rv7b4Bb2Dz18EN1D43S. It does not update from git. After a console change is merged to `main`, republish that artifact from `console/index.html` (from a Claude chat with the artifact tools).

## How the lessons are designed (keep this when adding sessions)

- **English first, then the exam** (decided 10 Dec 2026): until she reaches a better level, most class time is general English; the exam share grows later (see `docs/context.md`).
- **Weekly pattern from Lesson 3:** Wednesday (odd lessons 3, 5, 7…) is an English lesson on the week's topic: warm-up, a speaking task, a short text or recording read for meaning, the language that came up (vocabulary, one grammar point), then the same task again. Sunday (even lessons 4, 6, 8…) is the exam lesson on the same topic: question types, exam practice, IELTS Speaking. Homework mixes "English for fun" (`w*-fun`) with exam practice.
- At Band 4, language comes before exam practice: vocabulary and grammar first, then the question type, then short practice.
- Short sections in class. Long timed practice (full reading passages, full essays) is homework, with the timer.
- Elicit, don't explain: every stage gives questions for him to ask her.
- Speaking feedback comes after she speaks, never during. Mistakes go into Error notes, then the error clinic, where she fixes them herself using the codes.
- Every lesson ends with a 5-question Quick check.

## Planned next

- Weeks 5–8, written after the level-check results from Sessions 1–2.
- When there are more students, this moves into the English Hills admin platform (student logins). Until then it stays separate.
