import { test } from 'node:test';
import assert from 'node:assert/strict';
import * as L from '../src/game/level.js';
import * as M from '../src/game/mystery.js';
import * as S from '../src/game/save.js';

const LEVEL = { id: 'carnival', mystery: 'CARNIVAL', words: ['RIDES', 'SNACKS', 'PRIZE', 'TICKET', 'GAMES'].map((answer) => ({ answer })) };
const type = (st, s) => s.split('').forEach((c) => L.typeLetter(st, c));
const fresh = () => [L.createLevelState(LEVEL, { score: 0, coins: 0 }), M.createMystery(LEVEL)];

test('a save made mid-level restores the same progress (through JSON)', () => {
  const [st, my] = fresh();
  L.selectWord(st, 0); type(st, 'SIDES'); L.submit(st); type(st, 'RIDES'); L.submit(st);
  L.selectWord(st, 1); type(st, 'SNA');
  const saved = JSON.parse(JSON.stringify(S.snapshot(LEVEL, st, my)));
  const [st2, my2] = fresh();
  assert.equal(S.apply(saved, LEVEL, st2, my2), true);
  assert.equal(st2.score, st.score);
  assert.equal(st2.coins, st.coins);
  assert.equal(st2.words[0].status, 'solved');
  assert.deepEqual(st2.words[0].guesses, st.words[0].guesses);
  assert.equal(st2.words[1].input, 'SNA');
  assert.equal(st2.selected, null); // reopens on the board
});

test('mystery tries and bought rows are kept', () => {
  const [st, my] = fresh();
  st.coins = 50; L.selectWord(st, 2); L.buyBonus(st, 0);
  my.triesUsed = 2;
  const [st2, my2] = fresh();
  S.apply(S.snapshot(LEVEL, st, my), LEVEL, st2, my2);
  assert.equal(st2.words[2].bonus, 1);
  assert.equal(st2.coins, 40);
  assert.equal(my2.triesUsed, 2);
});

test('a save for edited level content is ignored', () => {
  const [st, my] = fresh();
  const saved = S.snapshot(LEVEL, st, my);
  saved.words[3].answer = 'TOKENS';
  const [st2, my2] = fresh();
  assert.equal(S.apply(saved, LEVEL, st2, my2), false);
  assert.equal(S.apply({ ...saved, levelId: 'pirates' }, LEVEL, st2, my2), false);
  assert.equal(S.apply(null, LEVEL, st2, my2), false);
});

test('totals carry over; bad numbers fall back to zero', () => {
  assert.deepEqual(S.totalsOf({ score: 900, coins: 61 }), { score: 900, coins: 61 });
  assert.deepEqual(S.totalsOf({ score: 'x', coins: -3 }), { score: 0, coins: 0 });
});

test('a transfer accepts partial play and rejects malformed guesses and other levels', () => {
  const [st, my] = fresh();
  L.selectWord(st, 0);
  type(st, 'SIDES');
  L.submit(st);
  const data = S.snapshot(LEVEL, st, my);
  assert.ok(S.validTransfer(data, LEVEL));
  assert.equal(S.validTransfer(data, { ...LEVEL, id: 'other' }), false);
  data.words[0].guesses[0].feedback.pop();
  assert.equal(S.validTransfer(data, LEVEL), false);
});
