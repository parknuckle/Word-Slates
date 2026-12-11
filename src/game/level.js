// Level state: one independent record per word. No DOM here.
import { GUESSES_PER_WORD } from '../data/levels.js';
import { scoreGuess } from './rules.js';

export function createLevelState(level) {
  return {
    levelId: level.id,
    selected: null, // index of the word being worked on
    words: level.words.map((answer) => ({
      answer: answer.toUpperCase(),
      status: 'open', // 'open' | 'solved' | 'lost'
      guesses: [], // [{ letters: 'ABCD', feedback: [...] }]
      input: '', // letters typed but not submitted
    })),
  };
}

export const guessesLeft = (w) => GUESSES_PER_WORD - w.guesses.length;
export const isPlayable = (w) => w.status === 'open';
export const allAttempted = (s) => s.words.every((w) => w.status !== 'open');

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
  if (!w || !isPlayable(w) || w.input.length >= w.answer.length) return false;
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

/** Submit the typed guess. Only a complete guess consumes a try. */
export function submit(state) {
  const w = current(state);
  if (!w || !isPlayable(w) || w.input.length !== w.answer.length) return null;
  const feedback = scoreGuess(w.input, w.answer);
  w.guesses.push({ letters: w.input, feedback });
  w.input = '';
  if (feedback.every((f) => f === 'correct')) w.status = 'solved';
  else if (guessesLeft(w) === 0) w.status = 'lost';
  return { feedback, status: w.status };
}
