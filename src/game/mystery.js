// Mystery Bonus round: name the theme that connects the level's words.
// Shows the answer's length as blank tiles (or free length if turned off),
// a few tries, bonus paid once. No DOM.
import { MYSTERY, REWARDS } from '../data/config.js';

/** Letters only, upper case: "big top" and "Big-Top" both become BIGTOP. */
export const normaliseAnswer = (s) => s.toUpperCase().replace(/[^A-Z]/g, '');

export function createMystery(level) {
  const accepted = new Set([level.mystery, ...(level.mysteryAccept || [])].map(normaliseAnswer));
  const showLength = level.mysteryShowLength ?? MYSTERY.showLength;
  const length = normaliseAnswer(level.mystery).length;
  return {
    accepted,
    slots: showLength ? length : 0, // blank tiles to show (0 = no length hint)
    min: showLength ? length : MYSTERY.minLength,
    max: showLength ? length : MYSTERY.maxLength,
    input: '',
    triesUsed: 0,
    status: 'open', // 'open' | 'solved' | 'missed'
  };
}

export const triesLeft = (m) => MYSTERY.tries - m.triesUsed;

export function typeLetter(m, ch) {
  if (m.status !== 'open' || m.input.length >= m.max) return false;
  m.input += ch.toUpperCase();
  return true;
}

export function backspace(m) {
  if (m.status !== 'open' || !m.input) return false;
  m.input = m.input.slice(0, -1);
  return true;
}

export function clear(m) {
  if (m.status !== 'open' || !m.input) return false;
  m.input = '';
  return true;
}

/**
 * Submit the entry. Returns:
 *   { status: 'empty' | 'short' }        refused, no try used (short: not
 *                                        every tile filled, or too short)
 *   { status: 'solved', points, coins }  bonus added to the level score/coins
 *   { status: 'wrong', triesLeft }       entry cleared (no hint left behind)
 *   { status: 'missed' }                 out of tries: round over, no bonus
 * The answer itself is never returned for a wrong entry.
 */
export function submit(m, level) {
  if (m.status !== 'open') return null;
  if (!m.input) return { status: 'empty' };
  if (m.input.length < m.min) return { status: 'short' };
  if (m.accepted.has(normaliseAnswer(m.input))) {
    m.status = 'solved';
    level.score += REWARDS.mysteryPoints;
    level.coins += REWARDS.mysteryCoins;
    return { status: 'solved', points: REWARDS.mysteryPoints, coins: REWARDS.mysteryCoins };
  }
  m.triesUsed++;
  m.input = '';
  if (triesLeft(m) <= 0) {
    m.status = 'missed';
    return { status: 'missed' };
  }
  return { status: 'wrong', triesLeft: triesLeft(m) };
}
