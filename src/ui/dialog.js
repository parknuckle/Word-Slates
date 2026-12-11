// In-game confirmation dialog (browser alert/confirm are not used).
// open({ title, body, actions: [{ label, kind: 'gold'|'green', onClick }], later })
export function createDialog(root) {
  const title = root.querySelector('#dialog-title');
  const body = root.querySelector('#dialog-body');
  const actions = root.querySelector('#dialog-actions');
  const later = root.querySelector('#dialog-later');
  let onLater = null;

  const close = () => { root.hidden = true; actions.replaceChildren(); onLater = null; };
  later.addEventListener('click', () => { const f = onLater; close(); f?.(); });

  function open(opts) {
    title.textContent = opts.title;
    body.textContent = opts.body;
    actions.replaceChildren(
      ...opts.actions.map((a) => {
        const b = document.createElement('button');
        b.className = `sbtn ${a.kind || 'gold'}`;
        b.textContent = a.label;
        b.addEventListener('click', () => { close(); a.onClick?.(); });
        return b;
      })
    );
    onLater = typeof opts.later === 'function' ? opts.later : null;
    later.hidden = !opts.later;
    root.hidden = false;
    actions.lastElementChild?.focus();
  }
  return { open, close, get isOpen() { return !root.hidden; } };
}
