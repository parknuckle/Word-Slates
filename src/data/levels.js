// Level data and tunable numbers. Each level lists its hidden words (any count,
// any length) and the mystery answer that connects them. Board rows appear in
// the order listed.

export const BASE_GUESSES = 4; // included with every word
export const BONUS_COSTS = [10, 30]; // coin price of guess 5, then guess 6

// First-pass placeholder rewards — tune after playtesting.
// "Unused guesses" counts only the four included guesses.
export const REWARDS = {
  wordPoints: 100,
  wordCoins: 10,
  pointsPerGuessLeft: 25,
  coinsPerGuessLeft: 2,
  mysteryPoints: 500,
  mysteryCoins: 50,
  allWordsBonusPoints: 250,
  allWordsBonusCoins: 25,
};

export const STARTING_COINS = 0;

export const LEVELS = [
  {
    id: 'circus',
    words: ['TENT', 'CLOWN', 'ELEPHANT', 'ACROBAT', 'LION', 'POPCORN', 'RINGMASTER'],
    mystery: 'CIRCUS',
  },
];
