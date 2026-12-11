import { LEVELS } from './data/levels.js';
import * as L from './game/level.js';
import { fitStage } from './ui/fit.js';
import { renderBoard, renderHistory } from './ui/board.js';
import { buildKeyboard, renderWorkbench, renderCounters } from './ui/workbench.js';

const $ = (id) => document.getElementById(id);
const dom = {
  stage: $('stage'), board: $('board'), history: $('history'), labelBar: document.querySelector('.label-bar'),
  labelLeft: $('label-left'), labelRight: $('label-right'), rack: $('rack-tiles'),
  keyboard: $('keyboard'), controls: document.querySelector('.controls'),
  submit: $('btn-submit'), score: $('score'), coins: $('coins'),
};

const state = L.createLevelState(LEVELS[0]);
let ui = {};
let score = 0, coins = 0; // scoring arrives in Checkpoint 5

function render() {
  renderBoard(dom.board, state, onSelect);
  renderHistory(dom.history, state);
  renderWorkbench(dom, state, ui);
  renderCounters(dom, score, coins);
}

function onSelect(i) {
  if (ui.busy) return;
  if (state.selected === i) L.deselect(state);
  else L.selectWord(state, i);
  ui = {};
  render();
}

function onKey(ch) {
  if (ui.busy) return;
  if (L.typeLetter(state, ch)) { ui = {}; render(); }
}

function onSubmit() {
  if (ui.busy) return;
  const w = state.words[state.selected];
  if (!w) return;
  if (w.input.length !== w.answer.length) { shake(); return; }
  const res = L.submit(state);
  if (res.status === 'open') { ui = { reveal: true }; render(); return; }
  // Solved or lost: show the result, then return to the board.
  ui = { reveal: true, busy: true, message: res.status === 'solved' ? 'Solved!' : 'Out of guesses' };
  render();
  setTimeout(() => { L.deselect(state); ui = {}; render(); }, res.status === 'solved' ? 1500 : 1900);
}

function shake() {
  dom.rack.classList.remove('shake');
  void dom.rack.offsetWidth;
  dom.rack.classList.add('shake');
}

buildKeyboard(dom.keyboard, onKey);
$('btn-clear').addEventListener('click', () => { if (!ui.busy && L.clearInput(state)) render(); });
$('btn-back').addEventListener('click', () => { if (!ui.busy && L.backspace(state)) render(); });
dom.submit.addEventListener('click', onSubmit);

// Hardware keyboard (handy when testing on a computer).
addEventListener('keydown', (e) => {
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  if (/^[a-z]$/i.test(e.key)) onKey(e.key.toUpperCase());
  else if (e.key === 'Backspace') { if (!ui.busy && L.backspace(state)) render(); }
  else if (e.key === 'Enter') onSubmit();
  else if (e.key === 'Escape' && !ui.busy) { L.deselect(state); render(); }
});

fitStage($('viewport'), dom.stage);
render();
