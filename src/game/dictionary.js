// Guess dictionary: which words a player may submit. Kept apart from the level
// answers — any accepted English word can be guessed, answer or not.
//   data/dictionary/words.txt  generated list (tools/build_dictionary.py)
//   data/dictionary/allow.txt  extra words to accept
//   data/dictionary/deny.txt   words to refuse

const parse = (text) =>
  text.split(/\r?\n/).map((l) => l.trim().toUpperCase()).filter((l) => l && !l.startsWith('#'));

/** extra: words always accepted (the level answers). */
export function createDictionary({ words = '', allow = '', deny = '' }, extra = []) {
  const set = new Set(parse(words));
  for (const w of parse(allow)) set.add(w);
  for (const w of extra) set.add(w.toUpperCase());
  for (const w of parse(deny)) set.delete(w);
  return { has: (w) => set.has(w.toUpperCase()), size: set.size };
}

export async function loadDictionary(base = 'data/dictionary/', extra = []) {
  const get = (f) => fetch(base + f).then((r) => (r.ok ? r.text() : ''));
  const [words, allow, deny] = await Promise.all([get('words.txt'), get('allow.txt'), get('deny.txt')]);
  if (!words) throw new Error('guess dictionary did not load');
  return createDictionary({ words, allow, deny }, extra);
}
