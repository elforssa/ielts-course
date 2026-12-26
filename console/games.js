/* Games bank (console only, never in the workbook). Loaded by index.html; how it works: CLAUDE.md, "Games bank".
   A game: id, name, kind (photo | screen | voice), min [shortest, longest], prac (what she practises), hook (one line),
   say (his exact words), demo (his example), how (what he does), quiet (when she stops), swap (second round),
   frames (phrases on her screen), step (labels of the "next" button on a round that opens in stages), rounds (ready examples).
   A round: t (his title), her (what her screen shows), ask (questions), read (lines he says), ans (pairs only he sees), note.
   Photos are in games/, all CC BY 2.0: credits in games/CREDITS.md. No people, nothing childish: she is 16. */
window.GAMES = [

/* ---------- photos ---------- */
{ id: 'story', name: 'What happened here?', kind: 'photo', min: [4, 8], prac: 'past tenses, inventing',
  hook: 'One strange photo. She invents the story behind it.',
  say: '“Look at this photo. Something happened here. You decide what. Tell me the story: who, when, why. You have 30 seconds to think.”',
  demo: '“For example, I see an empty chair. My story: a man was waiting here for three hours. Then his phone rang, and he ran.”',
  how: ['Give her 30 silent seconds. Look at the photo too, not at her.', 'She tells the story. Say only “And then?” or “Why?”', 'Ask 3 or 4 of the questions below. She invents the answers.', 'Last question every time: “What happened the next day?”'],
  quiet: ['Was it day or night?', 'One person or two?', 'Were they happy or angry?', 'Give me a name for this person.'],
  swap: 'Same photo: you tell a different story in 3 sentences. She asks you 3 questions to find the hole in it.',
  frames: ['Last night, somebody…', 'They were …ing when suddenly…', 'After that, they…', 'In the end…'],
  rounds: [
    { t: 'Shoes on a wire', her: { photo: 'shoes' }, ask: ['Whose shoes are they?', 'How did they get up there?', 'Was it a joke or a fight?', 'How did the person go home?', 'What did their parents say?', 'What happened the next day?'] },
    { t: 'The open door', her: { photo: 'balloons' }, ask: ['Whose party was it?', 'Where is everybody?', 'Who opened the door?', 'Did they leave quickly? Why?', 'What did they forget?', 'What happened the next day?'] },
    { t: 'The house with one light', her: { photo: 'house' }, ask: ['Who lives here?', 'Why do they live so far from the town?', 'Who are they waiting for?', 'What did they hear outside?', 'Would you knock on the door? Why?', 'What happened the next day?'] },
    { t: 'The boat on the sand', her: { photo: 'ship' }, ask: ['Who was the captain?', 'Where did the boat come from?', 'What was it carrying?', 'Why did nobody move it?', 'Who sleeps inside now?', 'What happened the next day?'] },
    { t: 'Two suitcases', her: { photo: 'suitcase' }, ask: ['Who do they belong to?', 'Where were these people going?', 'Why did they leave the suitcases here?', 'What is inside the red one?', 'Would you open it? Why?', 'What happened the next day?'] },
    { t: 'The sofa in the street', her: { photo: 'sofa' }, ask: ['Who put it here? When?', 'Why didn’t they want it?', 'Who sat on it last night?', 'What did they talk about?', 'What did somebody find inside it?', 'What happened the next day?'] },
    { t: 'The broken window', her: { photo: 'window' }, ask: ['What broke the window?', 'Did somebody take something?', 'Where was the driver?', 'Who saw it?', 'Did they call the police?', 'What happened the next day?'] },
    { t: 'The locked box', her: { photo: 'chest' }, ask: ['Who did it belong to?', 'What is inside?', 'Where is the key?', 'Why didn’t they open it before?', 'Who else is looking for it?', 'What happened the next day?'] }
  ] },

{ id: 'closeup', name: 'Close-up', kind: 'photo', min: [3, 6], prac: 'might be, could be, giving reasons',
  hook: 'She sees a tiny piece of a photo and guesses. Then you zoom out.',
  say: '“This is a very small part of a photo. What could it be? Give me three ideas, and say why.”',
  demo: '“It’s green, with small lines. It could be a leaf, because it’s green. Or it might be a snake.”',
  how: ['Three ideas and a reason before you zoom out. No “yes” or “no” yet.', 'Press Zoom out. “Do you want to change your mind? Why?”', 'Press Zoom out again. She sees everything.', '3 points for the first picture, 2 for the second, 1 for the last.'],
  quiet: ['Is it alive or not?', 'Is it hard or soft?', 'Can you eat it?', 'Is it bigger or smaller than your hand?'],
  swap: 'She holds something from her room very close to her camera. You guess. She says only “warm” or “cold”.',
  frames: ['It could be…, because…', 'It might be…', 'It can’t be…, because…', 'It looks like…'],
  step: ['Zoom out', 'Zoom out again'],
  rounds: [
    { t: 'A crocodile’s eye', her: { zoom: 'croc', at: [26, 78] }, ans: [['It is', 'a crocodile’s eye']], ask: ['What does it feel like?', 'Where can you find it?', 'Are you scared of it? Why?', 'What is the most dangerous animal in Morocco?'] },
    { t: 'An owl', her: { zoom: 'owl', at: [57, 82] }, ans: [['It is', 'an owl']], ask: ['What colours can you see?', 'Is it an animal or a thing?', 'When is it awake: day or night?', 'Are you a morning person or a night person? Why?'] },
    { t: 'A coin', her: { zoom: 'coin', at: [12, 50] }, ans: [['It is', 'an American coin, 10 cents, from 1996']], ask: ['What is it made of?', 'Is it old or new?', 'What did you last buy with coins?', 'Will we still use coins in 20 years?'] },
    { t: 'A slice of cake', her: { zoom: 'cake', at: [50, 47] }, ans: [['It is', 'a slice of chocolate cake']], ask: ['Is it soft or hard?', 'Where can you buy it?', 'Who makes the best cake you know?', 'Describe your perfect birthday cake.'] },
    { t: 'A guitar', her: { zoom: 'guitar', at: [78, 62] }, ans: [['It is', 'an electric guitar in its case']], ask: ['Is it old or modern?', 'Who uses it?', 'Which instrument would you like to play? Why?', 'Which song do you listen to every week?'] },
    { t: 'A running shoe', her: { zoom: 'sneaker', at: [42, 45] }, ans: [['It is', 'a running shoe']], ask: ['What is it made of?', 'Is it expensive?', 'Do you spend a lot on shoes?', 'Comfortable shoes or beautiful shoes? Why?'] },
    { t: 'Corn', her: { zoom: 'corn', at: [30, 30] }, ans: [['It is', 'corn (from very near, even at the end)']], ask: ['Is it natural or man-made?', 'Can you eat it?', 'What food did you hate when you were small?', 'What street food do you like?'] },
    { t: 'A sound desk', her: { zoom: 'mixer', at: [77, 55] }, ans: [['It is', 'a sound desk (a mixing desk): people use it for concerts and radio']], ask: ['Where can you find it?', 'What happens if you touch it?', 'Did you ever go to a concert?', 'Would you like to work in music? Why?'] }
  ] },

{ id: 'witness', name: 'Eyewitness', kind: 'photo', min: [4, 7], prac: 'there was / there were, details',
  hook: 'She looks at a photo for 20 seconds. You hide it and question her like the police.',
  say: '“You are a witness. Look at this room for 20 seconds. Then I hide it, and I ask you questions. I’m the police.”',
  demo: '“For example: ‘Was there a window?’ ‘Yes, there was. It was on the left.’ I want full sentences.”',
  how: ['Count 20 seconds. Then press Hide the photo.', '“Tell me everything you remember.” Wait. This is her long turn.', 'Now the questions below, in a serious voice. 1 point each.', 'Press Show it again. “What did you forget?”'],
  quiet: ['On the left or on the right?', 'What was on the table?', 'What colours do you remember?', 'You’re not sure? Then guess.'],
  swap: 'She looks at the photo again and asks you 4 questions. Get one wrong on purpose.',
  frames: ['There was a…', 'There were some…', 'I think it was on the left / right', 'I’m not sure, but…'],
  step: ['Hide the photo', 'Show it again'],
  rounds: [
    { t: 'A bedroom', her: { hide: 'loft' }, ans: [['Where was the bed?', 'up high, above the desk'], ['What was under the bed?', 'a desk'], ['What colour was the lamp at the top?', 'pink'], ['What was on the shelf?', 'books'], ['What was on the chair?', 'purple clothes'], ['What colour was the flag-like cloth on the wall?', 'red']], ask: ['Who lives in this room? Describe them.', 'Is it tidier than your room?'] },
    { t: 'A kitchen', her: { hide: 'kitchen' }, ans: [['What fruit was there?', 'bananas'], ['What colour was the kettle?', 'red'], ['What was in front of the window?', 'a plant and some books'], ['Who was on the poster?', 'a woman with red hair'], ['Was the window big or small?', 'big'], ['What colour were the cupboards?', 'white']], ask: ['What did they cook last night?', 'Who cooks in your house?'] },
    { t: 'A campsite', her: { hide: 'camp' }, ans: [['Was there anybody in the photo?', 'no'], ['Where were the tents?', 'at the back, near the trees'], ['What colour were the boxes on the grass?', 'blue'], ['What was under the big roof?', 'a long table'], ['Were there any chairs?', 'yes, camping chairs on both sides'], ['What was the weather like?', 'dry and sunny']], ask: ['Where did everybody go?', 'Would you sleep there? Why?'] },
    { t: 'A café table', her: { hide: 'cafe' }, ans: [['How many drinks were there?', 'two'], ['What was in the tall glass?', 'yellow juice'], ['What was written on the coffee?', '“mocha latte”'], ['What colour was the table?', 'black / very dark'], ['What was in the small white box?', 'sugar'], ['Was there a fork?', 'yes, in a plastic bag, on the left']], ask: ['Who was sitting there?', 'What were they talking about?'] },
    { t: 'A desk', her: { hide: 'desk' }, ans: [['How many bottles were there?', 'two'], ['Were they full?', 'one was empty'], ['What colour was the cup?', 'red, with a white cross'], ['How many screens were there?', 'two'], ['What was on the shelf?', 'books'], ['Was the window open or covered?', 'covered with a blind']], ask: ['What job does this person do?', 'What does your desk look like now?'] }
  ] },

{ id: 'sides', name: 'Convince me', kind: 'photo', min: [4, 8], prac: 'comparing, persuading',
  hook: 'Two photos. She picks one and has to change your mind.',
  say: '“Two photos. You choose one. I want the other one. You have one minute to change my mind.”',
  demo: '“I want the beach, because it’s quieter than the city. And you can swim every day!”',
  how: ['She chooses first. You take the other one, always.', 'After each reason, say one of the “You say” lines. Keep it short.', 'After 4 good reasons: “OK, you win.”', 'One point for each comparison: cheaper than, more fun than…'],
  quiet: ['Think about money.', 'Think about your friends.', 'And when it rains?', 'Which one is better for your health?'],
  swap: 'Change sides. Now she must defend the photo she didn’t want.',
  frames: ['Mine is …er than yours', 'Mine is more … than yours', 'Yes, but…', 'If we go there, we can…'],
  rounds: [
    { t: 'One week’s holiday', her: { pair: [['cabin', 'A cabin in the snow'], ['huts', 'A house on the sea']] }, read: ['“It’s boring there after one day.”', '“It’s too expensive.”', '“What can we do in the evening?”'], ask: ['What would you put in your bag?', 'Who would you take with you?', 'Could you live there for a year?'] },
    { t: 'Your first car', her: { pair: [['van', 'An old camper van'], ['ferrari', 'A Ferrari']] }, read: ['“Mine is safer.”', '“Think about the price of petrol.”', '“Where do your friends sit?”'], ask: ['Where would you go first?', 'Do you want to learn to drive? Why?', 'Is an expensive car a good idea?'] },
    { t: 'A birthday present', her: { pair: [['flight', 'A balloon flight'], ['canoe', 'A day in a canoe']] }, read: ['“I’m afraid of that.”', '“You do it once, and then it’s finished.”', '“And if the weather is bad?”'], ask: ['What is the best present you ever got?', 'What are you afraid of?', 'Do you prefer things or experiences?'] },
    { t: 'Free for one year', her: { pair: [['pool', 'A swimming pool'], ['gym', 'A gym']] }, read: ['“I’m too tired after school.”', '“It smells bad.”', '“You can do that at home.”'], ask: ['How often would you go?', 'Is sport at school long enough?', 'Which sport is a waste of time?'] },
    { t: 'The best place to study', her: { pair: [['library', 'A big library'], ['homedesk', 'A desk at home']] }, read: ['“I sleep when it’s too quiet.”', '“There are too many distractions.”', '“And when I’m hungry?”'], ask: ['Where do you study now?', 'Music or silence?', 'When do you concentrate best?'] },
    { t: 'One night away', her: { pair: [['treehouse', 'A tree house in the forest'], ['hotel', 'A hotel room']] }, read: ['“There are insects.”', '“I sleep like that every night.”', '“What do we eat there?”'], ask: ['What would you hear at night?', 'What is the strangest place where you slept?', 'What do you need to sleep well?'] }
  ] },

/* ---------- on her screen ---------- */
{ id: 'phone', name: 'Whose phone is this?', kind: 'screen', min: [4, 8], prac: 'guessing, giving reasons, present and past',
  hook: 'She finds a lost phone. Five notifications tell her everything about the owner.',
  say: '“You found this phone in a taxi. It’s locked, but you can read the messages. Who is the owner? What happened today? Be a detective.”',
  demo: '“The alarm says 5:00. So I think this person starts work very early. Maybe a baker?”',
  how: ['One minute to read. She can ask you for a word.', '“Tell me about the owner: age, job, family, problems.” Every idea needs a reason.', 'Ask the questions below.', 'Then read “The answer”. She says what she guessed right.'],
  quiet: ['Look at the time of each message.', 'A man or a woman? How do you know?', 'Read me one message. What does it mean?', 'What is the problem today?'],
  swap: 'She imagines her own phone at midnight and tells you 3 notifications. You guess what happened that day.',
  frames: ['I think the owner is…, because…', 'Maybe they forgot…', 'This message says…, so…', 'It can’t be…, because…'],
  rounds: [
    { t: 'The wedding photographer', her: { phone: { time: '14:07', date: 'Saturday 12 June', notes: [['Phone', '9 missed calls', 'The bride', '14:06'], ['Messages', 'The bride', 'We are ALL waiting for the photos. Where are you???', '14:02'], ['Maps', 'Traffic', '55 minutes to Garden Hotel', '13:40'], ['Camera shop', 'Your order', 'Your new battery is ready to collect.', '11:15'], ['Mum', 'Message', 'Did you eat something?', '10:30']] } }, ans: [['The answer', 'A wedding photographer. Their camera battery died, they went to the shop, and now they are stuck in traffic.']], ask: ['Why is the bride angry?', 'Why did the owner go to a shop?', 'What should the owner say to the bride?', 'Were you ever very late? What happened?'] },
    { t: 'The secret exam', her: { phone: { time: '07:48', date: 'Monday 3 May', notes: [['Alarm', 'Snoozed 6 times', 'DON’T BE LATE TODAY', '07:30'], ['Bus app', 'Line 7', 'Your bus left at 07:42', '07:43'], ['Sam', 'Message', 'You told your dad, right? RIGHT?', '07:35'], ['Driving school', 'Reminder', 'Your test is today at 8:30. Bring your ID card.', '07:00'], ['Dad', 'Message', 'Have a good day at school!', '06:55']] } }, ans: [['The answer', 'A student of 18. Today is the driving test, not school. Dad doesn’t know, and the owner has just missed the bus.']], ask: ['Why does Sam ask about Dad?', 'How can the owner get there now?', 'Should they tell Dad? When?', 'Do you tell your parents everything?'] },
    { t: 'The night goalkeeper', her: { phone: { time: '23:51', date: 'Wednesday 18 March', notes: [['Coach', 'Message', 'Don’t read the comments. Sleep.', '23:40'], ['Instagram', '2,418 new comments', 'on your last photo', '23:38'], ['News', 'Sport', 'One mistake in the last minute: 2–1', '22:59'], ['Sister', 'Message', 'I don’t care about the game. I’m making your favourite soup.', '22:50'], ['Doctor', 'Reminder', 'Your hand: check-up tomorrow, 9:00', '20:00']] } }, ans: [['The answer', 'A goalkeeper. They made a mistake in the last minute, their team lost, and thousands of people are angry online.']], ask: ['What happened in the last minute?', 'Why does the coach say “Don’t read the comments”?', 'What kind of person is the sister?', 'Why are people so rude online?'] },
    { t: 'The lost actor', her: { phone: { time: '18:20', date: 'Friday 9 October', notes: [['Theatre', 'Message', 'The doors open at 19:00. Your costume isn’t here!', '18:12'], ['Taxi', 'Receipt', 'Thank you! Did you leave something in the car?', '17:58'], ['Notes', 'My words', '“I loved you, and you never listened…”', '17:20'], ['Leila', 'Message', 'First row, seat 4! I brought flowers', '17:05'], ['Bank', 'Alert', 'You have 34 DH left', '12:00']] } }, ans: [['The answer', 'An actor with a play tonight. They left the costume in the taxi, and they have no money for another taxi.']], ask: ['What did they leave in the taxi?', 'Is “I loved you” a real message?', 'Who is Leila?', 'What can they wear tonight?'] },
    { t: 'The surprise', her: { phone: { time: '16:33', date: 'Thursday 21 January', notes: [['Group: SHHH!', '31 new messages', 'He’s leaving work NOW. Lights off!', '16:32'], ['Bakery', 'Message', 'Your cake says “Happy Birthday Paul”. Is that correct?', '16:10'], ['Paul', 'Message', 'Nobody remembered today. I’m going to the cinema alone.', '16:29'], ['Shop', 'Your order', '40 balloons delivered', '14:00'], ['Neighbour', 'Message', 'Why are there 20 people on the stairs?', '16:25']] } }, ans: [['The answer', 'Paul’s wife or friend. There is a surprise party at home, but Paul is sad and is going to the cinema.']], ask: ['What is the group for?', 'What is the big problem?', 'What message would you send Paul now?', 'Do you like surprises? Why?'] },
    { t: 'The new neighbour', her: { phone: { time: '02:14', date: 'Sunday 7 February', notes: [['Notes', 'New note', 'Day 6: he plays the piano at 2 a.m. again', '02:13'], ['Music', 'Now playing', 'Rain sounds for sleeping (8 hours)', '01:40'], ['Shop', 'Your order', 'Earplugs x 50: arriving Monday', '01:15'], ['Building group', 'Message', 'Am I the only one who LOVES the music?', '00:58'], ['Work', 'Calendar', 'Big meeting, 8:00', '00:30']] } }, ans: [['The answer', 'A tired person who can’t sleep. A new neighbour plays the piano every night, and there’s a big meeting in the morning.']], ask: ['Why did the owner buy 50 earplugs?', 'Who wrote “I love the music”? Maybe the neighbour?', 'What should the owner do? Give two ideas.', 'Do you have noisy neighbours?'] }
  ] },

{ id: 'graph', name: 'Mystery graph', kind: 'screen', min: [3, 6], prac: 'went up, fell, stayed the same (Writing Task 1)',
  hook: 'A graph with no title. She describes it, then guesses what it shows.',
  say: '“This graph has no title. First, describe the line: up, down, fast, slowly. Then guess: what does it show?”',
  demo: '“In the morning it goes up fast. At noon it falls. Maybe it’s… the number of people in a café?”',
  how: ['Description first, from left to right. No guesses yet.', 'Then 3 guesses with a reason. Say only “Interesting. Why?”', 'After 3 guesses, read a clue. Then the answer.', 'Any guess that fits the line gets a point, even if it’s different.'],
  quiet: ['Where is the highest point?', 'What happens at the end?', 'Is it about a person or about many people?', 'Is it a good thing or a bad thing?'],
  swap: 'She draws a line of her own day (her energy, from 7:00 to 23:00) and shows it on camera. You guess what happened. She corrects you.',
  frames: ['It goes up / went up', 'It falls / fell', 'It stays the same', 'The highest point is at…', 'It could show…'],
  rounds: [
    { t: 'Phone battery', her: { graph: { p: [100, 88, 70, 45, 22, 8, 60, 95], x: ['7:00', '10:00', '13:00', '16:00', '19:00', '21:00', '22:00', '23:00'] } }, ans: [['Clue', 'You have one in your hand, or in your bag.'], ['Answer', 'A phone’s battery during one day']], ask: ['Why does it go up at the end?', 'What do you do when your phone is at 5%?', 'Could you live without a phone for a week?'] },
    { t: 'A new phone’s price', her: { graph: { p: [100, 84, 66, 52, 40, 30, 24], x: ['Today', '6 months', '1 year', '18 months', '2 years', '3 years', '4 years'] } }, ans: [['Clue', 'It’s about money.'], ['Answer', 'The price of a phone after you buy it']], ask: ['Why does it fall so fast at the start?', 'New phone or used phone? Why?', 'What did you buy and then regret?'] },
    { t: 'A horror film', her: { graph: { p: [30, 34, 40, 90, 45, 55, 98, 50], x: ['0 min', '15', '30', '45', '60', '75', '90', '105'] } }, ans: [['Clue', 'It’s inside your body.'], ['Answer', 'Somebody’s heartbeat during a horror film']], ask: ['What happened at 45 minutes?', 'And at 90 minutes?', 'Do you watch horror films? Why?', 'What was the last film you liked?'] },
    { t: 'Exam stress', her: { graph: { p: [10, 12, 15, 25, 55, 95, 100, 5], x: ['Sept', 'Oct', 'Nov', 'Jan', 'March', 'May', 'June', 'July'] } }, ans: [['Clue', 'Students know this line very well.'], ['Answer', 'A student’s stress in one school year']], ask: ['Why does it fall in July?', 'How do you relax before an exam?', 'Are exams a good way to test people?'] },
    { t: 'Ice cream', her: { graph: { p: [10, 12, 25, 40, 75, 100, 98, 55, 20], x: ['Jan', 'Feb', 'March', 'April', 'June', 'July', 'Aug', 'Sept', 'Nov'] } }, ans: [['Clue', 'You can eat it.'], ['Answer', 'Ice cream sales in one year']], ask: ['Which month is the highest?', 'What do people buy more in winter?', 'If you had a shop, what would you sell?'] },
    { t: 'A viral video', her: { graph: { p: [2, 3, 4, 30, 100, 60, 20, 8, 5], x: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun', 'Mon', 'Tue'] } }, ans: [['Clue', 'It’s on the internet.'], ['Answer', 'How many people watched a funny video each day']], ask: ['What happened on Thursday?', 'Why did it fall so fast?', 'Would you like to be famous for one week?', 'Which video did you share last?'] },
    { t: 'A football stadium', her: { graph: { p: [2, 20, 85, 100, 99, 100, 40, 3], x: ['17:00', '18:00', '19:00', '20:00', '21:00', '21:45', '22:00', '23:00'] } }, ans: [['Clue', 'It’s a number of people in one place.'], ['Answer', 'People in a stadium on the night of a match']], ask: ['When did the match start?', 'When did it finish? How do you know?', 'Have you been to a match or a concert?', 'Better at home on TV, or there? Why?'] },
    { t: 'New Year’s sport', her: { graph: { p: [20, 100, 80, 55, 38, 30, 25, 20], x: ['Dec', 'Jan', 'Feb', 'March', 'April', 'May', 'June', 'July'] } }, ans: [['Clue', 'People say “This year I will…”'], ['Answer', 'People who go to the gym']], ask: ['Why is January so high?', 'Why do people stop?', 'What do you want to change next year?', 'How can you keep a promise to yourself?'] }
  ] },

{ id: 'case', name: 'Case file', kind: 'screen', min: [7, 12], prac: 'past tenses, because, so, reported facts',
  hook: 'A small crime, three suspects, five clues. She is the detective.',
  say: '“You are the detective. There are three suspects. I give you one clue at a time. After every clue, tell me: who do you think did it, and why?”',
  demo: '“I think it was the man, because he was in the building. But I’m not sure yet.”',
  how: ['She reads the case aloud. Check the words.', '“Who is your first suspect? Why?” before any clue.', 'Press Next clue. After each one: “Do you want to change your mind?”', 'After clue 5 she tells you the whole story, from the start. Then read “What happened”.'],
  quiet: ['Who was in the building?', 'Who needed money, or was angry?', 'Read the last clue again. Who does it help?', 'Who is NOT guilty? Why?'],
  swap: 'You are one of the suspects. She asks you 5 questions. Lie once.',
  frames: ['I think it was…, because…', 'It can’t be…, because…', 'At that time, he/she was…', 'So he/she wanted to…'],
  step: ['Clue 1', 'Clue 2', 'Clue 3', 'Clue 4', 'Clue 5'],
  rounds: [
    { t: 'The missing exam', her: { file: { head: 'The missing exam', intro: 'On Friday morning, the maths exam is not in the teacher’s desk. Somebody took it on Thursday between 12:00 and 13:00.', who: [['Adam', 'He failed the last exam.'], ['Nora', 'The best student in the class.'], ['Mr Blake', 'He cleans the school. He has all the keys.']], clues: ['The door isn’t broken. The thief used a key.', 'Mr Blake lost his keys on Wednesday, near the lockers.', 'At 12:30 on Thursday, Adam was playing football. Ten people saw him.', 'At 12:40, somebody sent photos of the exam to 15 students: “100 DH each.”', 'On Friday, Nora paid for a new laptop. In cash.'] } }, ans: [['What happened', 'It was Nora. She found the keys on Wednesday, took photos of the exam and sold them, because she wanted a new laptop.']], ask: ['Why didn’t anybody suspect Nora at first?', 'What should the school do with her?', 'And with the 15 students who bought it?', 'Is it ever OK to cheat?'] },
    { t: 'The phone at the party', her: { file: { head: 'The phone at the party', intro: 'It’s Rita’s birthday party in a café. Her phone was on the table at 21:00. At 21:30 it isn’t there.', who: [['Leo', 'The waiter. It’s his first day.'], ['Maya', 'Rita’s best friend. They had a fight last week.'], ['Omar', 'Rita’s cousin. He loves jokes.']], clues: ['At 21:10, all the lights went off for two minutes.', 'From 21:05 to 21:20, Leo was outside with his boss.', 'Omar was standing next to the light switch.', 'Maya left the table in the dark. She came back with a big smile.', 'The phone is in a box with a ribbon. On the screen: “Press play.”'] } }, ans: [['What happened', 'Omar and Maya did it together. Omar turned off the lights, and Maya took the phone. They put a birthday video on it. It was a present, not a crime.']], ask: ['Is it a crime or a joke?', 'What was in the video?', 'How did Rita feel?', 'Did you ever play a joke on somebody?'] },
    { t: 'The hole in the painting', her: { file: { head: 'The hole in the painting', intro: 'A famous painting is on the wall of a hotel. At 21:00 there is a big hole in it.', who: [['Mr Stone', 'A rich guest. He wanted to buy the painting.'], ['Ana', 'The artist. She came to the hotel at 20:00.'], ['Ben', 'The night guard. He sometimes sleeps at work.']], clues: ['Last week, Mr Stone offered 50,000 dollars. The hotel said no.', 'Ben says: “I saw nothing.” The camera shows him asleep.', 'The camera shows a person with an umbrella. It wasn’t raining.', 'At 20:30, Ana shouted on the phone: “That is not MY painting!”', 'The real painting is under Mr Stone’s bed.'] } }, ans: [['What happened', 'Two people did something wrong. Mr Stone took the real painting and put a copy on the wall. Ana saw that it was a copy, got angry, and broke it with her umbrella.']], ask: ['How did Mr Stone do it?', 'Why did Ana break the copy?', 'Who should go to prison? Why?', 'Would you pay a lot of money for a painting?'] },
    { t: 'The fake email', her: { file: { head: 'The fake email', intro: 'At 18:00, all the students get an email: “Tomorrow’s school trip is cancelled. Stay at home.” But the headteacher didn’t write it.', who: [['Sami', 'He hates camping.'], ['Rita', 'Her birthday is tomorrow. She wanted everybody in town.'], ['Ms Lee', 'The teacher who organised the trip.']], clues: ['The email came from the computer in the school office.', 'At 18:00, Sami was at the dentist.', 'Rita was at school at 18:00, but students can’t open the office.', 'The bus company says: “Nobody booked a bus for tomorrow.”', 'The email ends with “Warm wishes”. Ms Lee always writes that.'] } }, ans: [['What happened', 'It was Ms Lee. She forgot to book the bus. She was embarrassed, so she sent the email and hoped nobody would ask.']], ask: ['Why didn’t she tell the truth?', 'What should she do now?', 'What would you do in her place?', 'When is it hard to say “I made a mistake”?'] }
  ] },

{ id: 'rank', name: 'Top to bottom', kind: 'screen', min: [4, 8], prac: 'opinions, comparing, agreeing and disagreeing',
  hook: 'Five things. She puts them in order and defends her list.',
  say: '“Put these five in order, from best to worst. Tell me why for each one. Then I change one, and you fight me.”',
  demo: '“For me, number one is sleep, because without sleep I can’t think.”',
  how: ['One minute to think. Then number 1 and number 5 first: they are the easiest to explain.', 'Then 2, 3 and 4, with a reason each.', 'Say “You say”. She keeps her order or changes it, with a reason.', 'You talk for one sentence, never more.'],
  quiet: ['Which one can you live without?', 'Which one would your mother choose?', 'Why isn’t the last one higher?', 'Which was the hardest to place?'],
  swap: 'She guesses YOUR order and says why. You say only “higher” or “lower”.',
  frames: ['Number one is…, because…', '… is more important than…', 'I put … last, because…', 'I see your point, but…'],
  rounds: [
    { t: 'What makes a good friend?', her: { list: ['They are funny', 'They keep secrets', 'They tell you the truth', 'They always have time', 'They like the same things'] }, read: ['“I put ‘funny’ first. Life is short.”', '“The truth can hurt. I put it last.”'], ask: ['Can you be friends with somebody very different?', 'How did you meet your best friend?', 'Can parents be friends?'] },
    { t: 'You can keep only one app', her: { list: ['WhatsApp', 'YouTube', 'Instagram or TikTok', 'Maps', 'Music'] }, read: ['“Maps is number one. I get lost every day.”', '“WhatsApp is last. People can call me.”'], ask: ['Which app wastes your time?', 'How many hours a day are you on your phone?', 'What age is right for a first phone?'] },
    { t: 'The perfect job', her: { list: ['A lot of money', 'A lot of holidays', 'Nice people', 'Helping others', 'Being the boss'] }, read: ['“Money first. Then I buy everything else.”', '“Nice people? I work alone, thank you.”'], ask: ['Which job would you never do?', 'Is it better to be the boss or not?', 'What did you want to be when you were ten?'] },
    { t: 'Alone on an island', her: { list: ['A knife', 'A dog', 'A big book', 'A blanket', 'A mirror'] }, read: ['“The dog is last. He eats my fish.”', '“The mirror is number one: the sun, a plane… think!”'], ask: ['What would you do on the first day?', 'What would you miss most?', 'How long could you stay alone?'] },
    { t: 'How to change your school', her: { list: ['Start at 10:00', 'No homework', 'Better food', 'More trips', 'Fewer students in each class'] }, read: ['“Start at 10:00? Then we finish at 19:00!”', '“Food is number one. Nobody learns when they’re hungry.”'], ask: ['Which one would your teachers choose?', 'Describe the best lesson you ever had.', 'Which subject would you remove?'] },
    { t: 'The worst thing on a journey', her: { list: ['A baby crying', 'No internet', 'A person who talks all the time', 'Bad food', 'Losing your bag'] }, read: ['“No internet is the worst. What do I do for six hours?”', '“I love people who talk. It’s free English practice.”'], ask: ['What was your longest journey?', 'Window or aisle? Why?', 'Who is the best person to travel with?'] },
    { t: 'You win 10,000 DH', her: { list: ['Save it', 'A trip with friends', 'Clothes and shoes', 'A new phone', 'Give it to your family'] }, read: ['“Save it? Boring! You’re young.”', '“A trip is one week. A phone is three years.”'], ask: ['What did you save money for?', 'Are you good with money?', 'Can money make people happy?'] }
  ] },

/* ---------- voice only ---------- */
{ id: 'alibi', name: 'The alibi', kind: 'voice', min: [5, 9], prac: 'past tenses, questions with did and was',
  hook: 'You accuse her of something silly. She invents where she was.',
  say: '“I’m the police. Yesterday at 8 in the evening, somebody did something terrible, and I think it was you. You have one minute to invent where you were. Then I ask questions.”',
  demo: '“‘Where were you at 8?’ ‘I was at my aunt’s house. We were eating couscous.’ Now I look for a mistake in your story.”',
  how: ['Read her the crime. One minute of silence to invent.', 'Ask the questions fast, in a serious voice. Write 3 of her answers.', 'Then ask 2 of the same questions again, differently. If her answer changes: “Aha!”', 'Decide: “You are free” or “You are guilty”. She has 20 seconds to change your mind.'],
  quiet: ['Who was with you?', 'What were you wearing?', 'What did you eat?', 'How did you go home?'],
  swap: 'She is the police and you are the suspect. Change one detail on purpose. She must catch you.',
  frames: ['I was at…', 'I was …ing when…', 'I went there with…', 'I didn’t see…'],
  rounds: [
    { t: 'The cake', read: ['“Somebody ate your brother’s birthday cake before the party.”'], ask: ['Where were you at eight?', 'Who can confirm that?', 'What were you doing there?', 'What time did you arrive? And leave?', 'Why is there chocolate on your sleeve?', 'What did you do after that?'] },
    { t: 'The purple car', read: ['“Somebody painted the headteacher’s car purple.”'], ask: ['Where were you at eight?', 'Did you see the car yesterday?', 'Who were you with?', 'Why did you buy paint on Monday?', 'What did you do with your phone?', 'Do you like the headteacher?'] },
    { t: 'The lion', read: ['“Somebody opened the lion’s door at the zoo. The lion is now in a supermarket.”'], ask: ['Where were you at eight?', 'When did you last go to the zoo?', 'What were you doing exactly?', 'Who saw you?', 'Why do you have a ticket from the zoo?', 'Are you afraid of lions?'] },
    { t: 'The Wi-Fi', read: ['“Somebody changed the Wi-Fi password of the whole building to ‘ILoveOnions’.”'], ask: ['Where were you at eight?', 'What were you watching?', 'How? There was no Wi-Fi!', 'Who lives with you?', 'Do you like onions?', 'What did your neighbours say?'] },
    { t: 'The trophy', read: ['“Somebody took the gold cup from the sports club and left a teapot.”'], ask: ['Where were you at eight?', 'Did you play sport yesterday?', 'Who was with you?', 'How many teapots do you have at home?', 'What was in your bag?', 'What time did you go to bed?'] },
    { t: 'The message', read: ['“Somebody used your teacher’s phone and wrote to everybody: ‘No school for one month!’”'], ask: ['Where were you at eight?', 'When did you last see the phone?', 'Who told you about the message?', 'What did you do when you read it?', 'Why did you laugh?', 'What were you doing at nine?'] }
  ] },

{ id: 'takes', name: 'Hot takes', kind: 'voice', min: [3, 8], prac: 'agreeing, disagreeing, reasons',
  hook: 'You say something strong. She gives it a number from 1 to 5 and explains.',
  say: '“I say an opinion. You give it a number: 1 is ‘totally wrong’, 5 is ‘so true’. Then tell me why. I’ll say the opposite.”',
  demo: '“‘Pizza is better cold.’ I give it a 2, because the cheese gets hard. Now you.”',
  how: ['Say the opinion like you believe it.', 'She gives a number and a reason. Count to 5 before you help.', 'Say your “Push back” line. She answers it.', 'If she says 3, ask: “Closer to 2 or 4? Why?”'],
  quiet: ['Think of one person. Is it true for them?', 'Is it true for you or for everybody?', 'Give me one example from your week.', 'What would your friends say?'],
  swap: 'She says a strong opinion of her own. You give the number, and she pushes back.',
  frames: ['I give it a…, because…', 'That’s true, but…', 'It depends on…', 'For example, my friend…'],
  rounds: [
    { t: 'School and work', read: ['“Homework is a waste of time.” · Push back: “So how do you practise?”', '“Teachers should let students choose their seats.” · Push back: “You’d talk all day.”', '“You learn more from the internet than from school.” · Push back: “Half of the internet is wrong.”', '“Everybody should have a job at 16.” · Push back: “And when do they study?”'], ask: ['When did you last learn something online?', 'What rule would you change?'] },
    { t: 'Phones and social media', read: ['“You can’t be friends with somebody you only know online.” · Push back: “They know more secrets than your class.”', '“Voice messages are rude.” · Push back: “They’re faster!”', '“Parents should see their children’s phones.” · Push back: “What about trust?”', '“Life was better before smartphones.” · Push back: “How would we do this lesson?”'], ask: ['Who do you message most?', 'What would you never post?'] },
    { t: 'People', read: ['“First impressions are always right.” · Push back: “So nobody has a bad day?”', '“It’s OK to lie to be nice.” · Push back: “Then how do I know when you like my cooking?”', '“Boys and girls can be best friends.” · Push back: “My grandmother says no.”', '“Quiet people are more interesting.” · Push back: “How do you know? They’re quiet!”'], ask: ['Who surprised you after the first meeting?', 'Are you quiet or loud?'] },
    { t: 'Free time', read: ['“Watching a series is the same as reading a book.” · Push back: “You don’t imagine anything.”', '“It’s fine to do nothing all Sunday.” · Push back: “A whole day? Lazy!”', '“Films are better in the cinema.” · Push back: “Expensive popcorn, noisy people…”', '“Cooking is a boring hobby.” · Push back: “And eating?”'], ask: ['What did you do last Sunday?', 'What can you do for hours?'] },
    { t: 'Food', read: ['“Breakfast is the best meal.” · Push back: “At 7 in the morning? Nobody is hungry.”', '“Mint tea needs a lot of sugar.” · Push back: “And your teeth?”', '“Restaurants are never as good as home.” · Push back: “At home, you do the dishes.”', '“It’s rude to take photos of your food.” · Push back: “It’s art!”'], ask: ['What could you eat every day?', 'What food would you never try?'] },
    { t: 'Big questions', read: ['“Money makes people happy.” · Push back: “I know rich people who never smile.”', '“It’s better to live in a small town.” · Push back: “What do you do on Saturday night?”', '“Everybody should live in another country for one year.” · Push back: “And your family?”', '“Robots will be better teachers than people.” · Push back: “Can a robot laugh at your jokes?”'], ask: ['Where will you live in ten years?', 'What makes a day a good day?'] }
  ] },

{ id: 'dilemma', name: 'What would you do?', kind: 'voice', min: [4, 9], prac: 'I would…, giving reasons, if',
  hook: 'A difficult situation, then a twist that makes it worse.',
  say: '“I give you a difficult situation. There’s no right answer. Tell me what you would do, and why. Then I make it more difficult.”',
  demo: '“‘You find 200 DH on the ground.’ I would take it, because nobody is there. ‘And if you see an old man looking for something?’ Hmm… I’d ask him.”',
  how: ['Read the situation slowly, twice. Check: “What’s the problem?”', 'She answers. Ask “Why?” one time.', 'Read the first twist. “And now?” Then the second one.', 'Don’t say if she’s right. Say: “Interesting. Most people don’t say that.”'],
  quiet: ['Would you tell somebody? Who?', 'What’s the worst thing that can happen?', 'Would you feel bad the next day?', 'Two choices: say something, or say nothing?'],
  swap: 'She adds a new twist, and you answer in two sentences.',
  frames: ['I would…, because…', 'I wouldn’t…', 'If he/she is my friend, I would…', 'It’s not fair, because…'],
  rounds: [
    { t: 'The exam', read: ['“You see your best friend cheating in an important exam.”', 'Twist 1: “The teacher thinks it was another student.”', 'Twist 2: “Your friend gets a better mark than you.”'], ask: ['Is it your problem or not?', 'What would you say to your friend?', 'Did you ever see somebody cheat?'] },
    { t: 'The wrong change', read: ['“In a small shop, the man gives you 100 DH too much.”', 'Twist 1: “You see it at home, not in the shop.”', 'Twist 2: “This man was rude to your mother last week.”'], ask: ['Is it different in a big supermarket?', 'Who pays for the mistake?', 'Did you ever find money?'] },
    { t: 'The secret', read: ['“Your friend tells you a big secret: she wants to leave school.”', 'Twist 1: “Her mother asks you: ‘Is everything OK?’”', 'Twist 2: “Your friend says: ‘If you tell her, we’re finished.’”'], ask: ['When is it OK to break a promise?', 'What advice would you give her?', 'Are you good at keeping secrets?'] },
    { t: 'The awful present', read: ['“Your aunt gives you a very ugly jumper. She made it herself.”', 'Twist 1: “She asks: ‘Do you like it? Tell me the truth.’”', 'Twist 2: “She wants a photo of you in it, for Instagram.”'], ask: ['Truth or a nice lie?', 'What do you do with presents you don’t like?', 'What’s the worst present you ever got?'] },
    { t: 'The job', read: ['“You get a summer job in your favourite shop.”', 'Twist 1: “It starts on the first day of the family holiday.”', 'Twist 2: “Your friend needs the same job, for the money.”'], ask: ['Family, friend or money?', 'How would you tell your parents?', 'What job would you like for one summer?'] },
    { t: 'The photo', read: ['“Somebody posts a funny photo of a boy in your class. He looks terrible in it. Everybody laughs.”', 'Twist 1: “He sits next to you, and he didn’t come to school today.”', 'Twist 2: “Your best friend posted it.”'], ask: ['Is it funny or cruel?', 'What would you write to him?', 'Should schools do something about this?'] },
    { t: 'The seat', read: ['“You are on a full train. You’re very tired. An old woman gets on.”', 'Twist 1: “You paid for your seat. She didn’t.”', 'Twist 2: “A strong young man next to you pretends to sleep.”'], ask: ['What would you say to the young man?', 'Do people help enough in your town?', 'When did somebody help you?'] },
    { t: 'The time machine', read: ['“You can go back in time for one hour.”', 'Twist 1: “You can say only ONE sentence to somebody there.”', 'Twist 2: “When you come back, you forget one happy memory.”'], ask: ['Past or future? Why?', 'Who would you like to meet?', 'What day would you like to live again?'] }
  ] },

{ id: 'unlucky', name: 'Luckily, unluckily', kind: 'voice', min: [3, 6], prac: 'telling a story in the past',
  hook: 'You make a story together. You bring the bad luck, she saves the day.',
  say: '“We tell one story together. I say something bad: ‘Unluckily…’ You save us: ‘Luckily…’. In the past.”',
  demo: '“‘Unluckily, the car stopped.’ ‘Luckily, a man had a horse.’ ‘Unluckily, the horse was asleep…’ Your turn.”',
  how: ['Read the start. Then the first “Unluckily” line.', 'She answers with “Luckily…”. Accept everything, the crazier the better.', 'Go down the list, or invent your own. One short sentence from you each time.', 'After 6 turns: “Now tell me the whole story from the start.” This is her long turn.'],
  quiet: ['Who can help you?', 'What do you have in your bag?', 'Look around you: who is there?', 'Run, hide or talk?'],
  swap: 'She brings the bad luck, and you save the day.',
  frames: ['Luckily, there was…', 'Luckily, I had…', 'Luckily, somebody…', 'First… Then… In the end…'],
  rounds: [
    { t: 'The airport', read: ['Start: “Last summer, you went to the airport to fly to New York.”', '“Unluckily, you took your brother’s passport.”', '“Unluckily, the next plane was full.”', '“Unluckily, your seat was next to a goat.”', '“Unluckily, the pilot was lost.”', '“Unluckily, it was snowing in New York, and you had only a T-shirt.”', '“Unluckily, nobody was waiting for you.”'] },
    { t: 'The dinner', read: ['Start: “Last Saturday, you invited ten people for dinner.”', '“Unluckily, you burned the chicken.”', '“Unluckily, the shops were closed.”', '“Unluckily, twenty people came.”', '“Unluckily, there were only six chairs.”', '“Unluckily, one person was a famous chef.”', '“Unluckily, the lights went off.”'] },
    { t: 'The concert', read: ['Start: “Last night, you went to see your favourite singer.”', '“Unluckily, your ticket was for the wrong day.”', '“Unluckily, a guard saw you.”', '“Unluckily, the singer lost her voice.”', '“Unluckily, they asked YOU to sing.”', '“Unluckily, you forgot all the words.”', '“Unluckily, it was live on TV.”'] },
    { t: 'The mountain', read: ['Start: “Last winter, you went for a walk in the mountains.”', '“Unluckily, your phone had no signal.”', '“Unluckily, it started to snow.”', '“Unluckily, you heard a strange noise behind you.”', '“Unluckily, the only house had no door.”', '“Unluckily, somebody was already inside.”', '“Unluckily, he spoke only Japanese.”'] },
    { t: 'The first day at work', read: ['Start: “Last Monday, you started a new job in a big hotel.”', '“Unluckily, you arrived one hour late.”', '“Unluckily, your uniform was very small.”', '“Unluckily, you gave a guest the wrong key.”', '“Unluckily, there was already a man in that room.”', '“Unluckily, he was the president.”', '“Unluckily, your boss saw everything.”'] }
  ] },

{ id: 'expert', name: 'The interview', kind: 'voice', min: [4, 8], prac: 'long answers, inventing, present and past',
  hook: 'She is a person with an impossible life. You are the journalist.',
  say: '“Today you are not you. You’re a famous person, and I’m a journalist. Invent everything. There are no wrong answers, only short ones!”',
  demo: '“‘Is it difficult to live on the moon?’ ‘Yes, because my soup flies away. Last week I ate it from the wall.’”',
  how: ['Tell her who she is. 45 seconds to imagine: a name, a house, a normal day.', 'Start like TV: “Good evening! Our guest tonight is…” She says who she is.', 'Ask the questions. After each answer: “Really? Tell me more.”', 'Finish: “Thank you. One last thing for our viewers?”'],
  quiet: ['What happened yesterday, for example?', 'What’s the worst part?', 'Is it dangerous?', 'What does your family think?'],
  swap: 'You are the famous person. She asks 5 questions. Her questions need do, did, is or was.',
  frames: ['Every morning, I…', 'The best part is…', 'The most difficult thing is…', 'One day, I…'],
  rounds: [
    { t: 'She lives on Mars', read: ['“You are the first teenager who lives on Mars.”'], ask: ['What did you see this morning from your window?', 'What do you eat?', 'What do you miss from Earth?', 'Who are your friends there?', 'What was your scariest day?', 'Do you want to come back? Why?'] },
    { t: 'She hasn’t slept for a year', read: ['“You are the woman who hasn’t slept for one year.”'], ask: ['When did it start?', 'What do you do at 3 in the morning?', 'What do the doctors say?', 'Are you ever tired?', 'What is good about it?', 'What would you do if you could sleep tonight?'] },
    { t: 'She understands animals', read: ['“You are the only person who understands what animals say.”'], ask: ['When did you discover this?', 'What do cats really think about us?', 'Which animal talks too much?', 'What was the strangest thing you heard?', 'Do you still eat meat?', 'What do they say about your town?'] },
    { t: 'She won and lost a million', read: ['“You won a million dollars on Monday. On Friday, you had nothing.”'], ask: ['How did you win it?', 'What did you buy first?', 'Who asked you for money?', 'How did you lose it all?', 'Are you sad or happy now?', 'What would you do differently?'] },
    { t: 'She is the world’s worst chef', read: ['“You are the worst chef in the world, and your restaurant is full every night.”'], ask: ['What is your most famous dish?', 'Why do people come?', 'Did anybody ever go to hospital?', 'What did your mother say about your food?', 'Who cooks at your house?', 'What are you going to cook for me tonight?'] },
    { t: 'She comes from the future', read: ['“You come from the year 2126. You’re here for one day.”'], ask: ['What is different in 2126?', 'Do people still go to school?', 'What do you find strange about us?', 'What are you taking back with you?', 'Is the future better? Why?', 'Can you give us one piece of advice?'] }
  ] },

{ id: 'explain', name: 'Explain it to me', kind: 'voice', min: [3, 6], prac: 'explaining, “it’s a thing that…”',
  hook: 'You come from the year 1826 and you understand nothing.',
  say: '“I’m a man from 1826. I’m in your room, and I’m confused. Explain this to me. Use easy words, because I don’t know anything modern.”',
  demo: '“‘What’s a fridge?’ ‘It’s a cold box. You put food in it.’ ‘A cold box? Is there snow inside?’”',
  how: ['Give her one thing. She explains. You understand nothing, seriously.', 'Ask the confused questions below. Never help with a word: “I don’t know that word. Describe it.”', 'When you understand, say it back in one sentence, a little wrong. She corrects you.', 'Then the next thing.'],
  quiet: ['Is it an animal?', 'Can I eat it?', 'Is it big or small?', 'Why do people want it?'],
  swap: 'She is from 1826. You explain a thing, and she asks 4 confused questions.',
  frames: ['It’s a thing that…', 'You use it to…', 'It’s like a…, but…', 'It’s a place where…'],
  rounds: [
    { t: 'Instagram', read: ['“What is… In-sta-gram?”'], ask: ['So people send you pictures of their lunch? Why?', 'Who are the followers? Are they behind you now?', 'What is a “like”? Can you spend it?', 'Are these people your friends?', 'Why are you sad when nobody “likes” you?'] },
    { t: 'An airport', read: ['“What is an airport?”'], ask: ['A metal bird? Who feeds it?', 'Why do they look inside my bag?', 'Why did they take my water?', 'What do people do for three hours there?', 'Is it cheaper than a horse?'] },
    { t: 'A video game', read: ['“What is a video game?”'], ask: ['So the small man in the box is you?', 'What happens when he dies?', 'You pay money for his clothes?', 'Who is the enemy?', 'What do you win?'] },
    { t: 'A gym', read: ['“What is a gym?”'], ask: ['You run, but you don’t go anywhere?', 'You PAY to carry heavy things?', 'Why don’t you work on a farm?', 'Who are you running from?', 'How long before it works?'] },
    { t: 'Online shopping', read: ['“What is online shopping?”'], ask: ['How can you buy shoes without touching them?', 'Who is the man at the door?', 'How does he know my house?', 'And if the shoes are too small?', 'Where is the money? I can’t see it.'] },
    { t: 'This lesson', read: ['“Why are you talking to a flat man in a box?”'], ask: ['Is he small, or is he far away?', 'Can he see me?', 'What is he teaching you?', 'What is this exam? Do you win a prize?', 'What happens if you press the red button?'] },
    { t: 'A birthday selfie', read: ['“What is a selfie?”'], ask: ['Why don’t you ask a painter?', 'Why do you take twenty?', 'Why is your mouth like that?', 'What is a filter? Is it for water?', 'Who looks at it?'] }
  ] },

{ id: 'complaint', name: 'The worst customer service', kind: 'voice', min: [4, 8], prac: 'explaining a problem, polite requests',
  hook: 'She calls with a problem. You are friendly and completely useless.',
  say: '“You call a company because you have a problem. I work there. I’m very nice, but I don’t help. Get what you want!”',
  demo: '“‘Hello, my pizza is cold.’ ‘Oh, lovely! Cold pizza is very popular.’ ‘No, I’d like a hot one, please!’”',
  how: ['Read her the problem. 20 seconds to think: “What do you want?”', '“Ring, ring. Hello, how can I help you today?”', 'Use the useless answers, one at a time. She has to push.', 'When she asks clearly and politely two times, say yes.'],
  quiet: ['I’m sorry, what exactly is the problem?', 'When did you buy it?', 'What would you like me to do?', 'Did you try to turn it off and on?'],
  swap: 'She works for the company, and you call with the same problem.',
  frames: ['I’m calling because…', 'I bought it…, but…', 'I’d like…, please', 'Could I speak to…?'],
  rounds: [
    { t: 'The wrong shoes', read: ['Her problem: “You ordered black trainers. You got two left shoes, in pink.”', '“Pink is very popular this year!”', '“Do you have a friend with two left feet?”', '“You can send them back. To Australia.”', '“Our manager is on holiday. For six months.”'], ask: ['When do you need the shoes?', 'What size are you?'] },
    { t: 'The hotel room', read: ['Her problem: “Your hotel room has no bed. It has a very big aquarium.”', '“Yes, that’s our ocean room. Congratulations!”', '“The fish are very quiet.”', '“A bed? That’s extra.”', '“Other guests love the floor.”'], ask: ['How many nights are you staying?', 'What did the website say?'] },
    { t: 'The haircut', read: ['Her problem: “You asked for a small change. Now your hair is green, and you have a wedding tonight.”', '“Green is good for the planet.”', '“You said ‘something fresh’.”', '“It will go away. In two years.”', '“We have some very nice hats.”'], ask: ['What did you ask for exactly?', 'Whose wedding is it?'] },
    { t: 'The new phone', read: ['Her problem: “Your new phone speaks only Chinese and calls your boss every hour.”', '“How nice! A free language lesson.”', '“Maybe your boss is lonely.”', '“Did you read the instructions? All 400 pages?”', '“Please call us back. From another phone.”'], ask: ['When did you buy it?', 'What did your boss say?'] },
    { t: 'The taxi', read: ['Her problem: “You asked for a taxi to the station. The driver took you to the beach, and you missed your train.”', '“But the beach is beautiful today, no?”', '“He’s new. He likes the sea.”', '“We can give you a free ride. To the beach.”', '“Trains are very slow. Do you like walking?”'], ask: ['Where are you now?', 'What time was your train?'] }
  ] },

{ id: 'guess', name: 'Yes or no detective', kind: 'voice', min: [3, 7], prac: 'questions with is, do, did, can (she forgets the first word)',
  hook: 'A strange ending. She asks yes/no questions until she finds the story.',
  say: '“I tell you the end of a story. You ask me questions to find what happened. I can only say yes, no, or ‘it’s not important’.”',
  demo: '“‘A man is wet, but it isn’t raining.’ You ask: ‘Did he swim?’ I say: ‘No.’ You ask: ‘Is he at work?’…”',
  how: ['Read the ending twice. She asks questions.', 'If the question isn’t correct (“He was alone?”), put your hand to your ear and wait. She fixes it, then you answer.', 'After 6 questions with no idea, give the clue.', 'When she has it, she tells you the whole story in 4 sentences.'],
  quiet: ['Ask about the place.', 'Ask about the person’s job.', 'Ask about before.', 'Ask about the thing in their hand.'],
  swap: 'She thinks of something strange that really happened to her. You ask the questions.',
  frames: ['Is he…? / Was he…?', 'Does she…? / Did she…?', 'Is there…? / Was there…?', 'Can he…?'],
  rounds: [
    { t: 'The lift', read: ['“A man lives on the tenth floor. When it’s raining, he takes the lift to the tenth floor. When it’s sunny, he gets out at the seventh and walks up.”'], ans: [['Clue', 'Ask about his body, and about what he has in his hand when it rains.'], ['The story', 'He is very short. He can’t reach the button for 10. When it rains, he uses his umbrella to press it.']], ask: ['What would you do in his place?', 'Do you prefer the stairs or the lift?'] },
    { t: 'The happy loser', read: ['“A woman lost her job on Monday. She was so happy that she cried.”'], ans: [['Clue', 'Ask about where she worked.'], ['The story', 'She was the last doctor in a hospital for a terrible illness. The illness is finished, so the hospital closed.']], ask: ['Is it possible to be sad and happy together?', 'When did you last cry from happiness?'] },
    { t: 'The silent wedding', read: ['“There were 100 people at a wedding. There was music, but nobody heard it, and everybody danced.”'], ans: [['Clue', 'Ask how they talk to each other.'], ['The story', 'All the guests were deaf. They felt the music through the floor, because it was very loud.']], ask: ['Would you like to learn sign language?', 'What do people do at weddings in your family?'] },
    { t: 'The open window', read: ['“A man went out of a window on the 20th floor. He wasn’t hurt, and he went home for lunch.”'], ans: [['Clue', 'Ask about his job.'], ['The story', 'He cleans windows. He was working on a platform outside.']], ask: ['Could you do this job? Why?', 'What is the highest place you’ve been to?'] },
    { t: 'The midnight call', read: ['“A woman couldn’t sleep in a hotel. At midnight, she phoned the next room and said nothing. Then she slept very well.”'], ans: [['Clue', 'Ask about the noise.'], ['The story', 'The man in the next room was snoring. Her call woke him up, so she fell asleep first.']], ask: ['Is she clever or rude?', 'What stops you from sleeping?'] },
    { t: 'The two birthdays', read: ['“Two girls have the same mother, the same father and the same birthday, in the same year. But they aren’t twins.”'], ans: [['Clue', 'Ask how many children there are.'], ['The story', 'They are triplets: there is a third one, a brother.']], ask: ['Would you like to have a twin?', 'Is it better to be the oldest or the youngest?'] }
  ] }
];
