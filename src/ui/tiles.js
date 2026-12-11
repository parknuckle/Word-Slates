// The one wooden tile used everywhere (board, rack, keyboard).
export function tile(letter = '', state = '', tag = 'div') {
  const el = document.createElement(tag);
  el.className = 'tile' + (state ? ' ' + state : '');
  el.textContent = letter;
  return el;
}
