// Her corrected mistakes, shown in the "My mistakes" tab of the workbook.
// Add new entries at the end. Each entry:
//   { lesson: 3, date: '9 Dec', wrong: 'what she said', code: 'Ag', right: 'the correct sentence' },
// Codes: T, Ag, WF, WW, A, ^, WO, Sp, P, Pr, ?  (meanings are in workbook/index.html, CODES)
// Entries without a correct sentence are hidden until you add one.
// after: N (optional) hides an entry until Lesson N has ended, e.g. Lesson 1 sentences fixed in the Lesson 2 clinic.
window.MISTAKES = [
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'This week I study science and physics.', code: 'T', right: 'This week I’m studying science and physics.' },
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'Last weekend I was to a concert.', code: 'T', right: 'Last weekend I went to a concert.' },
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'When I came back home, I eat.', code: 'T', right: 'When I come back home, I eat.' },
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'She is strong person.', code: 'A', right: 'She is a strong person.' },
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'I want to go study at another country.', code: 'WW', right: 'I want to study in another country.' },
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'I like they are always there for each other.', code: '^', right: 'I like that they are always there for each other.' },
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'You can see it?', code: 'WO', right: 'Can you see it?' },
  { lesson: 1, after: 2, date: '9 Dec', wrong: 'I never ask the question why to myself.', code: 'WO', right: 'I never asked myself why.' }
];
