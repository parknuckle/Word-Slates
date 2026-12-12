// Checks on the real content: level data and guess dictionary.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { normaliseLevel, checkLevel } from '../src/game/levelData.js';
import { createDictionary } from '../src/game/dictionary.js';
import * as L from '../src/game/level.js';

const read = (f) => readFileSync(new URL(`../${f}`, import.meta.url), 'utf8');
const levels = JSON.parse(read('data/levels.json')).levels.map(normaliseLevel);
const dict = createDictionary({
  words: read('data/dictionary/words.txt'),
  allow: read('data/dictionary/allow.txt'),
  deny: read('data/dictionary/deny.txt'),
});

test('Level 1 is Carnival: RIDES, SNACKS, PRIZE, TICKET, GAMES; mystery CARNIVAL', () => {
  const lv = levels.find((l) => l.number === 1);
  assert.equal(lv.category, 'Carnival');
  assert.equal(lv.mystery, 'CARNIVAL');
  assert.deepEqual(lv.words.map((w) => w.answer), ['RIDES', 'SNACKS', 'PRIZE', 'TICKET', 'GAMES']);
  assert.equal(lv.reveal.world, 'assets/themes/carnival/world.svg');
});

test('every level follows the word rules (5-7 letters, order, points, in dictionary)', () => {
  for (const level of levels) assert.deepEqual(checkLevel(level, dict.has), [], level.id);
});

test('level checks catch broken content', () => {
  const bad = normaliseLevel({
    id: 'bad', mystery: 'CIRCUS',
    words: [
      { answer: 'LION', letters: 4, association: 2 },
      { answer: 'CIRCUS', association: 1 },
      { answer: 'ACROBAT', points: 100, association: 3 },
      { answer: 'ZZZZZ', association: 4 },
    ],
  });
  const p = checkLevel(bad, dict.has).join('\n');
  assert.match(p, /LION must be 5-7 letters/);
  assert.match(p, /CIRCUS gives away the mystery/);
  assert.match(p, /CIRCUS is out of order/);
  assert.match(p, /ACROBAT \(7 letters\) must be worth more/);
  assert.match(p, /ZZZZZ is not in the dictionary/);
});

test('dictionary accepts familiar words, plurals and forms; rejects non-words', () => {
  for (const w of ['CRANE', 'TRICKS', 'AMAZED', 'TICKETS', 'PRIZES', 'SNACK', 'QUIET']) assert.ok(dict.has(w), w);
  for (const w of ['ABCDE', 'XQZTR', 'ROATE', 'TRCIK']) assert.ok(!dict.has(w), w);
  assert.ok(dict.size > 15000);
});

test('allow and deny lists adjust the dictionary', () => {
  const d = createDictionary({ words: 'CRANE\nSTARE', allow: '# note\nwizzle', deny: 'stare' }, ['TRICK']);
  assert.ok(d.has('WIZZLE') && d.has('TRICK') && d.has('crane'));
  assert.ok(!d.has('STARE'));
});

test('a non-word is refused without using a guess; a real wrong word uses one', () => {
  const st = L.createLevelState(levels[0]);
  L.selectWord(st, 0); // RIDES
  'ABCDE'.split('').forEach((c) => L.typeLetter(st, c));
  assert.deepEqual(L.submit(st, dict.has), { status: 'invalid' });
  assert.equal(st.words[0].guesses.length, 0);
  assert.equal(st.words[0].input, 'ABCDE'); // kept so the player can fix it
  L.clearInput(st);
  'SIDES'.split('').forEach((c) => L.typeLetter(st, c));
  assert.equal(L.submit(st, dict.has).status, 'open');
  assert.equal(L.guessesLeft(st.words[0]), 3);
});

test('six-letter answers pay more than five-letter ones', () => {
  const st = L.createLevelState(levels[0]);
  const solve = (i) => { L.selectWord(st, i); st.words[i].answer.split('').forEach((c) => L.typeLetter(st, c)); return L.submit(st, dict.has).points; };
  assert.ok(solve(3) > solve(0)); // TICKET vs RIDES, both first try
});
