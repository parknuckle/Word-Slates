// Main word board: one row of blank tiles per hidden word.
import { tile } from './tiles.js';

const AREA_W = 660; // usable width inside the marquee frame (stage px)
const AREA_H = 405; // usable height
const BASE = { w: 57, h: 47, gap: 4.5, pitch: 57.5 }; // tile size in the artwork

export function renderBoard(el, state, onSelect) {
  const longest = Math.max(...state.words.map((w) => w.answer.length));
  const rows = state.words.length;
  // Shrink tiles only when a level has more/longer words than the artwork shows.
  const k = Math.min(1, AREA_W / (longest * (BASE.w + BASE.gap) + 2 * BASE.h), AREA_H / (rows * BASE.pitch));
  el.style.setProperty('--tw', `${BASE.w * k}px`);
  el.style.setProperty('--th', `${BASE.h * k}px`);
  el.style.setProperty('--gap', `${BASE.gap * k}px`);
  el.style.gap = `${(BASE.pitch - BASE.h) * k}px`;

  el.replaceChildren(
    ...state.words.map((w, i) => {
      const row = document.createElement('div');
      row.className = `row ${w.status}` + (state.selected === i ? ' selected' : '');
      row.setAttribute('role', 'listitem');
      row.setAttribute('aria-label', `Word ${i + 1}, ${w.answer.length} letters, ${w.status}`);
      for (let j = 0; j < w.answer.length; j++) {
        // Blank until solved. Lost words stay hidden until the mystery round.
        row.append(tile(w.status === 'solved' ? w.answer[j] : '', w.status === 'lost' ? 'lost' : ''));
      }
      if (w.status !== 'open') {
        const b = document.createElement('div');
        b.className = 'badge ' + (w.status === 'solved' ? 'check' : 'cross');
        if (w.status === 'lost') b.textContent = '✕';
        row.append(b);
      } else {
        row.addEventListener('click', () => onSelect(i));
      }
      return row;
    })
  );
}
