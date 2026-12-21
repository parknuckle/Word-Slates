// Menu, Settings and How to Play panels (one overlay above every screen).
import { tile } from './tiles.js';
import { BASE_GUESSES, BONUS_COSTS } from '../data/config.js';

const $ = (id) => document.getElementById(id);

export function createPanels(audio) {
  const overlay = $('overlay');
  const panels = { transfer: $('p-transfer'), menu: $('p-menu'), settings: $('p-settings'), howto: $('p-howto') };
  let current = null;
  let returnTo = null; // the panel How to Play goes back to
  let lastFocus = null;

  function open(name, from = null) {
    if (!overlay.hidden && current === name) return;
    if (overlay.hidden) lastFocus = document.activeElement;
    if (name === 'howto') returnTo = from;
    for (const [k, el] of Object.entries(panels)) el.hidden = k !== name;
    current = name;
    overlay.hidden = false;
    if (name === 'settings') syncSettings();
    panels[name].scrollTop = 0;
    const steps = $('howto-steps');
    if (name === 'howto') steps.scrollTop = 0;
    panels[name].querySelector('button')?.focus({ preventScroll: true });
  }

  function close() {
    overlay.hidden = true;
    current = null;
    returnTo = null;
    lastFocus?.focus?.({ preventScroll: true });
  }

  function back() {
    if (current === 'howto' && returnTo) open(returnTo);
    else close();
  }

  overlay.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (e.target === overlay) { close(); return; }
    if (!b) return;
    if (b.dataset.open) open(b.dataset.open, current);
    else if ('close' in b.dataset) close();
    else if ('back' in b.dataset) back();
  });

  // ---------- Settings ----------
  const sw = { sfxOn: $('sw-sfx'), musicOn: $('sw-music') };
  const vol = { sfxVolume: $('vol-sfx'), musicVolume: $('vol-music') };
  const note = $('audio-note');

  function syncSettings() {
    const s = audio.settings;
    for (const [k, el] of Object.entries(sw)) el.setAttribute('aria-checked', String(s[k]));
    for (const [k, el] of Object.entries(vol)) {
      el.value = Math.round(s[k] * 100);
      el.style.setProperty('--v', `${el.value}%`);
      el.disabled = !s[k === 'sfxVolume' ? 'sfxOn' : 'musicOn'];
    }
    $('test-sfx').disabled = !s.sfxOn;
  }
  for (const [k, el] of Object.entries(sw)) {
    el.addEventListener('click', () => {
      audio.set({ [k]: !audio.settings[k] });
      syncSettings();
    });
  }
  for (const [k, el] of Object.entries(vol)) {
    el.addEventListener('input', () => {
      el.style.setProperty('--v', `${el.value}%`);
      audio.set({ [k]: Number(el.value) / 100 });
    });
  }
  $('test-sfx').addEventListener('click', async () => {
    const ok = await audio.previewSfx();
    note.textContent = ok ? '' : 'Sound effects are off.';
  });
  $('test-music').addEventListener('click', async () => {
    await audio.previewMusic();
    note.textContent = audio.settings.musicOn ? 'The music is playing.' : 'Playing a short preview (music is off).';
  });

  buildHowTo();

  return {
    open, close,
    get isOpen() { return !overlay.hidden; },
  };
}

// ---------- How to Play: six short illustrated steps ----------
function buildHowTo() {
  const ol = $('howto-steps');
  const row = (letters, states = [], cls = '') => {
    const r = document.createElement('div');
    r.className = 'mini-row ' + cls;
    [...letters].forEach((ch, i) => r.append(tile(ch === '_' ? '' : ch, states[i] || '')));
    return r;
  };
  const step = (n, title, text, ...visuals) => {
    const li = document.createElement('li');
    li.className = 'step';
    const h = document.createElement('h3');
    h.innerHTML = `<span class="num">${n}</span>`;
    h.append(title);
    const p = document.createElement('p');
    p.textContent = text;
    const fig = document.createElement('div');
    fig.className = 'fig';
    fig.append(...visuals);
    li.append(h, p, fig);
    ol.append(li);
  };

  // 1 — choose a word
  const board = document.createElement('div');
  board.className = 'mini-board';
  board.append(row('_____'), row('______', [], 'picked'), row('_____'));
  step(1, 'Choose a Word', 'Tap one of the five hidden words on the board.', board);

  // 2 — guess
  step(2, 'Guess', `Type a real word with the letter keys and press Submit. Each word has ${BASE_GUESSES} guesses. A guess that isn't a word won't use one up.`,
    row('CRANE', [], 'typed'));

  // 3 — clues
  const legend = document.createElement('div');
  legend.className = 'legend';
  for (const [state, name, text] of [
    ['correct', 'Green', 'Right letter, right spot'],
    ['present', 'Gold', 'Right letter, wrong spot'],
    ['absent', 'Dark', 'Not in the word'],
    ['', 'Cream', 'Not tried yet'],
  ]) {
    const item = document.createElement('div');
    item.className = 'legend-item';
    const t = tile('A', state);
    const label = document.createElement('span');
    label.innerHTML = `<b>${name}</b> ${text}`;
    item.append(t, label);
    legend.append(item);
  }
  step(3, 'Read the Clues', 'After each guess the tiles change color:',
    row('PLANT', ['present', 'absent', 'correct', 'absent', 'correct']), legend);

  // 4 — all five
  const five = document.createElement('div');
  five.className = 'mini-board solved';
  ['_____', '______', '_____', '______', '_____'].forEach((w) => {
    const r = row(w.replace(/_/g, 'A'), [...w].map(() => 'correct'));
    r.querySelectorAll('.tile').forEach((t) => (t.textContent = ''));
    five.append(r);
  });
  step(4, 'Solve All Five', 'Finish all five hidden words to unlock the Mystery Bonus. (A word whose guesses run out counts as finished.)', five);

  // 5 — mystery
  step(5, 'Solve the Mystery', 'Work out what connects the five words. Type the theme into the blank tiles to open the chest and win the bonus.',
    row('________', [], 'blank-row'));

  // 6 — bonus guesses
  const bonus = document.createElement('div');
  bonus.className = 'bonus-demo';
  BONUS_COSTS.forEach((cost, i) => {
    const r = row('_____', Array(5).fill('locked'), 'locked-row');
    const pill = document.createElement('span');
    pill.className = 'mini-pill';
    pill.textContent = `-${cost} Coins`;
    r.append(pill);
    bonus.append(r);
  });
  step(6, 'Bonus Guesses',
    `Out of guesses? Tap a gray row to buy one more: the 5th guess costs ${BONUS_COSTS[0]} coins, then the 6th costs ${BONUS_COSTS[1]}. You'll see the price and your coins and must confirm first, so nothing is spent by accident. Earn coins by solving words.`,
    bonus);
}
