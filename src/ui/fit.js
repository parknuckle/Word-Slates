// Scale the 844x1420 stage to fit the phone's visible area, centred.
export const STAGE_W = 844;
export const STAGE_H = 1420;

export function fitStage(viewport, stage) {
  const fit = () => {
    const r = viewport.getBoundingClientRect();
    const cs = getComputedStyle(viewport);
    const w = r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const h = r.height - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
    const s = Math.min(w / STAGE_W, h / STAGE_H);
    const x = parseFloat(cs.paddingLeft) + (w - STAGE_W * s) / 2;
    // Any spare height goes mostly below the stage so the logo stays near the top.
    const y = parseFloat(cs.paddingTop) + (h - STAGE_H * s) * 0.35;
    stage.style.transform = `translate(${x}px, ${y}px) scale(${s})`;
  };
  fit();
  addEventListener('resize', fit);
  visualViewport?.addEventListener('resize', fit);
}
