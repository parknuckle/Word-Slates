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
  minLength: 3, // shorter entries are refused without using a try
  maxLength: 14, // longest entry the board accepts
};
