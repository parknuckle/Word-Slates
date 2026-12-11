// Pure game rules — no DOM. Feedback values:
//   'correct' (green), 'present' (gold), 'absent' (dark wood); untried = undefined.

export const RANK = { absent: 1, present: 2, correct: 3 };

/** Wordle-style scoring with correct duplicate-letter handling. */
export function scoreGuess(guess, answer) {
  guess = guess.toUpperCase();
  answer = answer.toUpperCase();
  if (guess.length !== answer.length) throw new Error('guess length mismatch');
  const result = new Array(guess.length).fill('absent');
  const remaining = {};
  // Pass 1: exact matches; count the answer letters left over.
  for (let i = 0; i < answer.length; i++) {
    if (guess[i] === answer[i]) result[i] = 'correct';
    else remaining[answer[i]] = (remaining[answer[i]] || 0) + 1;
  }
  // Pass 2: misplaced letters, only as many as remain unmatched.
  for (let i = 0; i < guess.length; i++) {
    if (result[i] === 'correct') continue;
    const ch = guess[i];
    if (remaining[ch] > 0) {
      result[i] = 'present';
      remaining[ch]--;
    }
  }
  return result;
}

/** Best-known state of each letter across a word's guesses (for the keyboard). */
export function letterStates(guesses) {
  const states = {};
  for (const { letters, feedback } of guesses) {
    for (let i = 0; i < letters.length; i++) {
      const ch = letters[i];
      if (!states[ch] || RANK[feedback[i]] > RANK[states[ch]]) states[ch] = feedback[i];
    }
  }
  return states;
}
