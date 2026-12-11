import * as L from './game/level.js';
import { normaliseLevel, checkLevel } from './game/levelData.js';
import { loadDictionary } from './game/dictionary.js';
import { fitStage } from './ui/fit.js';
import { renderBoard } from './ui/board.js';
import { buildKeyboard, renderSolve } from './ui/solve.js';
import { createDialog } from './ui/dialog.js';

const $ = (id) => document.getElementById(id);
const dom = {
  mainView: $('main-view'), solveView: $('solve-view'),
  board: $('board'), prompt: $('main-prompt'),
  rows: $('guess-rows'), rack: $('rack-tiles'), keyboard: $('keyboard'),
  submit: $('btn-submit'), clear: $('btn-clear'), back: $('btn-back'),
  banner: $('banner'),
  counters: [[$('main-score'), $('main-coins')], [$('solve-score'), $('solve-coins')]],
};
const dialog = createDialog($('dialog'));

let state; // set once level data and the dictionary have loaded
let dict = { has: () => true };
let ui = {}; // transient Solve Mode flags: { reveal, busy }
let view = 'main';

const word = () => state.words[state.selected];
const s = (n, one, many) => `${n} ${n === 1 ? one : many}`;

// ---------- rendering ----------
function renderCounters() {
  for (const [sc, co] of dom.counters) {
    sc.textContent = state.score.toLocaleString();
    co.textContent = state.coins.toLocaleString();
  }
}

function renderMain(opts) {
  renderBoard(dom.board, state, openWord, opts);
  dom.prompt.textContent = L.allAttempted(state)
    ? 'All words attempted! The mystery round comes next.'
    : 'Tap a word to solve it';
  renderCounters();
}

function renderSolveView() {
  renderSolve(dom, state, onBonusTap, ui);
  renderCounters();
}

function show(next) {
  view = next;
  dom.mainView.classList.toggle('active', next === 'main');
  dom.solveView.classList.toggle('active', next === 'solve');
  dom.mainView.setAttribute('aria-hidden', String(next !== 'main'));
  dom.solveView.setAttribute('aria-hidden', String(next !== 'solve'));
}

// ---------- navigation ----------
function openWord(i) {
  if (!L.selectWord(state, i)) return;
  ui = {};
  renderSolveView();
  show('solve');
  if (L.needsDecision(word())) setTimeout(offerDecision, 350);
}

function backToBoard(flash) {
  dialog.close();
  L.deselect(state);
  ui = {};
  renderMain({ flash });
  show('main');
}

// ---------- entry ----------
function onKey(ch) {
  if (view !== 'solve' || ui.busy || dialog.isOpen) return;
  if (L.typeLetter(state, ch)) renderSolveView();
}
function onBackspace() {
  if (view === 'solve' && !ui.busy && !dialog.isOpen && L.backspace(state)) renderSolveView();
}
function onClear() {
  if (view === 'solve' && !ui.busy && !dialog.isOpen && L.clearInput(state)) renderSolveView();
}

function onSubmit() {
  if (view !== 'solve' || ui.busy || dialog.isOpen) return;
  const w = word();
  if (w.input.length !== w.answer.length) { nudge(dom.rack); return; }
  const index = state.selected;
  const row = w.guesses.length;
  const res = L.submit(state, dict.has);
  if (!res) return;
  if (res.status === 'invalid') {
    nudge(dom.rack);
    banner("That's not a recognized word. Try again!", 'bad');
    return;
  }
  ui = { reveal: row, busy: true };
  renderSolveView();
  const flipTime = w.answer.length * 90 + 450;
  setTimeout(() => {
    ui = {};
    if (res.status === 'solved') {
      renderSolveView();
      ui.busy = true;
      banner(`Solved!  +${res.points} points  ·  +${res.coins} coins`, 'good');
      setTimeout(() => backToBoard(index), 1500);
    } else if (res.status === 'lost') {
      ui.busy = true;
      renderSolveView();
      banner('Out of guesses. Word lost.', 'bad');
      setTimeout(() => backToBoard(index), 1600);
    } else {
      renderSolveView();
      if (res.needsDecision) offerDecision();
    }
  }, flipTime);
}

// ---------- bonus guesses ----------
function onBonusTap(tier) {
  if (ui.busy || dialog.isOpen) return;
  const w = word();
  if (!w || !L.isPlayable(w) || tier < w.bonus) return;
  const cost = L.nextBonusCost(w);
  if (tier > w.bonus) {
    dialog.open({
      title: 'Not yet',
      body: `Buy the ${cost}-coin guess first. The 30-coin guess unlocks after it.`,
      actions: [{ label: 'OK', kind: 'green' }],
    });
    return;
  }
  if (state.coins < cost) { notEnough(cost); return; }
  dialog.open({
    title: `Buy guess ${L.allowedGuesses(w) + 1}?`,
    body: `Spend ${cost} coins for one more guess at this word. You have ${s(state.coins, 'coin', 'coins')}.`,
    actions: [
      { label: 'Cancel', kind: 'gold' },
      { label: `Spend ${cost}`, kind: 'green', onClick: () => buy(tier) },
    ],
  });
}

function buy(tier) {
  const r = L.buyBonus(state, tier);
  if (!r.ok) { if (r.reason === 'funds') notEnough(r.cost); return; }
  renderSolveView();
  pop(document.querySelector('.solve-score .half:last-child'));
}

function notEnough(cost) {
  dialog.open({
    title: 'Not enough coins',
    body: `This guess costs ${cost} coins and you have ${s(state.coins, 'coin', 'coins')}. Solve other words to earn more.`,
    actions: [{ label: 'OK', kind: 'green' }],
  });
}

/** Out of tries with a bonus row still available: buy it or give up. */
function offerDecision() {
  const w = word();
  if (!w || !L.needsDecision(w)) return;
  const cost = L.nextBonusCost(w);
  const tier = w.bonus;
  const giveUp = { label: 'Give up', kind: 'gold', onClick: () => {
    L.giveUp(state);
    const index = state.selected;
    ui = { busy: true };
    renderSolveView();
    banner('Word lost', 'bad');
    setTimeout(() => backToBoard(index), 1300);
  } };
  if (state.coins >= cost) {
    dialog.open({
      title: 'Out of guesses',
      body: `Spend ${cost} coins for guess ${L.allowedGuesses(w) + 1}, or give up this word? You have ${s(state.coins, 'coin', 'coins')}.`,
      actions: [giveUp, { label: `Spend ${cost}`, kind: 'green', onClick: () => buy(tier) }],
      later: () => {},
    });
  } else {
    dialog.open({
      title: 'Out of guesses',
      body: `Another guess costs ${cost} coins and you have ${s(state.coins, 'coin', 'coins')}. Give up this word, or go back and solve other words to earn coins.`,
      actions: [giveUp, { label: 'Back to board', kind: 'green', onClick: () => backToBoard() }],
      later: () => {},
    });
  }
}

// ---------- little effects ----------
function nudge(el) {
  el.classList.remove('shake');
  void el.offsetWidth;
  el.classList.add('shake');
}
function pop(el) {
  if (!el) return;
  el.classList.remove('pop');
  void el.offsetWidth;
  el.classList.add('pop');
}
let bannerTimer;
function banner(text, tone) {
  dom.banner.textContent = text;
  dom.banner.className = `banner show ${tone}`;
  clearTimeout(bannerTimer);
  bannerTimer = setTimeout(() => (dom.banner.className = 'banner'), 1400);
}

// ---------- wiring ----------
buildKeyboard(dom.keyboard, onKey);
dom.clear.addEventListener('click', onClear);
dom.back.addEventListener('click', onBackspace);
dom.submit.addEventListener('click', onSubmit);
$('btn-back-board').addEventListener('click', () => { if (!ui.busy) backToBoard(); });

addEventListener('keydown', (e) => {
  if (e.metaKey || e.ctrlKey || e.altKey || view !== 'solve') return;
  if (/^[a-z]$/i.test(e.key)) onKey(e.key.toUpperCase());
  else if (e.key === 'Backspace') onBackspace();
  else if (e.key === 'Enter' && !dialog.isOpen) onSubmit();
  else if (e.key === 'Escape') { if (dialog.isOpen) dialog.close(); else if (!ui.busy) backToBoard(); }
});

// Main Board height budget (stage px). Fixed parts total ~1125. On taller
// phones spare height gives a little extra room above the logo (up to 40),
// then the word board gains repeat slices (58 px each, up to 6), and the
// rest goes to the instruction panel.
const MAIN_MIN_H = 1125, BAND = 58;
let mainLayout = '';
fitStage($('main-stage'), {
  w: 844, h: MAIN_MIN_H, flexible: true,
  onFit(stageH, cap) {
    const spare = Math.max(0, stageH - MAIN_MIN_H);
    const extraTop = Math.min(40, spare * 0.15);
    const bands = Math.max(0, Math.min(6, Math.floor(((spare - extraTop - 20) * 0.85) / BAND)));
    const theater = document.querySelector('.theater');
    theater.style.setProperty('--t', `${40 + extraTop}px`);
    theater.style.setProperty('--cap', `${cap}px`);
    const key = `${bands}`;
    if (key === mainLayout) return;
    mainLayout = key;
    document.querySelector('.board-block').style.setProperty('--bands', bands);
    if (state) renderMain();
  },
});

fitStage($('solve-stage'), { w: 1024, h: 1536 });

async function start() {
  const data = await fetch('data/levels.json').then((r) => r.json());
  const level = normaliseLevel(data.levels[0]);
  const answers = level.words.map((w) => w.answer);
  try {
    dict = await loadDictionary('data/dictionary/', answers);
  } catch (e) {
    console.warn('Guess dictionary unavailable; accepting any word.', e);
  }
  const problems = checkLevel(level, dict.has);
  if (problems.length) console.warn('Level data problems:\n' + problems.join('\n'));
  state = L.createLevelState(level);
  renderMain();
  show('main');
}
start();
