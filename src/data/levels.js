// Level data. Each level lists its hidden words (any count, any length) and the
// mystery answer that connects them. Board rows appear in the order listed.

export const GUESSES_PER_WORD = 5;

// First-pass rewards — tune after playtesting. Not used until Checkpoint 5.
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

export const LEVELS = [
  {
    id: 'circus',
    words: ['TENT', 'CLOWN', 'ELEPHANT', 'ACROBAT', 'LION', 'POPCORN', 'RINGMASTER'],
    mystery: 'CIRCUS',
  },
];
