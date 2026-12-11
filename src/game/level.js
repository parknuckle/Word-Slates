// Level state: one independent record per word, plus the level's score and
// coins. No DOM here.
import { BASE_GUESSES, BONUS_COSTS, REWARDS, STARTING_COINS, POINTS_BY_LENGTH } from '../data/config.js';
import { scoreGuess } from './rules.js';

export function createLevelState(level, { coins = STARTING_COINS, score = 0 } = {}) {
  return {
    levelId: level.id,
    selected: null, // index of the word open in Solve Mode
    score,
    coins,
    words: level.words.map((entry) => ({
      answer: entry.answer.toUpperCase(),
      points: entry.points ?? POINTS_BY_LENGTH[entry.answer.length], // from the level data
      status: 'open', // 'open' | 'solved' | 'lost'
      guesses: [], // [{ letters: 'ABCD', feedback: [...] }]
      input: '', // letters typed but not submitted
      bonus: 0, // bonus rows bought (0, 1 or 2)
    })),
  };
}

export const MAX_GUESSES = BASE_GUESSES + BONUS_COSTS.length;
export const allowedGuesses = (w) => BASE_GUESSES + w.bonus;
export const guessesLeft = (w) => allowedGuesses(w) - w.guesses.length;
export const isPlayable = (w) => w.status === 'open';
export const allAttempted = (s) => s.words.every((w) => w.status !== 'open');
/** Cost of the next bonus row, or null if both are bought. */
export const nextBonusCost = (w) => (w.bonus < BONUS_COSTS.length ? BONUS_COSTS[w.bonus] : null);
/** Out of tries but a bonus row could still save it: buy or give up. */
export const needsDecision = (w) => isPlayable(w) && guessesLeft(w) === 0;

export function selectWord(state, index) {
  const w = state.words[index];
  if (!w || !isPlayable(w)) return false;
  state.selected = index;
  return true;
}

export function deselect(state) {
  state.selected = null;
}

const current = (s) => (s.selected == null ? null : s.words[s.selected]);

export function typeLetter(state, ch) {
  const w = current(state);
  if (!w || !isPlayable(w) || guessesLeft(w) === 0 || w.input.length >= w.answer.length) return false;
  w.input += ch.toUpperCase();
  return true;
}

export function backspace(state) {
  const w = current(state);
  if (!w || !w.input) return false;
  w.input = w.input.slice(0, -1);
  return true;
}

export function clearInput(state) {
  const w = current(state);
  if (!w || !w.input) return false;
  w.input = '';
  return true;
}

/**
 * Submit the typed guess. Only a complete guess that is a recognised word
 * consumes a try; a non-word returns { status: 'invalid' } and changes nothing.
 */
export function submit(state, isWord = () => true) {
  const w = current(state);
  if (!w || !isPlayable(w) || guessesLeft(w) === 0 || w.input.length !== w.answer.length) return null;
  if (w.input !== w.answer && !isWord(w.input)) return { status: 'invalid' };
  const feedback = scoreGuess(w.input, w.answer);
  w.guesses.push({ letters: w.input, feedback });
  w.input = '';
  if (feedback.every((f) => f === 'correct')) {
    w.status = 'solved';
    const unused = Math.max(0, BASE_GUESSES - w.guesses.length);
    const points = w.points + REWARDS.pointsPerGuessLeft * unused;
    const coins = REWARDS.wordCoins + REWARDS.coinsPerGuessLeft * unused;
    state.score += points;
    state.coins += coins;
    return { feedback, status: 'solved', points, coins };
  }
  if (guessesLeft(w) === 0 && nextBonusCost(w) == null) w.status = 'lost';
  return { feedback, status: w.status, needsDecision: needsDecision(w) };
}

/**
 * Buy bonus row `tier` (0 = row 5 / 10 coins, 1 = row 6 / 30 coins) for the
 * open word. Returns { ok: true, cost } or { ok: false, reason } where reason is
 * 'closed' | 'owned' | 'order' | 'funds'. Coins only move when ok.
 */
export function buyBonus(state, tier) {
  const w = current(state);
  if (!w || !isPlayable(w)) return { ok: false, reason: 'closed' };
  if (tier < w.bonus) return { ok: false, reason: 'owned' };
  if (tier > w.bonus) return { ok: false, reason: 'order' };
  const cost = BONUS_COSTS[tier];
  if (cost == null) return { ok: false, reason: 'owned' };
  if (state.coins < cost) return { ok: false, reason: 'funds', cost };
  state.coins -= cost;
  w.bonus++;
  return { ok: true, cost };
}

/** Accept the loss of a word that is out of tries. */
export function giveUp(state) {
  const w = current(state);
  if (!w || !needsDecision(w)) return false;
  w.status = 'lost';
  return true;
}
