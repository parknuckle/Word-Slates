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
      if (worker.state === 'installed' && registration.active) report('Update ready. Tap Check for Updates to apply it.');
    });
  }
  observe();
  registration.onupdatefound = observe;
  window.addEventListener('online', () => registration.active ? check() : registration.update());
  await navigator.serviceWorker.ready;
  if (registration.waiting) report('Update ready. Tap Check for Updates to apply it.');
  else check();
}
setup().catch(() => report('Offline play unavailable. Reconnect and reopen to retry.'));

// Only the window that requests an update should reload. An older tab may
// have unsaved moves, or may no longer own the latest save.
export function enableUpdates(save) {
  const button = document.getElementById('check-update');
  const status = document.getElementById('update-status');
  const workers = navigator.serviceWorker;
  const initial = workers?.controller;
  let changed = false;
  let applying = false;
  function show(text) {
    status.hidden = false;
    status.textContent = text;
  }
  function refresh() {
    applying = false;
    if (save()) location.reload();
    else show('Could not save. Copy your progress before reopening.');
  }
  workers?.addEventListener('controllerchange', () => {
    if (!initial && !applying) return; // first installation
    changed = true;
    if (applying) refresh();
    else show('Update installed. Tap Check for Updates to reload this window.');
  });
  button.onclick = async () => {
    if (!workers) return show('Updates require a browser with offline support.');
    if (changed) return refresh();
    button.disabled = true;
    show('Checking for updates…');
    try {
      const reg = await workers.getRegistration();
      if (!reg?.active) return show('Finish offline setup online and try again.');
      if (!reg.waiting && !reg.installing) {
        if (!navigator.onLine) return show('Connect to the internet to check for updates.');
        await reg.update();
      }
      const worker = reg.waiting || reg.installing;
      if (!worker) {
        if (changed) return refresh();
        return show('Wordslates is up to date.');
      }
      if (worker.state === 'installing') {
        show('Downloading update…');
        await new Promise(resolve => {
          function done() {
            if (worker.state === 'installing') return;
            worker.removeEventListener('statechange', done);
            resolve();
          }
          worker.addEventListener('statechange', done);
          done();
        });
      }
      if (worker.state === 'redundant') throw Error('Install failed');
      if (changed) return refresh();
      if (!save()) return show('Update paused. Copy your progress before reopening.');
      show('Progress saved. Applying update…');
      applying = true;
      worker.postMessage('apply-update');
      setTimeout(() => {
        if (!applying) return;
        applying = false;
        show('Update pending. Close all Wordslates windows and reopen.');
      }, 10000);
    } catch {
      applying = false;
      show('Update check failed. Check your connection and try again.');
    } finally {
      button.disabled = false;
    }
  };
}
