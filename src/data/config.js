// Game tuning numbers. Level content (answers, mystery, points per word)
// lives in data/levels.json; the guess dictionary in data/dictionary/.

export const BASE_GUESSES = 4; // included with every word
export const BONUS_COSTS = [10, 30]; // coin price of guess 5, then guess 6

export const ANSWER_LENGTH = { min: 5, max: 7 };
// Default point value by answer length, used when a level entry gives none
// and by the level checks (7 letters must pay the most).
export const POINTS_BY_LENGTH = { 5: 100, 6: 150, 7: 200 };

// First-pass placeholder rewards — tune after playtesting.
// "Unused guesses" counts only the four included guesses.
export const REWARDS = {
  wordCoins: 10,
  pointsPerGuessLeft: 25,
  coinsPerGuessLeft: 2,
  mysteryPoints: 500, // Mystery Bonus (placeholder, shown on the reward panel)
  mysteryCoins: 50,
  allWordsBonusPoints: 250,
  allWordsBonusCoins: 25,
};

export const STARTING_COINS = 0;

// Mystery Bonus round. Placeholders to tune; the reward is REWARDS.mystery*.
export const MYSTERY = {
  tries: 3, // wrong answers allowed before the round ends without the bonus
  // Show one blank tile per letter of the answer (an intentional clue). A
  // level can override with "mysteryShowLength" in data/levels.json. When on,
  // entries are capped at that length and must fill every tile.
  showLength: true,
  minLength: 3, // free-length mode: shorter entries are refused, no try used
  maxLength: 14, // free-length mode: longest entry the board accepts
};
