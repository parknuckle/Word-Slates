import { test } from 'node:test';
import assert from 'node:assert/strict';
import { scoreGuess, letterStates } from '../src/game/rules.js';
import * as L from '../src/game/level.js';
import { REWARDS } from '../src/data/config.js';

// A fixed test level so these rule tests don't depend on real level content.
const TEST_LEVEL = {
  id: 'test',
  words: ['TENT', 'CLOWN', 'ELEPHANT', 'ACROBAT', 'LION', 'POPCORN', 'RINGMASTER'].map((answer) => ({ answer, points: 100 })),
};

const C = 'correct', P = 'present', A = 'absent';
const type = (st, s) => s.split('').forEach((c) => L.typeLetter(st, c));
const guess = (st, s) => { type(st, s); return L.submit(st); };
const fresh = (coins = 0) => L.createLevelState(TEST_LEVEL, { coins });
// word indexes in the test level
const TENT = 0, CLOWN = 1, LION = 4, POPCORN = 5;

// ---------- feedback (unchanged rules) ----------
test('all correct', () => assert.deepEqual(scoreGuess('LION', 'LION'), [C, C, C, C]));

test('one answer letter, guessed twice: only one marked', () => {
  // TENT has one E; EELS has two. The E in position 2 is correct, so the other E is absent.
  assert.deepEqual(scoreGuess('EELS', 'TENT'), [A, C, A, A]);
  assert.deepEqual(scoreGuess('LOOPS', 'CLOWN'), [P, A, C, A, A]);
  // ACROBAT has one C (position 2): only that C is marked
  assert.deepEqual(scoreGuess('CCCCCCC', 'ACROBAT'), [A, C, A, A, A, A, A]);
});

test('duplicate in answer, single in guess', () => {
  assert.deepEqual(scoreGuess('XPXXXXX', 'POPCORN'), [A, P, A, A, A, A, A]);
});

test('present counts are capped by answer counts', () => {
  assert.deepEqual(scoreGuess('XEXEXXEX', 'ELEPHANT'), [A, P, A, P, A, A, A, A]);
});

test('keyboard keeps best state', () => {
  const s = letterStates([{ letters: 'AB', feedback: [P, A] }, { letters: 'BA', feedback: [A, C] }]);
  assert.deepEqual(s, { A: C, B: A });
});

// ---------- guesses ----------
test('typing, deleting and clearing never use a guess; incomplete submit is refused', () => {
  const st = fresh();
  L.selectWord(st, TENT);
  type(st, 'TEN');
  assert.equal(L.submit(st), null);
  L.backspace(st); L.clearInput(st);
  assert.equal(st.words[TENT].guesses.length, 0);
  assert.equal(L.guessesLeft(st.words[TENT]), 4);
});

test('each wrong guess uses exactly one of the four included guesses', () => {
  const st = fresh();
  L.selectWord(st, CLOWN);
  for (let i = 1; i <= 4; i++) {
    guess(st, 'ABCDE');
    assert.equal(L.guessesLeft(st.words[CLOWN]), 4 - i);
  }
  assert.equal(st.words[CLOWN].status, 'open'); // waiting on buy-or-give-up
  assert.ok(L.needsDecision(st.words[CLOWN]));
  assert.equal(L.typeLetter(st, 'A'), false); // no typing with no tries
});

test('correct guess solves at once and pays points and coins', () => {
  const st = fresh();
  L.selectWord(st, LION);
  guess(st, 'LOIN');
  const r = guess(st, 'LION');
  assert.equal(r.status, 'solved');
  assert.equal(r.points, 100 + 2 * REWARDS.pointsPerGuessLeft);
  assert.equal(st.coins, REWARDS.wordCoins + 2 * REWARDS.coinsPerGuessLeft);
  assert.equal(L.selectWord(st, LION), false);
});

// ---------- bonus rows ----------
test('10-coin row: cancel changes nothing; not enough coins; buy unlocks a 5th guess', () => {
  const st = fresh(9);
  L.selectWord(st, TENT);
  // cancel = simply not calling buyBonus: nothing changes
  assert.equal(st.coins, 9);
  assert.deepEqual(L.buyBonus(st, 0), { ok: false, reason: 'funds', cost: 10 });
  assert.equal(st.coins, 9);
  assert.equal(st.words[TENT].bonus, 0);
  st.coins = 25;
  assert.deepEqual(L.buyBonus(st, 0), { ok: true, cost: 10 });
  assert.equal(st.coins, 15);
  assert.equal(L.guessesLeft(st.words[TENT]), 5);
  assert.equal(L.buyBonus(st, 0).reason, 'owned'); // never twice
});

test('30-coin row needs the 10-coin row first; then funds check, buy, unlock', () => {
  const st = fresh(100);
  L.selectWord(st, TENT);
  assert.equal(L.buyBonus(st, 1).reason, 'order');
  assert.equal(st.coins, 100);
  L.buyBonus(st, 0);
  st.coins = 20;
  assert.equal(L.buyBonus(st, 1).reason, 'funds');
  st.coins = 30;
  assert.ok(L.buyBonus(st, 1).ok);
  assert.equal(st.coins, 0);
  assert.equal(L.guessesLeft(st.words[TENT]), 6);
  assert.equal(L.buyBonus(st, 1).reason, 'owned');
});

test('bonus guesses add tries without erasing earlier guesses; 6 is the maximum', () => {
  const st = fresh(100);
  L.selectWord(st, TENT);
  for (let i = 0; i < 4; i++) guess(st, 'ABCD');
  assert.ok(L.buyBonus(st, 0).ok);
  assert.equal(st.words[TENT].guesses.length, 4);
  guess(st, 'ABCD');
  assert.ok(L.needsDecision(st.words[TENT]));
  assert.ok(L.buyBonus(st, 1).ok);
  const r = guess(st, 'ABCD');
  assert.equal(r.status, 'lost'); // nothing left to buy
  assert.equal(st.words[TENT].guesses.length, 6);
  assert.equal(L.buyBonus(st, 1).reason, 'closed');
});

test('giving up loses the word; no buying after solved or lost', () => {
  const st = fresh(100);
  L.selectWord(st, CLOWN);
  for (let i = 0; i < 4; i++) guess(st, 'ABCDE');
  assert.ok(L.giveUp(st));
  assert.equal(st.words[CLOWN].status, 'lost');
  assert.equal(L.buyBonus(st, 0).reason, 'closed');
  assert.equal(L.selectWord(st, CLOWN), false);
});

test('spending coins does not reduce the points a word pays', () => {
  const st = fresh(10);
  L.selectWord(st, LION);
  for (let i = 0; i < 4; i++) guess(st, 'ABCD');
  L.buyBonus(st, 0);
  const r = guess(st, 'LION');
  assert.equal(r.points, 100);
  assert.equal(st.score, 100);
});

test('leaving and reopening keeps guesses, input and bonus state per word', () => {
  const st = fresh(50);
  L.selectWord(st, POPCORN);
  guess(st, 'CORNPOP');
  L.buyBonus(st, 0);
  type(st, 'PO');
  L.deselect(st);
  L.selectWord(st, TENT);
  type(st, 'TE');
  L.selectWord(st, POPCORN);
  const w = st.words[POPCORN];
  assert.equal(w.guesses.length, 1);
  assert.equal(w.input, 'PO');
  assert.equal(w.bonus, 1);
  assert.equal(st.words[TENT].input, 'TE');
});
