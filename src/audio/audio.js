// Sound effects and background music (Web Audio).
//
// - Nothing plays until the player first touches or presses a key: mobile
//   browsers block audio before that, so the audio context is created and
//   resumed on that first interaction, then the files are decoded.
// - Settings (on/off and volume for effects and music, separately) are saved
//   in this browser and survive reloads. Defaults: both on.
// - Music is one seamless loop that keeps playing across screens; it pauses
//   while the game is hidden and fades in and out instead of cutting.
// - Any audio failure is swallowed: the game never waits on audio.

const FILES = {
  click: 'assets/audio/tile-click.mp3',
  correct: 'assets/audio/word-correct.mp3',
  wrong: 'assets/audio/word-wrong.mp3',
  chest: 'assets/audio/chest-reward.mp3',
  complete: 'assets/audio/level-complete.mp3',
  music: 'assets/audio/music-theatre.mp3',
};
// Per-effect loudness trim and rapid-repeat limits.
const SFX = {
  click: { gain: 0.55, minGap: 0.03, maxVoices: 3 },
  correct: { gain: 0.9, minGap: 0.2, maxVoices: 1 },
  wrong: { gain: 0.85, minGap: 0.2, maxVoices: 1 },
  chest: { gain: 1.0, minGap: 1, maxVoices: 1 },
  complete: { gain: 0.95, minGap: 1, maxVoices: 1 },
};
const MUSIC_LEVEL = 0.5; // music sits under the effects even at equal sliders
const KEY = 'wordslates.audio.v1';
const DEFAULTS = { sfxOn: true, musicOn: true, sfxVolume: 0.8, musicVolume: 0.6 };

function loadSettings() {
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) || '{}');
    return { ...DEFAULTS, ...saved };
  } catch {
    return { ...DEFAULTS };
  }
}

export function createAudio() {
  const settings = loadSettings();
  let ctx = null, sfxBus = null, musicBus = null;
  const raw = {}; // fetched bytes
  const buffers = {}; // decoded audio
  const voices = {}; // name -> [{ src, at }]
  let music = null; // { src, gain }
  let unlocked = false;
  let preview = null; // timer for a music preview while music is off
  const listeners = new Set();

  const save = () => {
    try { localStorage.setItem(KEY, JSON.stringify(settings)); } catch { /* private mode: keep in memory */ }
    listeners.forEach((f) => f({ ...settings }));
  };

  // Fetch the files quietly in the background (no decoding yet, no delay).
  const prefetch = () => {
    for (const [name, url] of Object.entries(FILES)) {
      if (raw[name]) continue;
      raw[name] = fetch(url).then((r) => (r.ok ? r.arrayBuffer() : null)).catch(() => null);
    }
  };
  if ('requestIdleCallback' in window) requestIdleCallback(prefetch, { timeout: 3000 });
  else setTimeout(prefetch, 1500);

  async function decode(name) {
    if (buffers[name] || !ctx) return buffers[name];
    try {
      prefetch();
      const bytes = await raw[name];
      if (!bytes) return null;
      buffers[name] = await ctx.decodeAudioData(bytes.slice(0));
    } catch {
      buffers[name] = null;
    }
    return buffers[name];
  }

  function setupContext() {
    if (ctx) return true;
    try {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return false;
      ctx = new AC();
      sfxBus = ctx.createGain();
      musicBus = ctx.createGain();
      sfxBus.connect(ctx.destination);
      musicBus.connect(ctx.destination);
      applyVolumes(true);
      return true;
    } catch {
      ctx = null;
      return false;
    }
  }

  function applyVolumes(instant) {
    if (!ctx) return;
    const now = ctx.currentTime;
    const sv = settings.sfxOn ? settings.sfxVolume : 0;
    const mv = (settings.musicOn || preview ? settings.musicVolume : 0) * MUSIC_LEVEL;
    for (const [bus, v] of [[sfxBus, sv], [musicBus, mv]]) {
      bus.gain.cancelScheduledValues(now);
      if (instant) bus.gain.setValueAtTime(v, now);
      else bus.gain.setTargetAtTime(v, now, 0.25); // smooth, no jumps
    }
  }

  /** Call from the first user gesture (and harmlessly on later ones). */
  async function unlock() {
    if (!setupContext()) return;
    try { if (ctx.state === 'suspended' && !document.hidden) await ctx.resume(); } catch { /* ignore */ }
    if (unlocked) return;
    unlocked = true;
    // decode effects first (small), then the music
    await Promise.all(Object.keys(SFX).map(decode));
    if (settings.musicOn) startMusic();
  }

  async function startMusic() {
    if (!ctx || music) return;
    const buf = await decode('music');
    if (!buf || music) return;
    try {
      const src = ctx.createBufferSource();
      src.buffer = buf;
      src.loop = true;
      src.loopStart = 0;
      src.loopEnd = buf.duration;
      const g = ctx.createGain();
      g.gain.setValueAtTime(0, ctx.currentTime);
      g.gain.linearRampToValueAtTime(1, ctx.currentTime + 2.5); // fade in
      src.connect(g).connect(musicBus);
      src.start();
      music = { src, gain: g };
    } catch { music = null; }
  }

  function stopMusic() {
    if (!music || !ctx) return;
    const { src, gain } = music;
    music = null;
    try {
      gain.gain.setTargetAtTime(0, ctx.currentTime, 0.3);
      src.stop(ctx.currentTime + 1.5);
    } catch { /* already stopped */ }
  }

  /** Play a sound effect by name, if effects are on. Never throws. */
  function play(name) {
    if (!settings.sfxOn || !ctx || ctx.state !== 'running') return;
    const buf = buffers[name];
    const rule = SFX[name];
    if (!buf || !rule) { decode(name); return; }
    try {
      const now = ctx.currentTime;
      const wall = performance.now() / 1000; // fine-grained clock for the repeat gap
      const list = (voices[name] ||= []).filter((v) => v.end > now);
      if (list.length && wall - list[list.length - 1].wall < rule.minGap) { voices[name] = list; return; }
      while (list.length >= rule.maxVoices) { // stop the oldest instead of piling up
        const old = list.shift();
        try { old.gain.gain.setTargetAtTime(0, now, 0.01); old.src.stop(now + 0.05); } catch { /* ignore */ }
      }
      const src = ctx.createBufferSource();
      const gain = ctx.createGain();
      src.buffer = buf;
      gain.gain.value = rule.gain;
      src.connect(gain).connect(sfxBus);
      src.start();
      list.push({ src, gain, at: now, wall, end: now + buf.duration });
      voices[name] = list;
    } catch { /* ignore */ }
  }

  function set(changes) {
    Object.assign(settings, changes);
    save();
    if (ctx) {
      applyVolumes(false);
      if (unlocked) {
        if (settings.musicOn) startMusic();
        else if (!preview) stopMusic();
      }
    }
  }

  /** Settings preview: a sample effect, or a few seconds of music. */
  async function previewSfx() {
    await unlock();
    if (!settings.sfxOn) return false;
    play('correct');
    return true;
  }
  async function previewMusic() {
    await unlock();
    if (settings.musicOn) return true; // already playing at the chosen volume
    clearTimeout(preview);
    preview = setTimeout(() => { preview = null; applyVolumes(false); if (!settings.musicOn) stopMusic(); }, 6000);
    applyVolumes(false);
    await startMusic();
    return true;
  }

  // Pause everything while the game is in the background.
  document.addEventListener('visibilitychange', () => {
    if (!ctx) return;
    try { if (document.hidden) ctx.suspend(); else if (unlocked) ctx.resume(); } catch { /* ignore */ }
  });
  // First touch / key press unlocks audio (mobile autoplay rules).
  const first = () => { unlock(); };
  for (const ev of ['pointerdown', 'touchend', 'keydown']) addEventListener(ev, first, { passive: true, capture: true });

  return {
    play, set, unlock, previewSfx, previewMusic,
    get settings() { return { ...settings }; },
    onChange(f) { listeners.add(f); return () => listeners.delete(f); },
  };
}
