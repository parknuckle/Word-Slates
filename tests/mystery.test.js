import { test } from 'node:test';
import assert from 'node:assert/strict';
import * as M from '../src/game/mystery.js';
import { MYSTERY, REWARDS } from '../src/data/config.js';

const level = () => ({ score: 100, coins: 5 });
const type = (m, s) => s.split('').forEach((c) => M.typeLetter(m, c));
const LEVEL = { mystery: 'CIRCUS', mysteryAccept: ['Big Top'] };

test('starts blank; typing, backspace and clear edit freely', () => {
  const m = M.createMystery(LEVEL);
  assert.equal(m.input, '');
  type(m, 'CIRCA');
  M.backspace(m); M.backspace(m);
  type(m, 'CUS');
  assert.equal(m.input, 'CIRCUS');
  M.clear(m);
  assert.equal(m.input, '');
});

test('entry length is free up to the max, not tied to the answer', () => {
  const m = M.createMystery(LEVEL);
  type(m, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ');
  assert.equal(m.input.length, MYSTERY.maxLength);
});

test('empty and too-short entries are refused without using a try', () => {
  const m = M.createMystery(LEVEL), lv = level();
  assert.equal(M.submit(m, lv).status, 'empty');
  type(m, 'CI');
  assert.equal(M.submit(m, lv).status, 'short');
  assert.equal(M.triesLeft(m), MYSTERY.tries);
});

test('correct answer (any case, alternates allowed) pays the bonus once', () => {
  const m = M.createMystery(LEVEL), lv = level();
  type(m, 'BIGTOP');
  const r = M.submit(m, lv);
  assert.deepEqual(r, { status: 'solved', points: REWARDS.mysteryPoints, coins: REWARDS.mysteryCoins });
  assert.equal(lv.score, 100 + REWARDS.mysteryPoints);
  assert.equal(lv.coins, 5 + REWARDS.mysteryCoins);
  assert.equal(M.submit(m, lv), null); // no second payout
});

test('wrong answers use tries, clear the entry, never reveal the answer, then end the round', () => {
  const m = M.createMystery(LEVEL), lv = level();
  for (let i = 1; i < MYSTERY.tries; i++) {
    type(m, 'CARNIVAL');
    const r = M.submit(m, lv);
    assert.deepEqual(r, { status: 'wrong', triesLeft: MYSTERY.tries - i });
    assert.equal(m.input, '');
    assert.ok(!JSON.stringify(r).includes('CIRCUS'));
  }
  type(m, 'FAIR');
  assert.deepEqual(M.submit(m, lv), { status: 'missed' });
  assert.equal(lv.score, 100); // no bonus
  assert.equal(M.typeLetter(m, 'A'), false);
});
