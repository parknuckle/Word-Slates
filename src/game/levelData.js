// Reading and checking level content (data/levels.json). No DOM.
import { ANSWER_LENGTH, POINTS_BY_LENGTH } from '../data/config.js';

/** Normalise one level from the JSON file. */
export function normaliseLevel(raw) {
  return {
    ...raw,
    mystery: raw.mystery.toUpperCase(),
    words: raw.words.map((w) => {
      const answer = w.answer.toUpperCase();
      return {
        ...w,
        answer,
        letters: w.letters ?? answer.length,
        points: w.points ?? POINTS_BY_LENGTH[answer.length],
      };
    }),
  };
}

/**
 * Check a level against the permanent word rules. Returns a list of problems
 * (empty when the level is fine). isWord, if given, checks answers are in the
 * guess dictionary too.
 */
export function checkLevel(level, isWord) {
  const problems = [];
  const where = (w) => `${level.id}: ${w.answer}`;
  let lastAssoc = -Infinity;
  for (const w of level.words) {
    const n = w.answer.length;
    if (!/^[A-Z]+$/.test(w.answer)) problems.push(`${where(w)} must be letters only`);
    if (n < ANSWER_LENGTH.min || n > ANSWER_LENGTH.max) problems.push(`${where(w)} must be ${ANSWER_LENGTH.min}-${ANSWER_LENGTH.max} letters`);
    if (w.letters !== n) problems.push(`${where(w)} says ${w.letters} letters but has ${n}`);
    if (w.answer === level.mystery) problems.push(`${where(w)} gives away the mystery`);
    if (isWord && !isWord(w.answer)) problems.push(`${where(w)} is not in the dictionary`);
    if (!(w.association >= lastAssoc)) problems.push(`${where(w)} is out of order: clues must run from indirect to direct`);
    lastAssoc = w.association;
  }
  // Longer answers pay more: every 6 beats every 5, every 7 beats every 6.
  for (const a of level.words) for (const b of level.words) {
    if (a.answer.length > b.answer.length && !(a.points > b.points)) {
      problems.push(`${level.id}: ${a.answer} (${a.answer.length} letters) must be worth more than ${b.answer} (${b.answer.length})`);
    }
  }
  return problems;
}
