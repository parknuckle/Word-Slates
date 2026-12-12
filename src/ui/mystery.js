// Mystery Bonus screen: typed tiles (no length hint), reveal and completion cards.
import { tile } from './tiles.js';
import { MYSTERY, REWARDS } from '../data/config.js';

const ENTRY_W = 820; // usable width inside the entry board (stage px)
const TILE = 84, GAP = 8;

/**
 * Entry board. With the length shown: a row of blank wooden tiles that fill
 * left to right. Otherwise: empty until typing, one tile per letter.
 */
export function renderEntry(el, m) {
  const n = m.input.length;
  const count = m.slots || n;
  const tw = count ? Math.min(TILE, (ENTRY_W - GAP * (count - 1)) / count) : TILE;
  el.style.setProperty('--mt', `${tw}px`);
  el.classList.toggle('slots', !!m.slots);
  const tiles = [];
  for (let i = 0; i < count; i++) {
    const t = tile(m.input[i] || '', i < n ? '' : 'blank');
    if (i === n - 1) t.classList.add('drop');
    tiles.push(t);
  }
  el.replaceChildren(...tiles);
  const of = m.slots ? ` (${n} of ${m.slots} letters)` : '';
  el.setAttribute('aria-label', n ? `Your answer: ${m.input}${of}` : m.slots ? `Your answer: ${m.slots} blank letters` : 'Your answer: empty');
}

export function renderControls(dom, m, busy) {
  const open = m.status === 'open' && !busy;
  dom.keyboard.classList.toggle('off', !open);
  dom.clear.disabled = !open || !m.input;
  dom.back.disabled = !open || !m.input;
  dom.submit.disabled = !open || m.input.length < (m.slots ? 1 : MYSTERY.minLength);
}

export function renderReward(el) {
  el.textContent = `Theme Bonus: ${REWARDS.mysteryPoints.toLocaleString()} Points • ${REWARDS.mysteryCoins.toLocaleString()} Coins`;
}

/** After a correct answer: the celebration line and every level word. */
export function fillReveal(dom, level, title, gain) {
  dom.unlocked.textContent = title;
  dom.gain.textContent = `+${gain.points.toLocaleString()} points  ·  +${gain.coins.toLocaleString()} coins`;
  dom.words.replaceChildren(...level.words.map((w) => {
    const row = document.createElement('div');
    row.className = 'wrow ' + w.status;
    for (const ch of w.answer) row.append(tile(ch, w.status === 'solved' ? 'correct' : 'lost'));
    return row;
  }));
}

export function fillComplete(dom, state, mystery) {
  const solved = state.words.filter((w) => w.status === 'solved').length;
  const total = state.words.length;
  const line = mystery.status === 'solved' ? 'Mystery Bonus earned.' : 'The theme stays a mystery this time.';
  dom.summary.textContent = `${solved} of ${total} words solved. ${line}`;
  dom.score.textContent = state.score.toLocaleString();
  dom.coins.textContent = state.coins.toLocaleString();
}
