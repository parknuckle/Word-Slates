// Reusable chest-opening sequence, for any theme.
// Markup: .chest containing .chest-lid (the lid artwork), .chest-light,
// .chest-rays and .chest-sparks. The chest stays closed until open() is called.
//   shake + glow  ->  lid lifts back  ->  warm light and rising sparks
// Returns a promise that resolves when the lid is open (sparks keep drifting).

const SHAKE_MS = 650;
const OPEN_MS = 1100;

export function createChest(root) {
  const sparks = root.querySelector('.chest-sparks');

  function burst(n = 46) {
    const frag = document.createDocumentFragment();
    for (let i = 0; i < n; i++) {
      const s = document.createElement('i');
      const angle = (-90 + (Math.random() - 0.5) * 140) * (Math.PI / 180);
      const dist = 180 + Math.random() * 420;
      s.style.setProperty('--dx', `${Math.cos(angle) * dist}px`);
      s.style.setProperty('--dy', `${Math.sin(angle) * dist}px`);
      s.style.setProperty('--size', `${6 + Math.random() * 12}px`);
      s.style.setProperty('--delay', `${Math.random() * 600}ms`);
      s.style.setProperty('--dur', `${1300 + Math.random() * 1200}ms`);
      frag.append(s);
    }
    sparks.append(frag);
  }

  function reset() {
    root.classList.remove('shaking', 'opening', 'open');
    sparks.replaceChildren();
  }

  function open() {
    reset();
    void root.offsetWidth; // restart animations
    const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
    return new Promise((done) => {
      if (reduced) { root.classList.add('open'); done(); return; }
      root.classList.add('shaking');
      setTimeout(() => {
        root.classList.remove('shaking');
        root.classList.add('opening');
        burst();
        setTimeout(() => { root.classList.add('open'); done(); }, OPEN_MS);
      }, SHAKE_MS);
    });
  }

  return { open, reset };
}
