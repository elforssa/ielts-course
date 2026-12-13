# Project background

Read this before working on the course. `CLAUDE.md` explains how the files are built; this page explains who it's for, what has been agreed, and why things are the way they are. Keep it up to date when something changes.

## Who's who

- **Maroine (teacher).** Co-founder of English Hills, a language centre in Casablanca. Experienced teacher, but this is his first IELTS student and his first time teaching online. He runs two businesses and travels to China; he's in Morocco until about March 2027. He wants 9–12 teaching hours a week in fixed slots that still work from China (see "My teaching week" in the console).
- **The student: Israa.** 15 (corrected 12 Dec 2026; earlier notes said 17), preparing for **IELTS Academic** on the computer-delivered test. Level from the first call on 6 December 2026: **around Band 4–4.5** (speaking and reading only; Sessions 1–2 check listening and writing). Target: **6.0 in about 7 months** (around July 2027). Gets nervous about tests: the first call was framed as "a short chat", not "a test". Keep that tone.
- **Her mother, Madame Zemzami.** Pays and is the parent contact. Write to her in **French, formal (vous)**, short WhatsApp messages signed "Maroine". Write to the student in **simple, friendly English**.

## Schedule

- Lessons: **Wednesday 13:30–15:00 and Sunday 9:00–10:30, Morocco time** (China 21:30 and 17:00), on Zoom. First lesson: Wednesday 9 December 2026. Wednesday was moved from 13:00 to 13:30 at her mother's request (8 December).
- Morocco is on GMT all year since 20 September 2026, so China is always 8 hours ahead.
- Session 0 was the first call (6 December). Sessions 1–2 are level checks; Sessions 3–8 are Weeks 2–4.

## What we've told the family (stay consistent)

- From 4–4.5 to 6.0 is 1.5–2 bands. A common rule of thumb is about 200 hours of guided study per band, so 6.0 in 7 months is realistic only with steady homework.
- Plan given to the mother: the whole 7 months, 2 × 90 minutes a week (about 55–60 sessions), plus about 45 minutes of personal work a day. Start with the 3-month package (24 sessions), run a mock test at the end, then add a lesson a week or move the exam date if needed.
- Quote DEV-2026-001 from English Hills SARL (valid until 22 December 2026): 1 month = 8 sessions, 12 h, 300 DH/h, 3 600 DH · 2 months = 16 sessions, 24 h, 280 DH/h, 6 720 DH · 3 months = 24 sessions, 36 h, 250 DH/h, 9 000 DH.
- Don't promise a band. Report progress with mock-test results.

## Decisions and why

- **Separate from the English Hills admin platform** until there are more students. Then the course moves into the platform, where students have their own logins.
- **Her link must not show "claude".** That's why the workbook lives on ielts.english-hills.com (Vercel) and the console stays private.
- **She only sees lessons already taught** (decided 8 December 2026). Each lesson has a release date in the workbook and appears on its lesson day; earlier lessons stay for revision. It keeps her focused; it is not a lock (the page source still holds everything, which is fine because there are no answer keys). If a lesson moves, change its date in both files.
- **Maroine teaches from teach.english-hills.com** (decided 12 December 2026). The claude.ai copy of the console (used from 8 December) is retired and no longer republished.
- **8 December 2026:** the console is also online at https://teach.english-hills.com (Vercel login), saving lessons to a private `ielts` area of the English Hills website database (Supabase), so he can move to it from the claude.ai copy. The console's "Her view on" picker shows the workbook as she sees it on any date.
- **10 December 2026 (after Lesson 1):** the Reading practice (her reading level check) moved to after Lesson 2, due before Lesson 3, because Maroine told her week 1 is an easy start. Typing practice is 10 minutes a week. Lesson 2 now starts with a numbers and time warm-up, teaches A-R-E before the Speaking test, has 2 Part 3 questions, and runs the first error clinic with her Lesson 1 sentences. Lesson 1 findings (from the Zoom transcript): Listening 4/9, Speaking about 4.0–4.5, teacher talk about 84%.
- **10 December 2026: English first, then the exam.** Maroine told her mother the course focuses on English until she reaches a better level, then shifts to IELTS exam focus. From Lesson 3 each week has one topic: **Wednesday is an English lesson** (a real task, a text or talk for meaning, the language she was missing, the task again; no exam questions) and **Sunday is an exam lesson on the same topic** (short exam tasks with the language she already has). Homework adds 20 minutes of English she enjoys, 3 times a week. Roughly two-thirds English until the March mock test, then more exam work; full mock tests and timed exam papers become the focus only when her English is around Band 5.
- **11 December 2026: course audit.** Everything in it was done except two items Maroine chose to skip: keep the claude.ai console copy (republish after console changes) and don't plan Weeks 5–12 yet. What changed:
  - **Her progress saves online** (her mother consented): a private link with a random key, sent once on WhatsApp. No name or email in the database; only the key's hash. Maroine sees her homework, scores and own mistakes on the console's Student page, and publishes her corrected mistakes and writing feedback from the console (no more pasting into Claude Code on the website copy).
  - **No Cambridge book:** she has none, so practice tests are the free British Council Academic tests (Listening, Reading) and the free familiarisation test for the computer screen.
  - **Typing:** keybr.com, 10 minutes a week, on her own (AZERTY) keyboard. Nobody knows yet which keyboard the test centre uses: ask them, then update her homework.
  - **One error log:** My mistakes in her workbook (clinic sentences plus mistakes she adds from homework). No table in the Writing journal.
  - **Band checks every 4 weeks:** starting level after Lesson 2 (13 Dec), then about 10 Jan and 7 Feb, then the mock test around 7 Mar. Same short check each time (free tests for Listening and Reading, one Task 2 essay, a short speaking test). They also feed a French update for her mother. IELTS's own guidance: up to half a band in about three months on average, so 1.5–2 bands in 7 months is ambitious; the checks show early whether the pace holds.
  - **Practice at home:** the lesson recordings are in her workbook (Listen again, with shadowing), and a "Your 45 minutes today" card gives the same four blocks every day, matching the 45 minutes the family was told.
  - **Writing feedback:** one good point, one or two things to work on, 2–4 sentences to rewrite, published to her workbook with the four criteria in plain words.
- **12 December 2026: goals she reaches, and lesson plans.** Maroine asked whether each lesson has a goal she reaches and can tell her parents about. Each lesson now has 2–3 “I can” goals: she picks the one that matters most at the start, ticks her own success list on the speaking or writing task, and ends by rating herself (Yes / Nearly / Not yet) and saying “Today I learned to… For example, I can say…”. My progress keeps the list (“Things I can do”) for her family; the console's message to her mother can quote it. The Quick check moved to homework. Every lesson also has a CELTA-style lesson plan in the console (aims, assumptions, anticipated problems, stages with aims, timing, interaction and procedure), aiming for under 40% teacher talk.
- **Her privacy:** she's a minor. No personal details on the public site. Nothing records or watches her without her mother's consent.
- **12 December 2026:** Lesson 2 has no writing (Maroine: she is 15, nervous about tests, and writing is her weak spot). It is a speaking lesson that feels like play: an opinion game, two truths and a lie (past simple), spot the mistake, a one-minute challenge, a speaking chat (Parts 1–3, never called a test on her side), the first clinic and the Quick check. The Week 1 essay homework is gone; writing starts with the Week 2 journal answers and the Lesson 6 paragraph. Her starting level is Listening, Reading and Speaking; her first Writing band comes from Band check 1 (about 10 January).
- **12 December 2026, later: Lesson 2 rebuilt input first.** Maroine felt the games-only version gave her nothing to speak from and asked too much of a second lesson. Lesson 2 now goes input → noticing → guided → freer on one skill, answering in 3 sentences (A-R-E): she hears and reads two students answer the same Part 1 questions, collects the phrases, builds her own answers with a frame, then plays the opinion game and has a short Part 1 chat. Two truths and a lie is gone (the past simple returns in Lesson 7); the one-minute challenge comes in Lesson 3 or 4, Part 2 in Lesson 4, Part 3 in Lesson 6. Her starting speaking band is an estimate from the Part 1 chat; the Scoring guide now has a Band 4 column. The “before” Part 2 recording moved to after Lesson 4.
- **13 December 2026: Lesson 2 taught.** Maroine found it the worst so far: the console's step numbers were not hers (the console counted the Break and the clinic, the workbook split some steps), so “go to step 8” sent them to different places; and it felt boring (the same 3 questions four times, teacher talk 79%, long silent prep). She spoke best in the games and the opinion game, and told him speaking is hard and she prefers reading and writing for now. The console now shows her step numbers and the checks fail if console and workbook steps differ. He told her: no homework until after Lesson 3, so the 4 tasks after Lesson 2 (Quick check 2, Reading practice, error log, “before” recording) are hidden from her (`off: true`). He wants all lessons replanned before Wednesday’s changes, because they still feel boring.
- **13 December 2026: new lesson template for all future lessons** (Maroine, after Lessons 1–2: too many activities, and console guides too long to follow live; she spoke most in games and opinions, least when filling a frame with examples from her life). Every lesson: warm-up game 10 · input with a job 20 · break 5 · catch the teacher 10 · main speaking task in two rounds 25 · she asks + one line + her number 10 · spare 10. Four activities per lesson. Grammar only from her own mistakes. Her answers can be real or invented. Planning is 1 minute with cameras on. In the console each step is a 3-line card (Say / Rules / Note), about 150 words for the whole lesson, no minute-by-minute timings. Lesson 3 is the first one built this way; Lessons 4–8 follow.
- **Zoom:** the AI meeting summary runs every lesson (she sees a notice). Cloud recording with Meeting coach only for Sessions 1–3, and only if her mother agrees. It's used to check Maroine's talk time. **10 December 2026:** her mother agreed to a Zoom transcript after every lesson; Maroine sends it to Claude to review the lesson and prepare the next one. Transcripts are never committed; only cleaned findings are kept. Claude can't join Zoom.
- **Lesson design** (see `CLAUDE.md`): language before exam practice at Band 4; short sections in class; long timed work as homework; elicit, don't explain; feedback after speaking; error clinic with codes; 5-question quick check each lesson.

## How a lesson runs

- **Before:** open the lesson in the console (Home shows the next one). In Zoom, start the meeting summary.
- **During:** she has her workbook open on her side; it opens on today's lesson. Maroine tells her which section to open (the console shows it, and "Copy link for her" gives a link straight to that section for the Zoom chat). He never shares his console. For listening he shares only computer audio (Share Screen → Advanced → Computer audio). He adds her mistakes in Error notes (right-hand column, one row each) while she speaks; the error clinic happens in the Zoom chat.
- **After:** open **Finish lesson** in the console and press **Save and publish to her workbook** (on teach.english-hills.com): her corrected mistakes appear in My mistakes. From the claude.ai copy: **Save and copy for her workbook**, paste into Claude Code, and the mistakes go into `workbook/mistakes.js` (see `CLAUDE.md`).
- **Homework:** shown under today's lesson, grouped by the lesson it follows. With her private link her results save online and show on the console's Student page; she can still send them on WhatsApp from her workbook. Essays go in her Writing journal (a Google Doc to share with her Google account as Editor; on 8 December 2026 it was not shared with anyone yet, and it must never be "anyone with the link").

## Other materials (on claude.ai, not in this repo)

- Teaching console (claude.ai copy, retired 12 Dec 2026, last updated with the audit changes): https://claude.ai/artifact/Df7rv7b4Bb2Dz18EN1D43S
- Study plan: https://claude.ai/artifact/4WnmJQ754Biwu11atwThfG
- Teacher handbook: https://claude.ai/artifact/Kja8pDgvnyDS278FCWoEXa (still describes the older lesson structure)
- First-call slides: https://claude.ai/artifact/83S1cAnFLLNEW9d2QoSTHU
- Her Writing journal: https://docs.google.com/document/d/1YP24yEvf9g4r6FJ_tyWm9q-fn_j-3t1TNr4ZA6-2_-M/edit
- Practice tests: she has no Cambridge book (11 Dec 2026). Homework uses the free British Council Academic practice tests: https://takeielts.britishcouncil.org/prepare/ielts-free-practice-mock-tests/academic

## Next

- Weeks 5–8, written after the Session 1–2 results.
- Update the teacher handbook to the 90-minute template.
- Mock test at the end of the 3-month package (around early March 2027).
