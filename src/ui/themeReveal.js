// Themed-world reveal, reusable for every theme.
// Each level names its world in data/levels.json (reveal.world): an SVG
// illustration in assets/themes/<theme>/. After the chest opens, the world
// rises out of it, scales into view and settles; then it keeps moving gently.
// World SVGs can use these classes for idle animation:
//   .ws-spin    rotate (set --cx/--cy to the centre, in SVG units)
//   .ws-upright counter-rotate (gondolas, cars); set transform-origin inline
//   .ws-bulb    off until the world settles, then on (--on delay) and
//               twinkling (--tw delay)
//   .ws-slide   slides by --slide and loops (carousel horses circling)
//   .ws-wave    flutter      .ws-bob  float
//   .ws-flicker firelight    .ws-rock gentle rocking (set transform-origin inline)
// Shared drawing helpers for new worlds: tools/themes/scene.py
const RISE_MS = 1700;

export function createThemeReveal(root) {
  const inner = root.querySelector('.world-inner');
  const sparkles = root.querySelector('.world-sparkles');
  let loaded = '';

  /** Load the level's world (our own asset file) ahead of time. */
  async function load(url) {
    if (!url) { inner.replaceChildren(); loaded = ''; return false; }
    if (url === loaded) return true;
    const svg = await fetch(url).then((r) => (r.ok ? r.text() : '')).catch(() => '');
    inner.innerHTML = svg;
    loaded = svg ? url : '';
    return !!svg;
  }

  function floatSparkles(n = 14) {
    const frag = document.createDocumentFragment();
    for (let i = 0; i < n; i++) {
      const s = document.createElement('i');
      s.style.left = `${8 + Math.random() * 84}%`;
      s.style.top = `${10 + Math.random() * 70}%`;
      s.style.setProperty('--size', `${5 + Math.random() * 8}px`);
      s.style.setProperty('--delay', `${-Math.random() * 4}s`);
      s.style.setProperty('--dur', `${3 + Math.random() * 3}s`);
      frag.append(s);
    }
    sparkles.replaceChildren(frag);
  }

  /** Rise out of the chest; resolves once the world has settled. */
  function rise() {
    return new Promise((done) => {
      if (!loaded) { done(); return; }
      const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
      floatSparkles();
      if (reduced) { root.classList.add('revealed'); done(); return; }
      root.classList.add('revealing');
      setTimeout(() => { root.classList.add('revealed'); done(); }, RISE_MS);
    });
  }

  function reset() {
    root.classList.remove('revealing', 'revealed');
    sparkles.replaceChildren();
  }

  return { load, rise, reset };
}
