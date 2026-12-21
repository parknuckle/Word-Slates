const label = document.getElementById('offline-status');
const toast = document.getElementById('offline-toast');
const standalone = navigator.standalone || matchMedia('(display-mode: standalone)').matches;
if (standalone) document.getElementById('install-tip').hidden = true;

function report(message, announce = false) {
  label.textContent = message;
  if (announce) {
    toast.textContent = message;
    toast.hidden = false;
    setTimeout(() => { toast.hidden = true; }, 4500);
  }
}

async function setup() {
  if (!navigator.serviceWorker) throw Error('No service worker support');
  const registration = await navigator.serviceWorker.register('./sw.js', { updateViaCache: 'none' });
  function check() {
    const worker = registration.active;
    if (!worker) return;
    const channel = new MessageChannel();
    channel.port1.onmessage = ({ data }) => {
      report(data ? 'Ready to play offline' : 'Reconnect to finish offline setup', data && standalone);
      channel.port1.close();
    };
    worker.postMessage('check-offline', [channel.port2]);
  }
  function observe() {
    const worker = registration.installing;
    worker?.addEventListener('statechange', () => {
      if (worker.state === 'redundant' && !registration.active) report('Offline setup failed. Reconnect and reload.', true);
      if (worker.state === 'installed' && registration.active) report('Update ready. Close all game windows and reopen.');
    });
  }
  observe();
  registration.onupdatefound = observe;
  window.addEventListener('online', () => registration.active ? check() : registration.update());
  await navigator.serviceWorker.ready;
  if (registration.waiting) report('Update ready. Close all game windows and reopen.');
  else check();
}
setup().catch(() => report('Offline play unavailable. Reconnect and reopen to retry.'));
