// Solve Mode: six guess rows for the open word (4 included + 2 coin rows),
// the entry rack and the A–Z keyboard.
import { tile } from './tiles.js';
import { letterStates } from '../game/rules.js';
import { BASE_GUESSES, BONUS_COSTS } from '../data/config.js';
import { allowedGuesses, guessesLeft } from '../game/level.js';

const KEY_ROWS = ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM']; // phone (QWERTY) order
// Row bands in the Solve Mode artwork (stage px): top and height.
const ROWS = [[205, 88], [308, 88], [413, 88], [518, 88], [622, 77], [715, 77]];
const BOARD_W = 880; // usable width inside the guess board
const RACK_W = 640;

export function buildKeyboard(el, onKey) {
  el.replaceChildren(
    ...KEY_ROWS.map((r) => {
      const row = document.createElement('div');
      row.className = 'krow';
      for (const ch of r) {
        const k = tile(ch, '', 'button');
        k.dataset.key = ch;
        k.setAttribute('aria-label', ch);
        k.addEventListener('click', () => onKey(ch));
        row.append(k);
      }
      return row;
    })
  );
}

/** ui: { reveal: index of a guess row to animate } */
export function renderSolve(dom, state, onBonusTap, ui = {}) {
  const w = state.words[state.selected];
  if (!w) return;
  const n = w.answer.length;
  const tw = Math.min(95, (BOARD_W - 9 * (n - 1)) / n);
  const gap = Math.min(9, tw * 0.1);

  // ---- six guess rows ----
  const rows = ROWS.map(([top, h], r) => {
    const row = document.createElement('div');
    const bonusTier = r - BASE_GUESSES; // 0 or 1 for the coin rows
    const locked = bonusTier >= 0 && w.bonus <= bonusTier;
    const g = w.guesses[r];
    row.className = 'grow' + (locked ? ' locked' : '') + (r === w.guesses.length && !locked && w.status === 'open' ? ' next' : '');
    row.style.top = `${100 * (top + h / 2 - 192) / 616}%`;
    row.style.setProperty('--max-scale', BOARD_W / (n * tw + (n - 1) * gap));
    row.style.height = `${h}px`;
    row.style.setProperty('--tw', `${tw}px`);
    row.style.setProperty('--th', `${Math.min(h, tw * 0.93)}px`);
    row.style.gap = `${gap}px`;
    for (let i = 0; i < n; i++) {
      const t = tile(g ? g.letters[i] : '', locked ? 'locked' : g ? g.feedback[i] : '');
      if (g && ui.reveal === r) { t.classList.add('flip'); t.style.setProperty('--i', i); }
      row.append(t);
    }
    if (locked) {
      const cost = BONUS_COSTS[bonusTier];
      const pill = document.createElement('button');
      pill.className = 'coin-pill' + (bonusTier > w.bonus ? ' later' : '');
      pill.innerHTML = `<span>-${cost} Coins</span>`;
      pill.setAttribute('aria-label', `Buy guess ${r + 1} for ${cost} coins`);
      pill.addEventListener('click', () => onBonusTap(bonusTier));
      row.addEventListener('click', (e) => { if (e.target === row || e.target.classList.contains('tile')) onBonusTap(bonusTier); });
      row.append(pill);
    }
    return row;
  });
  dom.rows.replaceChildren(...rows);

  // ---- entry rack ----
  const rw = Math.min(88, (RACK_W - 8 * (n - 1)) / n);
  dom.rack.style.setProperty('--rw', `${rw}px`);
  const rack = [];
  for (let i = 0; i < n; i++) {
    const ch = w.input[i] || '';
    rack.push(tile(ch, ch ? '' : 'empty'));
  }
  dom.rack.replaceChildren(...rack);

  // ---- keyboard: best-known colour per letter for this word only ----
  const ks = letterStates(w.guesses);
  for (const k of dom.keyboard.querySelectorAll('[data-key]')) {
    k.className = 'tile' + (ks[k.dataset.key] ? ' ' + ks[k.dataset.key] : '');
  }
  const canType = w.status === 'open' && guessesLeft(w) > 0 && !ui.busy;
  dom.keyboard.classList.toggle('off', !canType);
  dom.submit.disabled = !canType || w.input.length !== n;
  dom.clear.disabled = !canType || !w.input;
  dom.back.disabled = !canType || !w.input;
  dom.rows.dataset.allowed = allowedGuesses(w);
}
