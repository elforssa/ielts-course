# IELTS course: 1-to-1 IELTS Academic preparation on Zoom

Maroine teaches one student (15, IELTS Academic, starting around Band 4–4.5, target 6.0, two 90-minute Zoom lessons a week). This repo holds her workbook and his teaching console. He works on it after each lesson.

**Read `docs/context.md` first**: who the student and her parent are, the schedule, what the family has been told, and the decisions behind this setup. Update it when any of that changes.

## What is where

| Path | What it is | Who sees it |
|---|---|---|
| `workbook/index.html` | Her workbook: today's lesson and homework, earlier lessons, My mistakes | Public at https://ielts.english-hills.com (`?preview` shows every lesson) |
| `workbook/mistakes.js` | Her corrected mistakes (the My mistakes tab) | Public |
| `workbook/vercel.json` | Tells search engines not to index the site | |
| `workbook/audio/` | Copies of the lesson recordings for Listen again (made by `tools/workbook_audio.py`) | Public |
| `db/` | The SQL behind saving her progress online (already applied; for reference) | |
| `console/index.html` | Teacher console: lesson plans, timers, answer keys, audio, lesson log | Maroine only, at https://teach.english-hills.com behind Vercel login. **Never serve or link it from the workbook site.** |
| `tests/check_pages.py` | Browser checks for both pages | |

Deploys (team `english-hills-projects`, every push to `main`, no build step):
- `ielts-course`: root directory `workbook`, public at ielts.english-hills.com. Only `workbook/` is served.
- `ielts-console`: root directory `console`, at teach.english-hills.com, with Vercel Authentication on every URL (only team members get in).

## Rules

- **She is a minor and the workbook is public.** No names, phone numbers, school names or other personal details anywhere under `workbook/`. When adding her mistakes, keep her sentence but remove anything that identifies her or her family.
- **No answer keys in the workbook.** Self-marking quizzes are fine: answers appear only after "Check my answers". Keys, models and teacher notes live in the console. Scripts of lesson recordings are fine once the lesson has ended (Listen again shows them after one full listen).
- **Her progress online** (decided 11 Dec 2026, her mother consented): only through `ielts_student_sync` with the random key in her private link. Never add her name, email or any account to the database; the student row is labelled `Student 1`. Don't loosen the RLS or grants on `ielts.students`.
- Each page is one self-contained HTML file: no framework, no build, no new external scripts (Google Fonts only).
- Workbook text is plain English for a Band 4 student. Short sentences.
- In JS strings use single quotes, and typographic apostrophes and quotes inside the text (’ “ ”) so they never break the string.
- She may use a phone: everything must work at 390 px wide.
- Run `python tests/check_pages.py` before every commit. It must print `All checks passed.`

## The usual request: after a lesson

On teach.english-hills.com he now publishes her mistakes himself (**Save and publish to her workbook** in Finish lesson, or **Publish to her workbook** in Error notes); they reach her My mistakes through the database. Rows need a code and a correct version. From the claude.ai copy he still pastes lines copied with **Save and copy for her workbook** or **Copy for her workbook**, like:

```
  { lesson: 3, date: '9 Dec', wrong: 'I am agree with you.', code: 'Ag', right: '' },
```

1. Append them to `window.MISTAKES` in `workbook/mistakes.js`.
2. Fill each empty `right` with a correct, natural sentence that changes as little as possible of what she said. Check the code fits the mistake (codes: T tense, Ag agreement, WF word form, WW wrong word, A a/an/the, ^ missing word, WO word order, Sp spelling, P punctuation, Pr pronunciation, ? unclear) and fix it if not.
3. Remove personal details (see Rules).
4. Run the checks, commit (`Lesson 3 mistakes`), push. Tell him it's live in about a minute and she just needs to refresh.

Entries without a `right` sentence are hidden in the workbook. `after: N` hides an entry until Lesson N has ended (used for Lesson 1 sentences fixed in the Lesson 2 clinic). A sentence both in `mistakes.js` and published from the console shows once.

## Workbook structure (`workbook/index.html`)

- `LESSON_AT`: the date and time of each lesson, Morocco time (`'2026-12-16 13:00'`). A lesson appears from the start of its lesson day; a lesson with no date stays hidden. **The console has the same `LESSON_AT`: when a lesson moves, change both.** `?preview` in the address shows every lesson (for Maroine only; the console's "Open in her workbook" buttons use it). `?date=2026-12-16` (or `?date=2026-12-16T13:00`) shows exactly what she sees on that date; the console's "Her view on" picker on Home uses it.
- Layout (both computer and phone, minimal): a top bar (Today, Earlier lessons, My mistakes, Writing journal). On a computer, two panes: the list on the left (the lesson’s steps, then its week’s homework, with ticks and “Send my homework to my teacher”), and one thing at a time on the right (the lesson’s start card, one step, or one homework task). On a phone (under 900 px) the list is the home screen and an item opens full screen with a back link. Each `<h4>` section of a lesson is one step, with Back / Next; Next marks it done (saved under `steps`). A homework task page shows its help as numbered steps, the timer, the text (beside the questions on a wide screen, folded on a phone) and Previous / Next. Future lessons, weeks and tasks never appear; a link to one goes back to Today.
- Routes: `#today`, `#earlier`, `#mistakes`, `#codes`, `#own`, `#listen`, `#listen/track-id`, `#writing`, `#progress`, `#sprint`, `#cando`, `#homework`, `#weekN`, `#lessonN`, `#lessonN/section-slug` (opens the step whose `<h4>` slug matches best), `#task/homework-id`. `#weekN` for a past week opens its first task. With `?preview`, Earlier lessons becomes All lessons (every lesson, marked Today / Opens …).
- **Your 45 minutes today** (`routineHTML`): on Today (in the list on a phone, under the start card on a computer), the same four blocks every day: listen 10, words 10, the next homework 20, My mistakes 5. On a lesson day only My mistakes. Ticks saved per day under `daily` (last 14 days).
- **Listen again** (`#listen`): `LISTEN` is generated by `tools/workbook_audio.py` from `tools/audio_tracks.json` (its `HOME` list says which tracks, their lesson and step). A recording opens when its lesson has ended; the lesson step shows a "Listen again at home" button. Play, Line by line (shadowing), Slower; the script appears after one full listen (`heard`).
- **How your writing is marked** (`#writing`): `CRITERIA` in plain words, then the writing feedback her teacher published (good / work on / sentences to rewrite; her rewrites saved under `rewrites`). Homework items with `writing: true` link to it.
- **My mistakes** is her one error log: clinic sentences (from `mistakes.js` and published from the console) plus her own homework mistakes (`own`, the "Add my own mistake" form).
- `VOCAB.{edu, free, tech, exam}`: `[word, French, example]`, shown as tap-to-reveal cards (a sideways swipe row on a phone).
- `LESSONS`: `{ n, week, title, html }`. Sections are `<h4>` headings, and each one becomes a step, so start the html with an `<h4>` and keep steps short. Put a label after the heading text: `<span class="where">On paper</span>`, `In your journal`, `Out loud`, or `<span class="where here">Type here</span>`. `<span class="blank"></span>` becomes a box she can type in (saved). The first step is `Today’s goal` with `<div class="cando" data-cando="N"></div>`; the last step is `What I learned today` with `<div class="learned" data-learned="N"></div>`. Speaking and writing steps carry `<div class="success" data-success="id"></div>`.
- **Goals she reaches** (decided 12 Dec 2026): `CANDO[n]` is 2–3 “I can” lines per lesson. On the goal step she taps the one that matters most to her (or types her own); at the end, “What I learned today” has her rate each line Yes / Nearly / Not yet and say, then type, “Today I learned to… For example, I can say…”. `SUCCESS[id]` is the success list she ticks herself on a production step. All saved under `can` (`lN:pick`, `lN:own`, `lN:r0`…, `lN:ro`, `lN:learned`, `lN:example`, `ok:id:i`). **The console has the same `CANDO`: change both** (the checks compare them).
- The Quick check is homework now: each week's `HW` starts with `{ id: 'wW-qcN', type: 'quiz', quiz: 'q-lN' }` (same quiz ids, so earlier scores stay).
- `QUIZ` and `LQUIZ`: an item with `opts` and `a` (index) is multiple choice; an item with `a` as an array of accepted answers is typed (matching ignores case, accents and final punctuation). A quiz is not marked until she has answered something; the best score is kept; answers are saved as she goes.
- `HW[week]`: items with `after` (the lesson it follows; it appears when that lesson opens and is grouped under "After Lesson N") and type `tick`, `score` (`max`), `quiz` (`quiz` id) or `words`; optional `help`, `link` (Writing journal, opens in a new tab), `url` + `go` (an outside site, e.g. keybr.com or `FREE.listening`), `page` (a workbook page, e.g. `mistakes`), `writing` (links the marking checklist), `mins` (timer), `text` (HTML shown with the item; with a quiz it sits beside the questions on a computer). She has no Cambridge book: practice tests are the free British Council ones (`FREE`). In the checklist a label's final `(…)` is shown as the small grey line under it, so put the time there: `Reading practice: “X” (20 minutes, before Lesson 2)`. A `help` with two or more sentences is shown as numbered steps.
- Timers keep running across tabs and reloads (`ielts-workbook-timers`), show in a bar at the top, and chime and vibrate at zero.
- `WEEKS[n].theme`. To add Week 5: add `WEEKS[5]`, lessons with `week: 5`, `HW[5]` with `after`, and their dates in `LESSON_AT` (both files). Nothing else to change.
- `CODES`: the correction codes (the same list is in the console).
- **My progress** (`#progress`, linked from each lesson's home): **Things I can do** first (`#cando`: every open lesson's “I can” lines with her own rating and her “Today I learned…” sentence, newest first, for her family), then her Quick check and homework scores as bars, from her own browser, plus the **60-second word sprint** (`#sprint`: French meaning shown, she types the English word; words from `VOCAB` sets whose lesson is open, see `SPRINT_SETS`; best score in `S.sprint`). No band estimates here: those stay in the console.
- Charts and maps are inline SVG in a `<figure class="chart">` (styled by the page colours): `CHART1` (Task 1 bar chart, Week 4 homework) and the Lesson 7 map.
- Her progress is saved in her browser under `ielts-workbook-v1` (`ticks`, `scores`, `quiz`, `words`, `ans`, `gaps`, `steps`, `sprint`, `heard`, `daily`, `own`, `rewrites`, `can`, `fbseen`, `_t` = last change). Don't rename existing homework or quiz ids, or her ticks and scores are lost.
- **Saved online:** her private link `https://ielts.english-hills.com/?k=<32 hex>` (made in the console, Student page) stores the key under `ielts-workbook-key` and removes it from the address. Then `cloudStart` merges the database copy with the browser copy (`mergeS`: everything from both, newer wins on conflicts) and `save()` pushes 2.5 s after each change (and when the tab hides). The same call returns the mistakes and feedback the teacher published (`PUB`). `?preview` and `?date=` never sync. The footer (`#savenote`) says where her work is saved.

## Console structure (`console/index.html`)

- Look: same as her workbook (Spectral titles, Inter text, white, blue accent, minimal). Top bar of plain links: Home, Lessons ▾ (menu of all lessons), Calendar, Student, Guide.
- Lesson page: steps listed on the left (Before · The lesson · After and reference); the middle pane shows one thing at a time (`setView`: the current step, the Zoom setup, or one reference box); Error notes on the right (below the step under 1280 px). Under 900 px the step list folds into one line. The slim timer bar appears only when the big clock is scrolled out of view.
- Pages: Home (`#home`: next lesson by date, last lesson's notes), lessons `#s1`–`#s8`, Calendar (`#week`), Student (`#student`: all lessons including the first call `#s0`, starting level, lesson log, export/import), Guide (`#guide`).
- `LESSON_AT`: the same dates as the workbook (plus `0` for the first call). Home's next lesson is the first lesson that hasn't ended yet.
- `S`: sessions `{ n, week, title, theme, goal, stages, notes, audio, key, log }`. Session 0 is the first call (20 min). Lessons 1–8 follow the 90-minute template in `RHYTHM`: Goal 5 · Language 15 · The task 10 · Short practice 15 · Break 5 · Speaking 20 · Error clinic 10 · Today I learned and homework 10. Use "Lesson" in all text, not "Session".
- Minutes can shift between stages for a lesson, but every lesson still totals 90. Lesson 1 sets them in its stages; Lessons 2–8 in `MINS[n]` (one number per stage). Rule of thumb at Band 4: listening practice and vocabulary steps run short; speaking runs short unless it has a second round (keep the minutes, add a retry); the error clinic and the first lessons' setup run long.
- Guide helpers: `gGoal`, `gListen`, `gClinic`, `gCheck` build the common guides.
- Teaching guides: `GUIDE[n][i]` is the minute-by-minute guide for stage i of lesson n, `{ t: [[from, to, text]], early, late }`, shown as a collapsible box above the Zoom setup, with the current minute highlighted while the timer runs. Rows must run from 0 to the stage's `m` with no gaps (the checks test it). `BREAK` carries its own. When a stage's minutes change, change its guide rows too.
- Answers, step by step (decided 11 Dec 2026): each step has a closed **Answers for this step** box with only that step's answers (`STEPANS[n][i]`), and each guide row where he asks her something has a closed **Her answer** line (`HER[n][i][from minute]`; helpers `gListen`, `gClinic`, `gCheck` carry their own as a 4th row item). Exact answers for short questions; a 3-sentence model at her level for speaking. An item starting with `#` pulls the answer-key paragraph with that bold label (`'#Quick check'`), so the full key under After and reference stays the only copy. When a guide row moves to another minute, move its `HER` entry too; the checks report answers that point at nothing. Console only, never in the workbook.
- Stage: `{ m, name, do, ask?, zoom?, errs?, l?, show?, play?, zs?, g? }`. `do` is shown as 2–4 numbered steps (split at sentences). `l` is the workbook lesson; `show` lists workbook section names separated by ` · ` and should match `<h4>` headings in that lesson (the first one becomes the section link). `play` lists audio ids whose Play buttons appear on that stage. 
- Zoom setup: every stage shows a **Zoom setup** panel (who shares: nobody / you share one window / computer audio only / she shares; what he has open, what she has open, what she sees, tips). It comes from `zsFor(stage, lesson)` by the kind of stage; a stage can set its own with `zs: { share, what, you, her, sees, tips }` (Lesson 1 does). `ZT` holds the reusable tips, `BEFORE` the "Before the lesson" checklist. Rule: he only ever shares the window with her workbook (or the slides), never his screen, so the console can't appear.
- Helpers: `Z` (Zoom reminders), `SPEAK`, `BREAK`, `CLINIC(n, extra)`, `CHECK(n, homework)` (the last step: she rates her “I can” lines and says what she learned; `gCheck(m, hw, next, herSentence)` builds its guide).
- **Lesson plans** (CELTA style, decided 12 Dec 2026): “Lesson plan” under Before on every lesson page (`planHTML`), printable. `PLANS[n]`: main aim, subsidiary aims, assumptions, anticipated problems and solutions, and `st` (one `[stage aim, interaction]` per stage, or `'G'` / `'B'` / `'C'` / `'Q'` for the goal, break, clinic and last step, see `PLAN_KIND`). “By the end she can” comes from `CANDO`; the procedure column is the stage's teaching guide, so plan and guide never differ. When you add or remove a stage, update `PLANS[n].st` (the checks count them).
- Student-centred rules in every lesson: she picks her goal, ticks her own success list (step in only if she is far off), the clinic uses sentences she said that day, teacher talk under 40%, and the lesson ends on her “Today I learned…” sentence.
- `audio`: `{ id, title, lines: [[speaker, text]] }` or `{ id, title, items: [[shown, spoken]] }`, with `solo` / `once` flags. Pause/Resume, and click a script line to play from there.
- Recorded voices (ElevenLabs): one mp3 per script line or item in `console/audio/<id>-<NN>.mp3`, played from teach.english-hills.com. `REC` in the console lists the recorded tracks and how many files each has; a track not in `REC`, or a file that fails to load, falls back to the speech voices. Voices per speaker are set in `tools/audio_tracks.json` (British premade voices: George, Alice, Lily). To add or change a track: update the script in the console and in `tools/audio_tracks.json`, delete the old mp3s of that track, run `python3 tools/make_audio.py --key-file <key file> --only <id>` **on Maroine's Mac** (cloud sessions can't reach api.elevenlabs.io; his key is in his EH project), then update `REC`, then run `python3 tools/workbook_audio.py` so her workbook gets the same recordings. Never commit the key (`.elevenlabs-key` is ignored).
- Timer: counts from the real clock and survives a reload (`ielts-console-timer-N`). No arrow-key shortcut; Space starts or pauses. Restart lesson is under More and asks first. Chime at zero; the browser tab title shows the countdown.
- Student page **Her progress**: starting level (`diag`) plus band checks he adds (doc `bands`, `{ checks: [{ label, date, Listening, Reading, Writing, Speaking }] }`), drawn as an overall-band line against the 6.0 target.
- Error notes: one row per mistake (sentence, code, optional correction), saved under `ielts-console-errs-N`. Enter starts a new row; a code chip sets the code on the row with the blue border. Copying warns once about rows without a code. **Publish to her workbook** (signed in on the website) writes the rows with a code and a correction to `ielts.docs` collection `mistakes`, id `sN` (replacing that lesson's earlier publish); the claude.ai copy keeps **Copy for her workbook**.
- Layout under 1280 px (a laptop with Zoom beside it): the step list folds into one line and Error notes stays beside the step; under 600 px one column.
- **Only now** (`FOCUS`, saved as `ielts-console-focus`): while the clock runs, the step shows only the current guide row (`#snow`, with Her answer and the next row); "Show the whole step" turns it off.
- `say` on a stage overrides the generic "Words to use" box (`sayFor`), so a step's own timings and microphone rules never clash with it.
- `BEFORE` is what he checks before every lesson; `ONCE` (Zoom settings, her side) is folded under it from Lesson 2 and shown on the Guide page.
- Student page: **Her workbook** (her saved progress via `ielts_student_list`, including what she says she can do: her ratings and “Today I learned…” sentences, which `momDraft` quotes; **Make her private link** via `ielts_student_link`, which replaces the old link), **Writing feedback** (publishes to collection `feedback`: task, date, good, focus, rewrite[]; "Remove" sets `hidden`), **Band checks every 4 weeks** (`BANDPLAN`, `FREE_TESTS`; Home shows a reminder from 7 days before), and **Message to her mother** (`momDraft`, French, never a promised band).
- Database functions (website Supabase, see `db/`): teacher-only `ielts_list`, `ielts_put`, `ielts_whoami`, `ielts_student_link`, `ielts_student_list`; her workbook calls only `ielts_student_sync(p_key, p_data)`.
- `WB` is the workbook address. Teacher links add `?preview`; "Copy link for her" does not.
- `SLOTS` is Maroine's teaching week, shown on the Calendar page (Morocco time; China is +8 h). `kind`: `core` (works from China too), `extra` (Morocco only, short courses), `catchup` (only for moved lessons). To book a student, add `who: 'Name · course'` to the slot; to free it, remove `who`. Keep the rules shown under the calendar in mind: twice-weekly students take Wednesday + Saturday or Wednesday + Sunday, never Saturday + Sunday.
- Saving and voices: opened as the claude.ai page, it uses the claude.ai database and voices. Anywhere else (teach.english-hills.com, or the file), it opens on a login page (`#gate`) and shows nothing until he signs in; lessons then save to the English Hills website Supabase project (`qfdektgfjivrqsouteuh`), schema `ielts` (table `ielts.docs`), through the RPCs `ielts_list`, `ielts_put`, `ielts_whoami`. Only the user id in `ielts.settings` key `teacher_id` may use them. If the database can't be reached after an earlier sign-in, lessons save in that browser (`ielts-console-log`) and move to the database at the next sign-in. The Vercel login stays as the outer lock. Export log / Import log / Paste log move lessons between copies. Never use the admin-platform Supabase project for this.
- **Maroine teaches from teach.english-hills.com**, which updates by itself after every merge to `main`. The old claude.ai copy (https://claude.ai/artifact/Df7rv7b4Bb2Dz18EN1D43S) was retired on 12 Dec 2026: don't republish it. Its code path (claude.ai database, **Copy for her workbook**) still works if it is ever opened.

## How the lessons are designed (keep this when adding sessions)

- **English first, then the exam** (decided 10 Dec 2026): until she reaches a better level, most class time is general English; the exam share grows later (see `docs/context.md`).
- **Weekly pattern from Lesson 3:** Wednesday (odd lessons 3, 5, 7…) is an English lesson on the week's topic: warm-up, a speaking task, a short text or recording read for meaning, the language that came up (vocabulary, one grammar point), then the same task again. Sunday (even lessons 4, 6, 8…) is the exam lesson on the same topic: question types, exam practice, IELTS Speaking. Homework mixes "English for fun" (`w*-fun`) with exam practice.
- At Band 4, language comes before exam practice: vocabulary and grammar first, then the question type, then short practice.
- Short sections in class. Long timed practice (full reading passages, full essays) is homework, with the timer.
- Elicit, don't explain: every stage gives questions for him to ask her.
- Speaking feedback comes after she speaks, never during. Mistakes go into Error notes, then the error clinic, where she fixes them herself using the codes.
- Every lesson starts with “I can” goals she picks from and ends with “What I learned today”: she rates herself and says what she learned with an example. The 5-question Quick check is the first homework item.
- Every speaking or writing task has a success list she ticks herself.

## Planned next

- Weeks 5–8, written after the level-check results from Sessions 1–2.
- When there are more students, this moves into the English Hills admin platform (student logins). Until then it stays separate.
