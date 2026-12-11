// Lower workbench: label bar, answer rack, A–Z keyboard, controls, counters.
import { tile } from './tiles.js';
import { letterStates } from '../game/rules.js';
import { guessesLeft, allAttempted } from '../game/level.js';

const ROWS = ['ABCDEFGHI', 'JKLMNOPQR', 'STUVWXYZ'];
const RACK_W = 643; // usable rack width (stage px)

export function buildKeyboard(el, onKey) {
  el.replaceChildren(
    ...ROWS.map((r) => {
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

/** ui: { reveal: bool } — animate the rack after a submit. */
export function renderWorkbench(dom, state, ui = {}) {
  const w = state.selected == null ? null : state.words[state.selected];
  const idle = !w;

  // Label bar — never names the word.
  dom.labelBar.classList.toggle('centered', !!idle);
  if (idle) {
    dom.labelLeft.textContent = allAttempted(state) ? 'All words attempted — mystery round next' : 'Tap a word on the board to begin';
    dom.labelRight.textContent = '';
  } else {
    dom.labelLeft.textContent = `Word ${state.selected + 1} · ${w.answer.length} letters`;
    dom.labelRight.textContent = ui.message || `Guesses: ${guessesLeft(w)}`;
  }

  // Rack: typed letters, or the last submitted guess with its feedback.
  if (idle) {
    const hint = document.createElement('span');
    hint.className = 'rack-hint';
    hint.textContent = allAttempted(state) ? '' : 'Your guess goes here';
    dom.rack.replaceChildren(hint);
  } else {
    const n = w.answer.length;
    const tw = Math.min(72, (RACK_W - 8 * (n - 1)) / n);
    dom.rack.style.setProperty('--rw', `${tw}px`);
    dom.rack.style.fontSize = '';
    const last = w.guesses[w.guesses.length - 1];
    const showLast = !w.input && last;
    const tiles = [];
    for (let i = 0; i < n; i++) {
      const ch = showLast ? last.letters[i] : w.input[i] || '';
      const t = tile(ch, showLast ? last.feedback[i] : ch ? '' : 'empty');
      if (n > 8) t.style.fontSize = `${tw * 0.6}px`;
      if (showLast && ui.reveal) { t.classList.add('flip'); t.style.setProperty('--i', i); }
      tiles.push(t);
    }
    dom.rack.replaceChildren(...tiles);
  }

  // Keyboard colours for this word only.
  const ks = w ? letterStates(w.guesses) : {};
  for (const k of dom.keyboard.querySelectorAll('[data-key]')) {
    k.className = 'tile' + (ks[k.dataset.key] ? ' ' + ks[k.dataset.key] : '');
  }
  const locked = !!(idle || ui.busy);
  dom.keyboard.classList.toggle('off', locked);
  dom.controls.classList.toggle('off', locked);
  dom.submit.disabled = !w || w.input.length !== w.answer.length;
}

export function renderCounters(dom, score, coins) {
  dom.score.textContent = score.toLocaleString();
  dom.coins.textContent = coins.toLocaleString();
}
