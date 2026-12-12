import { test } from 'node:test';
import assert from 'node:assert/strict';
import * as M from '../src/game/mystery.js';
import { MYSTERY, REWARDS } from '../src/data/config.js';

const level = () => ({ score: 100, coins: 5 });
const type = (m, s) => s.split('').forEach((c) => M.typeLetter(m, c));
// Free-length rules (length hint off), then the length-shown mode below.
const LEVEL = { mystery: 'CIRCUS', mysteryAccept: ['Big Top'], mysteryShowLength: false };
const CARNIVAL = { mystery: 'CARNIVAL' };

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

test('length shown: 8 blank slots for CARNIVAL, capped at 8, must fill all', () => {
  const m = M.createMystery(CARNIVAL), lv = level();
  assert.equal(MYSTERY.showLength, true);
  assert.equal(m.slots, 8);
  type(m, 'CARNIVALS');
  assert.equal(m.input, 'CARNIVAL'); // ninth letter refused
  M.backspace(m);
  assert.deepEqual(M.submit(m, lv), { status: 'short' }); // 7 of 8: no try used
  assert.equal(M.triesLeft(m), MYSTERY.tries);
  type(m, 'L');
  assert.equal(M.submit(m, lv).status, 'solved');
});

test('length shown: CIRCUS (6) cannot even be entered as 8; a wrong 8-letter word uses a try', () => {
  const m = M.createMystery(CARNIVAL), lv = level();
  type(m, 'CIRCUS');
  assert.equal(M.submit(m, lv).status, 'short');
  M.clear(m);
  type(m, 'FAIRGROU');
  assert.deepEqual(M.submit(m, lv), { status: 'wrong', triesLeft: MYSTERY.tries - 1 });
});
