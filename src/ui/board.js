// Main Board: one row of blank tiles per hidden word. Tap an open row to solve it.
import { tile } from './tiles.js';

const AREA_W = 660; // usable width inside the marquee frame (stage px)
const BASE = { w: 57, h: 47, gap: 4.5, pitch: 57.5 }; // tile size in the artwork

export function renderBoard(el, state, onSelect, { flash } = {}) {
  const AREA_H = el.offsetHeight - 6; // grows when the board is made taller
  const longest = Math.max(...state.words.map((w) => w.answer.length));
  const rows = state.words.length;
  // Tiles grow a little for short levels and shrink for big ones.
  const k = Math.min(1.45, AREA_W / (longest * (BASE.w + BASE.gap) + 2 * BASE.h), AREA_H / (rows * BASE.pitch));
  el.style.setProperty('--tw', `${BASE.w * k}px`);
  el.style.setProperty('--th', `${BASE.h * k}px`);
  el.style.setProperty('--gap', `${BASE.gap * k}px`);
  // Spread rows over a taller board, up to a comfortable gap.
  const minGap = (BASE.pitch - BASE.h) * k;
  const fill = (AREA_H - rows * BASE.h * k) / (rows + 1);
  el.style.gap = `${Math.max(minGap, Math.min(fill, BASE.h * k * 0.5))}px`;

  el.replaceChildren(
    ...state.words.map((w, i) => {
      const row = document.createElement('div');
      row.className = `row ${w.status}` + (w.guesses.length && w.status === 'open' ? ' started' : '') + (flash === i ? ' flash' : '');
      row.setAttribute('role', 'listitem');
      const started = w.status === 'open' && w.guesses.length ? `, ${w.guesses.length} guessed` : '';
      row.setAttribute('aria-label', `Word ${i + 1}, ${w.answer.length} letters, ${w.status}${started}`);
      for (let j = 0; j < w.answer.length; j++) {
        // Blank until solved. Lost words stay hidden until the mystery round.
        row.append(tile(w.status === 'solved' ? w.answer[j] : '', { solved: 'correct', lost: 'lost' }[w.status] || ''));
      }
      if (w.status !== 'open') {
        const b = document.createElement('div');
        b.className = 'badge ' + (w.status === 'solved' ? 'check' : 'cross');
        if (w.status === 'lost') b.textContent = '✕';
        row.append(b);
      } else {
        row.tabIndex = 0;
        row.addEventListener('click', () => onSelect(i));
        row.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') onSelect(i); });
      }
      return row;
    })
  );
}
