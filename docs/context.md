# Project background

Read this before working on the course. `CLAUDE.md` explains how the files are built; this page explains who it's for, what has been agreed, and why things are the way they are. Keep it up to date when something changes.

## Who's who

- **Maroine (teacher).** Co-founder of English Hills, a language centre in Casablanca. Experienced teacher, but this is his first IELTS student and his first time teaching online. He runs two businesses and travels to China; he's in Morocco until about March 2027. He wants 9–12 teaching hours a week in fixed slots that still work from China (see "My teaching week" in the console).
- **The student: Israa.** 17, preparing for **IELTS Academic** on the computer-delivered test. Level from the first call on 6 December 2026: **around Band 4–4.5** (speaking and reading only; Sessions 1–2 check listening and writing). Target: **6.0 in about 7 months** (around July 2027). Gets nervous about tests: the first call was framed as "a short chat", not "a test". Keep that tone.
- **Her mother, Madame Zemzami.** Pays and is the parent contact. Write to her in **French, formal (vous)**, short WhatsApp messages signed "Maroine". Write to the student in **simple, friendly English**.

## Schedule

- Lessons: **Wednesday 13:00–14:30 and Sunday 9:00–10:30, Morocco time** (China 21:00 and 17:00), on Zoom. First lesson: Wednesday 9 December 2026.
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
- **Her privacy:** she's a minor. No personal details on the public site. Nothing records or watches her without her mother's consent.
- **Zoom:** the AI meeting summary runs every lesson (she sees a notice). Cloud recording with Meeting coach only for Sessions 1–3, and only if her mother agrees. It's used to check Maroine's talk time. Claude can't join Zoom.
- **Lesson design** (see `CLAUDE.md`): language before exam practice at Band 4; short sections in class; long timed work as homework; elicit, don't explain; feedback after speaking; error clinic with codes; 5-question quick check each lesson.

## How a lesson runs

- **Before:** open the session in the console. In Zoom, start the meeting summary.
- **During:** she has her workbook open on her side. Maroine tells her which section to open (the console shows it). He never shares his console. For listening he shares only computer audio (Share Screen → Advanced → Computer audio). He types her mistakes in Error notes while she speaks; the error clinic happens in the Zoom chat.
- **After:** Save lesson in the console, then **Copy for her workbook**, paste into Claude Code, and the mistakes go into `workbook/mistakes.js` (see `CLAUDE.md`).
- **Homework:** her results reach Maroine on WhatsApp from her workbook. Essays go in her Writing journal (a Google Doc shared with her as Editor).

## Other materials (on claude.ai, not in this repo)

- Teaching console (claude.ai copy): https://claude.ai/artifact/Df7rv7b4Bb2Dz18EN1D43S
- Study plan: https://claude.ai/artifact/4WnmJQ754Biwu11atwThfG
- Teacher handbook: https://claude.ai/artifact/Kja8pDgvnyDS278FCWoEXa (still describes the older lesson structure)
- First-call slides: https://claude.ai/artifact/83S1cAnFLLNEW9d2QoSTHU
- Her Writing journal: https://docs.google.com/document/d/1YP24yEvf9g4r6FJ_tyWm9q-fn_j-3t1TNr4ZA6-2_-M/edit
- Book to use for mock tests: the official Cambridge IELTS Academic practice tests (homework refers to "Test 1").

## Next

- Weeks 5–8, written after the Session 1–2 results.
- Update the teacher handbook to the 90-minute template.
- Mock test at the end of the 3-month package (around early March 2027).
