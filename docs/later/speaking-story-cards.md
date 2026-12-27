# Speaking lesson: story cards (saved for Lesson 7)

**Used:** Lesson 7 (30 December 2026) has a new version of the story cards, about things that went wrong. This file keeps the older school version.

This was Lesson 3 (“English: school life”) from PR 25, merged 13 Dec 2026. On 14 Dec 2026 Lesson 3 became a reading lesson, and this speaking version moves to Lesson 7 (speaking is Lesson 7's main skill in the rotation, see `docs/context.md`). The topic is school; change it to Lesson 7's topic (technology) when you build it, or keep school if he prefers.

Everything below is copied exactly from the code at commit 72d4232, so it can be pasted back.

## Lesson goal and "I can" lines

- Goal: By the end, she tells a school story in the past (had, went, didn’t…) and talks longer in her last round than her first. Second aim: she defends an opinion with a reason or a fact.
- I can ask questions to find the lie, and tell my own two truths and a lie.
- I can say what I’d steal from a school in Finland, and defend it.
- I can tell a school story in the past and talk longer the second time.

## Stages (90 minutes)

Two truths and a lie 10 · Finland: steal or skip 20 · Break 5 · Catch the teacher 10 · Story cards: beat your time 25 · Spare: would you rather 10 · Your questions, then one line 10.

## Console code (stages, cards, answer key, plan, answers)

```js
{ n:3, week:2, title:'English: school life', theme:'Education', kind:'English',
  goal:'By the end, she tells a school story in the past (had, went, didn’t…) and talks longer in her last round than her first. Second aim: she defends an opinion with a reason or a fact.',
  stages:[
    {m:10, name:'Two truths and a lie: school', do:'She taps her “I can” line. You say 3 short sentences about your school days, one is a lie. She asks 3 questions and guesses. Then she does the same and you guess.', ask:['Did you…? Where did you…? Why did you…?','Which one is the lie?'], errs:true, l:3, show:'Two truths and a lie: school'},
    {m:20, name:'Finland: steal or skip', do:'She guesses: a longer or shorter day than hers? She has 6 minutes to read and type 3 things to steal and 1 to skip. She presents; you play a strict parent who says no, and she defends. Then she is the parent for her skip.', ask:['Longer or shorter than your day?','What would you steal? Why?','And what would you never want?'], errs:true, zs:{ share:'none', you:'The console with the Finland facts in the answer key.', her:'Her workbook at “Finland: steal or skip”.', sees:'Your face. Nothing shared.', tips:['6 minutes to read and type, cameras on, microphone on so she can ask a word.', 'Say no to everything, kindly. Lose on purpose when her argument is good.'] }, l:3, show:'Finland: steal or skip'},
    BREAK,
    {m:10, name:'Catch the teacher', do:'You read your “school days” story with her Lesson 2 mistakes in it. She stops you at each mistake and fixes it. Last, she finds the rule: a finished time takes the past.', ask:['Stop me when you hear a mistake.','Why “had”, not “did”?'], errs:true, l:3, show:'Catch the teacher'},
    {m:25, name:'Story cards: beat your time', do:'Three rounds, a new card each. Round 1: she tells it (her starting time). Round 2: she uses the 2 phrases you gave her and beats her time. Round 3: true or invented? She tells it, you guess; 1 point if she fools you.', ask:['What happened next?','How did you feel?'], errs:true, l:3, show:'Story cards: beat your time'},
    {m:10, name:'Spare: would you rather', do:'Only if you have time; otherwise go straight to the last step. Three school choices: she picks one side and says why, then asks you one.', ask:['Short days or long holidays?','No homework or no exams?','A uniform or no uniform?']},
    {m:10, name:'Your questions, then one line', do:'She asks you 3 questions about your school days. Then she rates her “I can” lines and says her “Today I can…” line. You tell her her longest turn today, against Lesson 2.', ask:['Your turn: 3 questions about my school days.','What can you do today that you couldn’t on Sunday?'], zoom:Z.end, l:3, show:'Your questions, then one line'}
  ],
  notes:['Four activities only. Every step is a game with points, and her answers can be real or invented.','Cards, not scripts: each step has one thing to say, the rules, and one note.','Planning is 1 minute, cameras on. No silent blocks.','Grammar comes only from her own mistakes (Catch the teacher). Time her longest turn: Lesson 2 was 58 words, about 30 seconds.'],
  audio:[],
  key:`<p><b>Two truths and a lie (yours):</b> use 2 real facts from your school days and 1 lie. Ideas, if they are true for you: “My favourite subject at school was English.” · “I went to the UK to study English.” · “I was never late for school.” Lie (default): “I had a teacher from Japan.” If she asks about the lie: “She taught us art. Her name was Ms Sato. She was very strict.” Answer: the teacher from Japan is the lie. Spare lies if it goes fast: “I changed school 5 times.” · “I won a prize for the best student in Casablanca.”</p>
<p><b>Two truths and a lie (hers):</b> if she freezes, give a starter: “When I was 10, I…” · “At school I once…” · “My best friend at school…”. Your 3 questions to her: “When was that?” · “Who was with you?” · “How did you feel?” Her questions should use “did”: “Did you…?”, not “You did…?”</p>
<p><b>Finland guess:</b> shorter: about 8.30 or 9 to 2 o’clock.</p>
<p><b>Finland facts:</b> school starts at 7 · about 8.30 or 9 to 2 · a 15-minute break after every 45-minute lesson, outside even in winter · free lunch · about half an hour of homework a day · no national exams until about 18 · some parents want more homework. If she’s stuck after reading: “I’d steal the ___ because ___.”</p>
<p><b>Finland words she may ask:</b> secondary school = middle + high school · national exams = exams for the whole country · progress = how much you improve · international tests = tests in many countries.</p>
<p><b>Finland spare question:</b> “What’s one thing you’d change in your own school? Why?”</p>
<p><b>Strict parent:</b> give her the point when she uses a reason or a fact from the text. Her “skip”: ask “Why not?”, then swap roles: she is the parent and you defend it.</p>
<div class="scroll"><table class="stack"><thead><tr><th>Her idea</th><th>You say</th><th>A good answer</th></tr></thead><tbody>
<tr><td>Free lunch</td><td>“Free? Who pays? The school has no money.”</td><td>“The government pays, and hungry students can’t learn.”</td></tr>
<tr><td>Finish at 2</td><td>“No! Students need more hours.”</td><td>“Finnish students finish at 2 and still do well in international tests.”</td></tr>
<tr><td>A break after every lesson</td><td>“15 minutes after every lesson? They’ll only play.”</td><td>“After a break we focus better. The text says children learn better when they rest.”</td></tr>
<tr><td>Half an hour of homework</td><td>“Half an hour? My child needs 3 hours!”</td><td>“Too much homework makes students tired, and Finnish students still do well.”</td></tr>
<tr><td>No exams until 18</td><td>“No exams? How do teachers know who is good?”</td><td>“Teachers check progress in class every day.”</td></tr>
<tr><td>Start school at 7</td><td>“Seven is too late!”</td><td>“Young children need to play first.”</td></tr>
<tr><td>Outside in winter</td><td>“In winter? They’ll get sick!”</td><td>“Fresh air is good, and they wear warm clothes.”</td></tr>
</tbody></table></div>
<p><b>Catch the teacher (the story to read):</b> “Last summer I did an accident on my bike. At school I don’t enjoy English, because my teacher make me hate it. Students today are addicts. They do everything in their phone. I like my town because it’s peace. And my new phone is more little than my old one.”</p>
<p><b>Catch the teacher (answers):</b> did → had · don’t enjoy → didn’t enjoy · make → made · addicts → addicted · in → on · peace → peaceful · more little → smaller. Rule: a finished time = the past (had, went, didn’t enjoy, made).</p>
<p><b>Catch the teacher (hints):</b> one hint per mistake, only if she misses it; then read the sentence again. did an accident → had: “We don’t ‘do’ an accident. Which verb?” · don’t enjoy → didn’t enjoy: “Is my school time now or finished?” · make → made: “Finished time again.” · addicts → addicted: “An addict is a person. Students are…?” · in their phone → on: “In or on a phone?” · peace → peaceful: “Peace is a noun. The adjective?” · more little → smaller: “One word with -er.”</p>
<p><b>Catch the teacher (correct story, read it at the end):</b> “Last summer I had an accident on my bike. At school I didn’t enjoy English, because my teacher made me hate it. Students today are addicted. They do everything on their phone. I like my town because it’s peaceful. And my new phone is smaller than my old one.”</p>
<p><b>Story cards:</b> A a teacher you remember · B your best day at school · C a day something went wrong at school. Three rounds, a new card each, about 7 minutes a round: 30 seconds to pick, 1 minute of notes, she talks, 2 follow-ups, 2 phrases back. Round 1: she tells it (her starting time). Round 2: she uses the 2 phrases you gave her. Round 3: true or invented? You guess if it really happened; 1 point if she fools you. Her notes each round: when · where · who · what happened · how you felt. Timing: start when she starts; stop after 5 seconds of silence.</p>
<p><b>Story cards (models):</b> use one only if she asks for an example or freezes. A: “In primary school I had a teacher called Mr Amine. He was funny and he never shouted. One day I forgot my homework, but he didn’t get angry. He said, ‘Bring it tomorrow.’ I felt happy, and I worked harder in his class.” · B: “My best day at school was the last day of primary school. We didn’t have lessons. We played football and ate cake in the classroom. My teacher gave everyone a small card with a message. Mine said, ‘You will go far.’ I still have it.” · C: “One day in high school I forgot my bag at home. I didn’t have my books or my homework. The teacher was angry and I felt embarrassed. At break my friend shared his books with me. In the end it was OK, and I never forgot my bag again.”</p>
<p><b>Story cards (follow-ups):</b> A “What did you learn from this teacher?” · “Is he or she still a teacher?” · B “Who was with you?” · “What was the best moment?” · C “What did you do then?” · “What did you learn?”</p>
<p><b>Story cards (phrases to give back):</b> pick 2 that fit her story: “I’ll never forget…” · “At first…, but then…” · “In the end…” · “I felt proud / embarrassed / nervous.” · “Everyone laughed.”</p>
<p><b>Would you rather:</b> your answers. Short days or long holidays: “Long holidays, because I can travel and see my family.” · No homework or no exams: “No exams, because exams make students stressed. Homework helps you practise.” · Uniform or no uniform: “A uniform, because in the morning you don’t choose clothes.” Extra questions: A strict teacher or a funny teacher? · Study online or at school? · Study with music or in silence?</p>
<p><b>Homework:</b> one series episode with English subtitles + 3 phrases · a 1-minute voice note on the card she didn’t pick · fix the missed sentences in My mistakes.</p>`,  log:['Two truths and a lie: her points','Story cards: rounds 1, 2, 3 (seconds)','True or invented: did she fool you?','Her longest turn (seconds)','Your talk time % (transcript)'] },

// GUIDE[3] (step cards)
3: [
  Object.assign(card(10, '“Same game as Sunday, about school. I go first.”', '2 min hello + her “I can” line · 4 min your round: 2 truths + 1 lie, she asks 3 questions, guesses · 1 min she types her 3 · 3 min her round, you ask 3. 1 point per right guess.', 'Your sentences, her starters and your questions are in the key.', ['#Two truths and a lie (yours)', '#Two truths and a lie (hers)']), { early:'A second round with the spare lies (key).' }),
  card(20, '“Find 3 things you’d steal for your school, and 1 you’d never want.”', '1 min guess · 6 min read and type · 8 min strict parent · 2 min her skip (swap roles) · 3 min spare: “What’s one thing you’d change in your own school? Why?” 1 point per reason or fact from the text.', 'Lose on purpose to good arguments.', ['#Finland guess', '#Finland words she may ask', '#Strict parent']),
  null,
  Object.assign(card(10, '“I’ll tell you about my school days with your mistakes in it. Stop me and fix them.”', 'Read the story slowly. 1 point per fix. A hint only if she misses one.', 'End: read the correct story; finished = past.', ['#Catch the teacher (answers)', '#Catch the teacher (hints)']), { early:'She tells your story back from memory, with the past correct.' }),
  card(25, '“Pick a card. One minute of notes, then talk as long as you can. I’ll time you.”', 'Three rounds, a new card each, beat your time. 1: tell it. 2: use the 2 phrases you gave her. 3: true or invented? You guess; 1 point if she fools you. Short of time: two rounds.', 'Real or invented. No corrections while she talks. Models only if she freezes.', ['#Story cards', '#Story cards (follow-ups)', '#Story cards (phrases to give back)']),
  card(10, '“Would you rather…?”', 'She picks a side, says why, asks you one.', 'Spare, 5–10 min, only if there is time.', ['#Would you rather']),
  card(10, '“Your turn: 3 questions about my school days.”', '2 min write questions · 3 min ask · 2 min “Today I can…” · Homework (2 min): one series episode with English subtitles + 3 phrases · a 1-minute voice note on the card she didn’t pick · fix missed sentences in My mistakes. Ask: which day? · 1 min bye.', 'Tell her her longest turn against Lesson 2 (about 30 seconds).', 'For example: “Today I can tell a school story in the past.”')
],

// STEPANS[3]
  3: { 0: ['#Two truths and a lie (yours)'], 1: ['#Finland facts', '#Strict parent'], 3: ['#Catch the teacher (answers)', '#Catch the teacher (correct story, read it at the end)'], 4: ['#Story cards (models)'], 5: ['#Would you rather'], 6: ['#Homework'] },
// PLANS[3]
  3: { aim: 'To get her talking about school for longer, through games where her answers can be real or invented.',
    sub: ['Questions with “did” (two truths and a lie).', 'Reading for her own purpose: what to steal or skip from a school in Finland.', 'The past for finished time, from her own Lesson 2 mistakes (catch the teacher).', 'Fluency: a school story twice, longer the second time.'],
    assume: ['She talks most in games and opinions, least when she must give examples from her life (Lesson 2: “I don’t know” 10 times).', 'Long silent planning loses her: 1 minute, cameras on.', 'She likes reading and writing more than speaking: she types first, then talks.'],
    probs: [['She says “I don’t know” about a story card.', '“Invent it. It doesn’t have to be true.” Give a first sentence: “One day in primary school…”'], ['She gives up when you play the strict parent.', 'Say no kindly, then lose on purpose to her best argument.'], ['You talk too much.', 'One line to say per step. Then ask and wait 5 seconds.'], ['She is too quiet in round 2.', 'Ask “What happened next?” and “How did you feel?”; her time includes her answers.']],
    hw: 'Light: one episode of a series she likes with English subtitles and 3 phrases she noticed; a 1-minute voice note on the story card she didn’t pick; in My mistakes, the Catch the teacher sentences she missed.',
    st: [['To warm up with a game she can win and practise “did” questions.', 'T–S, then S–T'], ['To read for her own purpose (steal or skip) and defend her choices.', 'S, then S→T'], 'B', ['To fix her own Lesson 2 mistakes when you say them, and notice the rule for the past.', 'S–T'], ['To tell a school story in the past, then a second one, longer.', 'S→T'], ['A spare game if there is time: choices and reasons.', 'T–S, then S–T'], ['To lead: she asks you questions, then rates her goals and says what she can do now.', 'S→T, then T–S']] },
// WBSTEPS[3]
  3: ['Two truths and a lie: school', 'Finland: steal or skip', 'Catch the teacher', 'Story cards: beat your time', 'Your questions, then one line'],
```

## Workbook code (her lesson, success list, homework)

```js
{ n:3, week:2, title:'English: school life', html:`
<h4>Two truths and a lie: school <span class="where">Out loud</span></h4>
<p class="inst">First, tap the goal that matters most to you.</p>
<div class="cando" data-cando="3"></div>
<p class="inst">The same game as Sunday, about school. Your teacher says 3 sentences about his school days. One is a lie. Ask him 3 questions, then guess. Then it’s your turn.</p>
<div class="card"><p><b>Ask with “did”:</b> Did you…? &middot; Where did you…? &middot; Why did you…? &middot; How old were you?</p></div>
<p class="inst">Your turn: type your 3 sentences (1 minute, 2 true, 1 lie).</p>
<p class="inst">Starters: When I was 10, I… &middot; At school I once… &middot; My best friend at school…</p>
<ol>
<li><span class="blank"></span></li>
<li><span class="blank"></span></li>
<li><span class="blank"></span></li>
</ol>
<p>1 point for each right guess. Me: <span class="blank"></span> &nbsp; My teacher: <span class="blank"></span></p>
<h4>Finland: steal or skip <span class="where here">Type here</span></h4>
<p class="inst">Guess first: is a school day in Finland longer or shorter than yours? <span class="blank"></span></p>
<p class="inst">Now you have 6 minutes to read and type. Find 3 things you’d steal for your school, and 1 thing you’d never want.</p>
<div class="card">
<p>In Finland, children start school at the age of seven, later than in most countries. A normal school day starts at about half past eight or nine o’clock and finishes at around two in the afternoon. After every 45-minute lesson, students have a 15-minute break, and they usually go outside, even in winter.</p>
<p>Lunch is free for every student. Students also have very little homework: about half an hour a day. Teachers believe that children learn better when they have time to rest and play.</p>
<p>There are no national exams until the end of secondary school, when students are about eighteen. Instead, teachers check progress in class. Many people are surprised by this, but Finnish students often do well in international tests.</p>
<p>Not everyone agrees with the system. Some parents think their children need more homework to prepare for university. But most Finnish students say they enjoy going to school.</p>
</div>
<p><b>3 things I’d steal:</b></p>
<ol>
<li><span class="blank"></span></li>
<li><span class="blank"></span></li>
<li><span class="blank"></span></li>
</ol>
<p><b>1 thing I’d skip:</b> <span class="blank"></span></p>
<p class="inst">Tell your teacher. He plays a strict parent who says no. Defend your ideas. 1 point for each argument he can’t answer.</p>
<div class="card"><p><b>Useful phrases</b></p><p>I’d steal… because… &middot; I’d never want… because… &middot; But think about… &middot; That’s true, but…</p></div>
<h4>Catch the teacher <span class="where">Out loud</span></h4>
<p class="inst">Your teacher tells you about his school days. There are mistakes in it. Stop him and fix his mistakes. 1 point each.</p>
<p>My points: <span class="blank"></span></p>
<h4>Story cards: beat your time <span class="where here">Type here</span></h4>
<p class="inst">Pick a card. Real or invented: you choose. One minute of notes, then talk as long as you can. Your teacher times you. Three rounds, a new card each time.</p>
<div class="card"><p><b>Card A:</b> a teacher you remember</p><p><b>Card B:</b> your best day at school</p><p><b>Card C:</b> a day something went wrong at school</p></div>
<p><b>Round 1: tell it.</b> This is your starting time. My card: <span class="blank"></span></p>
<p>Notes (just words): when &middot; where &middot; who &middot; what happened &middot; how you felt <span class="blank"></span></p>
<p>My time: <span class="blank"></span></p>
<p><b>Round 2: use the 2 phrases your teacher gave you.</b> Beat your time! My card: <span class="blank"></span></p>
<p>Notes (just words): when &middot; where &middot; who &middot; what happened &middot; how you felt <span class="blank"></span></p>
<p>My time: <span class="blank"></span></p>
<p><b>Round 3: true or invented?</b> Tell it. Your teacher guesses if it really happened. 1 point if you fool him. Beat your time! My card: <span class="blank"></span></p>
<p>Notes (just words): when &middot; where &middot; who &middot; what happened &middot; how you felt <span class="blank"></span></p>
<p>My time: <span class="blank"></span></p>
<div class="success" data-success="l3-story"></div>
<h4>Your questions, then one line <span class="where">Out loud</span></h4>
<p class="inst">Your turn to ask. Write 3 questions about your teacher’s school days, then ask them.</p>
<ol>
<li><span class="blank"></span></li>
<li><span class="blank"></span></li>
<li><span class="blank"></span></li>
</ol>
<div class="learned" data-learned="3"></div>
`},
  'l3-story': ['I picked a card and made notes in 1 minute.', 'I used my teacher’s 2 phrases and beat my time.', 'I used the past: went, had, didn’t…'],
    { id: 'w2-story', after: 3, type: 'tick', label: 'Voice note: the story card you didn’t pick (1 minute)', help: 'Look at the story cards from Lesson 3. Pick the card you didn’t use. Make notes for 1 minute. Then record a 1-minute voice note and send it to your teacher on WhatsApp. Real or invented: you choose.' },
```
