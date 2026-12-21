import { enableUpdates } from './offline.js';
import * as L from './game/level.js';
import { STARTING_COINS } from './data/config.js';
import { normaliseLevel, checkLevel } from './game/levelData.js';
import { loadDictionary } from './game/dictionary.js';
import { fitStage } from './ui/fit.js';
import { renderBoard } from './ui/board.js';
import { buildKeyboard, renderSolve } from './ui/solve.js';
import { createDialog } from './ui/dialog.js';
import * as MY from './game/mystery.js';
import { createChest } from './ui/chest.js';
import { createThemeReveal } from './ui/themeReveal.js';
import { createAudio } from './audio/audio.js';
import { createPanels } from './ui/panels.js';
import * as SAVE from './game/save.js';
import { renderEntry, renderControls, renderReward, fillReveal, fillComplete } from './ui/mystery.js';

const $ = (id) => document.getElementById(id);
const dom = {
  mainView: $('main-view'), solveView: $('solve-view'),
  board: $('board'), prompt: $('main-prompt'),
  rows: $('guess-rows'), rack: $('rack-tiles'), keyboard: $('keyboard'),
  submit: $('btn-submit'), clear: $('btn-clear'), back: $('btn-back'),
  banner: $('banner'),
  counters: [[$('main-score'), $('main-coins')], [$('solve-score'), $('solve-coins')]],
  mysteryView: $('mystery-view'),
};
const mdom = {
  entry: $('m-entry'), banner: $('m-banner'), keyboard: $('m-keyboard'),
  clear: $('m-clear'), submit: $('m-submit'), back: $('m-back'), reward: $('m-reward'),
  reveal: $('m-reveal'), unlocked: $('m-unlocked'), gain: $('m-gain'), words: $('m-words'),
  complete: $('m-complete'), summary: $('m-summary'), score: $('m-score'), coins: $('m-coins'),
  title: $('m-complete-title'), again: $('m-again'),
};
const chest = createChest($('chest'));
const audio = createAudio(); // sounds and music; never blocks the game
const panels = createPanels(audio);
const world = createThemeReveal($('chest'));
const dialog = createDialog($('dialog'));

let levels = []; // every level's content (data/levels.json), in play order
let levelIndex = 0;
let level; // the current level's content
let state; // set once level data and the dictionary have loaded
let mystery; // Mystery Bonus round state
let mBusy = false;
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
  const ready = L.allAttempted(state);
  dom.prompt.textContent = ready
    ? `Level ${level.number}: all words attempted! Tap here for the Mystery Bonus.`
    : `Level ${level.number} · Tap a word to solve it`;
  dom.prompt.classList.toggle('ready', ready);
  renderCounters();
}

function renderSolveView() {
  renderSolve(dom, state, onBonusTap, ui);
  renderCounters();
}

function show(next) {
  view = next;
  for (const [name, el] of [['main', dom.mainView], ['solve', dom.solveView], ['mystery', dom.mysteryView]]) {
    el.classList.toggle('active', next === name);
    el.setAttribute('aria-hidden', String(next !== name));
  }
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
  // Last word done: move on to the Mystery Bonus after the board has shown it.
  if (flash != null && L.allAttempted(state)) setTimeout(openMystery, 1500);
}

// ---------- Mystery Bonus ----------
// ---------- saved progress (this device only; never blocks play) ----------
const SAVE_KEY = 'wordslates.progress.v1';
let lastSave = null;
let transferring = false;
function writeProgress(value) {
  const current = localStorage.getItem(SAVE_KEY);
  if (current !== lastSave) throw Error('Another window saved a different game');
  if (current === value) return;
  localStorage.setItem(SAVE_KEY, value);
  lastSave = value;
}
function persist() {
  if (!state || transferring) return;
  try {
    writeProgress(JSON.stringify(SAVE.snapshot(level, state, mystery)));
    $('save-alert').hidden = true;
  } catch {
    $('save-alert').textContent = 'Unable to save. Copy progress from Menu → Transfer progress before closing.';
    $('save-alert').hidden = false;
  }
  keepStorage();
  return $('save-alert').hidden;
}
// Ask the browser to keep this site's saved data rather than clearing it when
// space runs low (granted silently where supported; harmless elsewhere).
let storageAsked = false;
function keepStorage() {
  if (storageAsked) return;
  storageAsked = true;
  try { navigator.storage?.persist?.().catch(() => {}); } catch { /* not supported */ }
}
function loadSave() {
  try {
    lastSave = localStorage.getItem(SAVE_KEY);
    return JSON.parse(lastSave || 'null');
  } catch { return null; }
}

function renderMystery() {
  renderEntry(mdom.entry, mystery);
  renderControls(mdom, mystery, mBusy);
}

function openMystery() {
  if (!L.allAttempted(state) || view === 'mystery') return;
  if (mystery.status !== 'open') { showComplete(); }
  renderMystery();
  show('mystery');
}

function mKey(ch) { if (!mBusy && MY.typeLetter(mystery, ch)) { audio.play('click'); renderMystery(); } }
function mBackspace() { if (!mBusy && MY.backspace(mystery)) renderMystery(); }
function mClear() { if (!mBusy && MY.clear(mystery)) renderMystery(); }

function mBanner(text, tone, ms = 1700) {
  mdom.banner.textContent = text;
  mdom.banner.className = `banner m-banner show ${tone}`;
  clearTimeout(mBanner.t);
  mBanner.t = setTimeout(() => (mdom.banner.className = 'banner m-banner'), ms);
}

function mSubmit() {
  if (mBusy) return;
  const r = MY.submit(mystery, state);
  if (!r) return;
  if (r.status !== 'empty' && r.status !== 'short') persist();
  if (r.status === 'empty') { nudge(mdom.entry); mBanner('Type the theme first', 'bad'); return; }
  if (r.status === 'short') {
    nudge(mdom.entry);
    mBanner(mystery.slots ? `Fill all ${mystery.slots} letters` : 'Keep going: that is too short', 'bad');
    return;
  }
  if (r.status === 'wrong') {
    audio.play('wrong');
    nudge(mdom.entry);
    mBanner(`Not quite! ${s(r.triesLeft, 'try', 'tries')} left`, 'bad');
    renderMystery();
    return;
  }
  mBusy = true;
  renderMystery();
  renderCounters();
  if (r.status === 'missed') {
    audio.play('wrong');
    mBanner('The theme stays a mystery this time', 'bad', 2200);
    setTimeout(showComplete, 2300);
    return;
  }
  // Correct: open the chest, then reveal the theme and the words.
  mBanner('Correct!', 'good', 1200);
  audio.play('chest'); // magical flourish timed with the chest opening
  chest.open()
    .then(() => world.rise())
    .then(() => {
      const title = level.reveal?.title || `${level.mystery} UNLOCKED!`;
      fillReveal(mdom, state, title, r);
      setTimeout(() => { mdom.reveal.hidden = false; }, 300);
    });
}

function showComplete() {
  mdom.reveal.hidden = true;
  fillComplete(mdom, state, mystery);
  mdom.complete.hidden = false;
  audio.play('complete');
}

/**
 * Start level i (0-based). Score and coins carry over from the previous level;
 * a new game starts from zero.
 */
function startLevel(i, totals = { score: 0, coins: STARTING_COINS }, restoring = false) {
  levelIndex = Math.max(0, Math.min(levels.length - 1, i));
  level = levels[levelIndex];
  state = L.createLevelState(level, totals);
  mystery = MY.createMystery(level);
  mBusy = false;
  chest.reset();
  world.reset();
  world.load(level.reveal?.world);
  mdom.reveal.hidden = true;
  mdom.complete.hidden = true;
  mdom.title.textContent = `Level ${level.number} complete!`;
  const last = levelIndex === levels.length - 1;
  mdom.again.textContent = last ? 'Play again' : `Next: Level ${levels[levelIndex + 1].number}`;
  renderMystery();
  renderMain();
  show('main');
  if (!restoring) persist();
}

function newGame() { startLevel(0); }

function nextLevel() {
  if (levelIndex < levels.length - 1) startLevel(levelIndex + 1, { score: state.score, coins: state.coins });
  else newGame();
}

// ---------- entry ----------
function onKey(ch) {
  if (view !== 'solve' || ui.busy || dialog.isOpen) return;
  if (L.typeLetter(state, ch)) { audio.play('click'); renderSolveView(); }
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
  persist();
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
      audio.play('correct');
      renderSolveView();
      ui.busy = true;
      banner(`Solved!  +${res.points} points  ·  +${res.coins} coins`, 'good');
      setTimeout(() => backToBoard(index), 1500);
    } else if (res.status === 'lost') {
      audio.play('wrong');
      ui.busy = true;
      renderSolveView();
      banner('Out of guesses. Word lost.', 'bad');
      setTimeout(() => backToBoard(index), 1600);
    } else {
      audio.play('wrong'); // a real word, just not the answer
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
  persist();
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
    persist();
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
dom.prompt.addEventListener('click', () => { if (state && L.allAttempted(state)) openMystery(); });

buildKeyboard(mdom.keyboard, mKey);
mdom.clear.addEventListener('click', mClear);
mdom.back.addEventListener('click', mBackspace);
mdom.submit.addEventListener('click', mSubmit);
$('m-continue').addEventListener('click', showComplete);
$('m-again').addEventListener('click', nextLevel);
renderReward(mdom.reward);

// Menu and Settings buttons on every screen (Solve Mode's menu spot is Back)
for (const sel of ['.theater .hit.menu', '.hit.m-menu']) document.querySelector(sel)?.addEventListener('click', () => panels.open('menu'));
for (const sel of ['.theater .hit.settings', '.hit.solve-settings', '.hit.m-settings']) document.querySelector(sel)?.addEventListener('click', () => panels.open('settings'));

addEventListener('keydown', (e) => {
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  if (panels.isOpen) { if (e.key === 'Escape') panels.close(); return; }
  if (view === 'mystery') {
    if (/^[a-z]$/i.test(e.key)) mKey(e.key);
    else if (e.key === 'Backspace') mBackspace();
    else if (e.key === 'Enter') mSubmit();
    return;
  }
  if (view !== 'solve') return;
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

// Keep the header and score artwork at their original aspect ratio. Share
// extra height between the six guess rows, the rack and the keyboard.
fitStage($('solve-stage'), {
  w: 1024, h: 1536, flexible: true,
  onFit(height) {
    const style = $('solve-stage').style;
    const extra = Math.max(0, height - 1536);
    style.setProperty('--board-scale', 1 + extra * .59 / 616);
    style.setProperty('--rack-scale', 1 + extra * .12 / 168);
    style.setProperty('--key-scale', 1 + extra * .29 / 256);
  },
});
fitStage($('mystery-stage'), { w: 1086, h: 1778 });

async function start() {
  const data = await fetch('data/levels.json').then((r) => r.json());
  levels = data.levels.map(normaliseLevel).sort((a, b) => a.number - b.number);
  // level answers are always accepted as guesses, alongside the dictionary
  const answers = levels.flatMap((lv) => lv.words.map((w) => w.answer));
  try {
    dict = await loadDictionary('data/dictionary/', answers);
  } catch (e) {
    console.warn('Guess dictionary unavailable; accepting any word.', e);
  }
  for (const lv of levels) {
    const problems = checkLevel(lv, dict.has);
    if (problems.length) console.warn('Level data problems:\n' + problems.join('\n'));
  }
  const saved = loadSave();
  // #level-3 jumps to Level 3 (handy for reviewing content). The tag is then
  // dropped from the address, so reopening the tab resumes the saved game
  // instead of restarting the level; a link to the level already in progress
  // just resumes it.
  const m = /^#level-(\d+)$/.exec(location.hash);
  if (m) {
    try { history.replaceState(null, '', location.pathname + location.search); } catch { /* ignore */ }
    const i = Math.max(0, levels.findIndex((lv) => lv.number === Number(m[1])));
    if (!(saved && saved.levelId === levels[i].id)) { startLevel(i); return; }
  }
  resume(saved);
}

/** Pick up where the player left off, or start Level 1. */
function resume(saved) {
  const i = saved ? levels.findIndex((lv) => lv.id === saved.levelId) : -1;
  if (i < 0) { startLevel(0); return; }
  startLevel(i, SAVE.totalsOf(saved), true);
  if (!SAVE.apply(saved, level, state, mystery)) return; // content changed: level starts fresh
  persist();
  if (mystery.status !== 'open') {
    // level already finished: go on to the next one, or show the final card
    if (levelIndex < levels.length - 1) { nextLevel(); return; }
    mBusy = true;
    openMystery();
    return;
  }
  renderMystery();
  renderMain();
}

// keep letters typed but not yet submitted when the app is closed or hidden
addEventListener('pagehide', persist);
document.addEventListener('visibilitychange', () => { if (document.hidden) persist(); });
start();

// A home-screen app can have a separate save from the browser that installed it.
const transferResult = $('transfer-result');
$('copy-game').onclick = async () => {
  try {
    const data = JSON.stringify(SAVE.snapshot(level, state, mystery));
    await navigator.clipboard.writeText('Wordslates-' + btoa(data));
    transferResult.textContent = 'Level ' + level.number + ' copied.';
  } catch { transferResult.textContent = 'Could not copy. Allow clipboard access and try again.'; }
};
$('restore-game').onclick = async () => {
  try {
    const text = (await navigator.clipboard.readText()).trim();
    if (!text.startsWith('Wordslates-') || text.length > 30000) throw Error();
    const saved = JSON.parse(atob(text.slice('Wordslates-'.length)));
    const target = levels.find(l => l.id === saved.levelId);
    if (!target || !SAVE.validTransfer(saved, target)) throw Error();
    if (!confirm('Replace this game with Level ' + target.number + ' and ' + saved.score + ' points?')) return;
    writeProgress(JSON.stringify(saved));
    transferring = true;
    location.reload();
  } catch {
    transferResult.textContent = 'Could not restore. Copy a valid game, allow paste and try again.';
  }
};
enableUpdates(persist);
