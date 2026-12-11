// Scale a stage drawn in artwork pixels to fit the phone's visible area.
//   fixed stage:    scaled to fit, centred (spare space shows the backdrop)
//   flexible stage: scaled to fit its width (or minimum height), then made
//                   taller so it fills the screen; bottom-anchored parts move down.
export function fitStage(stage, { w, h, flexible = false, onFit }) {
  const fit = () => {
    const vv = window.visualViewport;
    const vw = vv ? vv.width : innerWidth;
    const vh = vv ? vv.height : innerHeight;
    const cs = getComputedStyle(document.documentElement);
    const safe = (p) => parseFloat(cs.getPropertyValue(`--safe-${p}`)) || 0;
    const top = safe('top'), bottom = safe('bottom');
    const aw = vw, ah = vh - top - bottom;
    const s = Math.min(aw / w, ah / h);
    const sh = flexible ? ah / s : h;
    stage.style.height = `${sh}px`;
    const x = (aw - w * s) / 2;
    const y = top + (ah - sh * s) / 2;
    stage.style.transform = `translate(${x}px, ${y}px) scale(${s})`;
    onFit?.(sh, top / s);
  };
  fit();
  addEventListener('resize', fit);
  window.visualViewport?.addEventListener('resize', fit);
}
