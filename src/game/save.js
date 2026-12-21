// Saved progress: which level the player is on, the running score and coins,
// and how far they got in that level (each word's guesses, bonus rows bought,
// solved / lost, and the Mystery Bonus tries). No DOM; the caller stores the
// snapshot (localStorage in the browser).

/** Plain, JSON-safe copy of the progress worth keeping. */
export function snapshot(level, state, mystery) {
  return {
    v: 1,
    levelId: level.id,
    score: state.score,
    coins: state.coins,
    words: state.words.map((w) => ({
      answer: w.answer,
      status: w.status,
      guesses: w.guesses.map((g) => ({ letters: g.letters, feedback: [...g.feedback] })),
      input: w.input,
      bonus: w.bonus,
    })),
    mystery: { triesUsed: mystery.triesUsed, status: mystery.status, input: mystery.input },
  };
}

/**
 * Put saved progress back onto fresh level and mystery state. Returns false
 * (and changes nothing) if the save doesn't match this level's words, e.g.
 * after the level content was edited; the caller then starts the level fresh.
 */
export function apply(saved, level, state, mystery) {
  if (!saved || saved.v !== 1 || saved.levelId !== level.id) return false;
  if (!Array.isArray(saved.words) || saved.words.length !== state.words.length) return false;
  if (saved.words.some((w, i) => w.answer !== state.words[i].answer)) return false;
  state.score = num(saved.score, state.score);
  state.coins = num(saved.coins, state.coins);
  saved.words.forEach((sw, i) => {
    const w = state.words[i];
    w.status = ['open', 'solved', 'lost'].includes(sw.status) ? sw.status : 'open';
    w.guesses = Array.isArray(sw.guesses) ? sw.guesses.map((g) => ({ letters: String(g.letters), feedback: [...g.feedback] })) : [];
    w.input = typeof sw.input === 'string' ? sw.input : '';
    w.bonus = num(sw.bonus, 0);
  });
  const m = saved.mystery || {};
  mystery.triesUsed = num(m.triesUsed, 0);
  mystery.status = ['open', 'solved', 'missed'].includes(m.status) ? m.status : 'open';
  mystery.input = typeof m.input === 'string' ? m.input : '';
  return true;
}

/** Score and coins to carry into the next level, from any valid save. */
export const totalsOf = (saved) => ({ score: num(saved?.score, 0), coins: num(saved?.coins, 0) });

const num = (v, fallback) => (Number.isFinite(v) && v >= 0 ? v : fallback);

export function validTransfer(data, level) {
  const count = n => Number.isSafeInteger(n) && n >= 0;
  const letters = (text, max) => typeof text === 'string' && /^[A-Z]*$/.test(text) && text.length <= max;
  const m = data.mystery;
  return data.v === 1 && data.levelId === level.id && count(data.score) && count(data.coins)
    && m && count(m.triesUsed) && ['open', 'solved', 'missed'].includes(m.status)
    && letters(m.input, level.mystery.length)
    && Array.isArray(data.words) && data.words.length === level.words.length
    && data.words.every((w, i) => w.answer === level.words[i].answer
      && ['open', 'lost', 'solved'].includes(w.status) && count(w.bonus) && w.bonus <= 2
      && letters(w.input, w.answer.length) && Array.isArray(w.guesses) && w.guesses.length <= 4 + w.bonus
      && w.guesses.every(g => letters(g.letters, w.answer.length) && g.letters.length === w.answer.length
        && Array.isArray(g.feedback) && g.feedback.length === w.answer.length
        && g.feedback.every(f => ['correct', 'present', 'absent'].includes(f))));
}
