import { test } from 'node:test';
import assert from 'node:assert/strict';
import { scoreGuess, letterStates } from '../src/game/rules.js';
import { createLevelState, selectWord, typeLetter, backspace, clearInput, submit } from '../src/game/level.js';
import { LEVELS } from '../src/data/levels.js';

const C = 'correct', P = 'present', A = 'absent';

test('all correct', () => assert.deepEqual(scoreGuess('LION', 'LION'), [C, C, C, C]));

test('one answer letter, guessed twice: only one marked', () => {
  // TENT has one E; EELS has two. The E in position 2 is correct, so the other E is absent.
  assert.deepEqual(scoreGuess('EELS', 'TENT'), [A, C, A, A]);
  // CLOWN has one O; LOOPS — index 2 O matches, other O absent
  assert.deepEqual(scoreGuess('LOOPS', 'CLOWN'), [P, A, C, A, A]);
  // ACROBAT has one C (position 2): only that C is marked
  assert.deepEqual(scoreGuess('CCCCCCC', 'ACROBAT'), [A, C, A, A, A, A, A]);
});

test('duplicate in answer, single in guess', () => {
  // POPCORN has P at 0 and 2
  assert.deepEqual(scoreGuess('XPXXXXX', 'POPCORN'), [A, P, A, A, A, A, A]);
});

test('present counts are capped by answer counts', () => {
  // ELEPHANT: E x2. Guess with three E's out of position.
  assert.deepEqual(scoreGuess('XEXEXXEX', 'ELEPHANT'), [A, P, A, P, A, A, A, A]);
});

test('keyboard keeps best state', () => {
  const s = letterStates([
    { letters: 'AB', feedback: [P, A] },
    { letters: 'BA', feedback: [A, C] },
  ]);
  assert.deepEqual(s, { A: C, B: A });
});

test('per-word state is independent and guesses only consumed on full submit', () => {
  const st = createLevelState(LEVELS[0]);
  selectWord(st, 0); // TENT
  'TEN'.split('').forEach((c) => typeLetter(st, c));
  assert.equal(submit(st), null); // incomplete: no guess used
  backspace(st); clearInput(st);
  assert.equal(st.words[0].guesses.length, 0);
  'TE'.split('').forEach((c) => typeLetter(st, c));
  selectWord(st, 4); // LION
  'LIOX'.split('').forEach((c) => typeLetter(st, c));
  assert.equal(typeLetter(st, 'Z'), false); // rack full
  submit(st);
  selectWord(st, 0);
  assert.equal(st.words[0].input, 'TE'); // restored
  assert.equal(st.words[4].guesses.length, 1);
});

test('solved and lost words cannot be reselected', () => {
  const st = createLevelState(LEVELS[0]);
  selectWord(st, 4);
  'LION'.split('').forEach((c) => typeLetter(st, c));
  assert.equal(submit(st).status, 'solved');
  assert.equal(selectWord(st, 4), false);
  selectWord(st, 0);
  for (let i = 0; i < 5; i++) { 'ABCD'.split('').forEach((c) => typeLetter(st, c)); submit(st); }
  assert.equal(st.words[0].status, 'lost');
  assert.equal(selectWord(st, 0), false);
});
