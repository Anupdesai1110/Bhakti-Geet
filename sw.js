/* माझी स्तोत्रे — service worker.
 * VERSION and ASSETS are written by tools_build_data.py (content hash of every precached file).
 * Do not edit them by hand: run `python3 tools_build_data.py` after changing any app file.
 */
const VERSION = 'ea7e0cc97750';
const CACHE = 'stotre-' + VERSION;
const ASSETS = ["./", "./index.html", "./app.js", "./style.css", "./manifest.webmanifest", "./data/aarti/01-aarti-dasbodha.json", "./data/aarti/02-aarti-sukhasahita.json", "./data/aarti/03-aarti-panchaprana.json", "./data/aarti/04-aarti-sajjan.json", "./data/aarti/05-aarti-dnyanaraja.json", "./data/aarti/06-aarti-karpura.json", "./data/aarti/07-aarti-kadasiddha.json", "./data/aarti/08-aarti-maduve.json", "./data/aarti/09-aarti-jyoti.json", "./data/aarti/10-aarti-namo.json", "./data/aarti/11-aarti-mahalinga.json", "./data/aarti/12-aarti-sadgururaya.json", "./data/aarti/13-aarti-sadgururama.json", "./data/aarti/14-aarti-gurudeva.json", "./data/aarti/15-aarti-kabir.json", "./data/bhimrupi.json", "./data/catalog.json", "./data/ramraksha.json", "./covers/titles.json", "./fonts/NotoSerifDevanagari-Regular-subset.woff2", "./fonts/OFL-Gotu.txt", "./fonts/OFL.txt", "./icons/apple-touch-icon.png", "./icons/icon-192.png", "./icons/icon-512.png", "./icons/icon-maskable-512.png", "./reminders/bhimrupi-saturday-0700.ics", "./reminders/ramraksha-daily-1900.ics", "./art/chandrabhaga-ghats-sunrise-800.webp", "./art/chandrabhaga-ghats-sunrise.webp", "./art/maruti-mandir-ramdas.webp", "./art/sajjangad-rama-precinct.webp", "./art/thumbs/chandrabhaga-ghats-sunrise.webp", "./art/thumbs/maruti-mandir-ramdas.webp", "./art/thumbs/sajjangad-rama-precinct.webp", "./art/thumbs/vitthal-temple-pandharpur.webp", "./art/thumbs/wari-procession.webp", "./art/vitthal-temple-pandharpur.webp", "./art/wari-procession.webp"];

self.addEventListener('install', (event) => {
  // cache: 'reload' bypasses the HTTP cache so a new version never stores stale files
  event.waitUntil(caches.open(CACHE).then((c) => c.addAll(ASSETS.map((u) => new Request(u, { cache: 'reload' })))));
  // no skipWaiting() here: the page asks for it when the app is in the background (see app.js)
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => (k.startsWith('stotre-') || k.startsWith('bhakti-')) && k !== CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data === 'SKIP_WAITING') self.skipWaiting();
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // Google Calendar, licence links etc. go straight to the network
  if (url.searchParams.has('review')) return; // a local preview may rewrite this response; do not answer it from the app cache
  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const hit = await cache.match(req, { ignoreSearch: true });
    if (hit) return hit;
    if (req.mode === 'navigate') {
      const shell = await cache.match('./index.html');
      try { return await fetch(req); } catch (e) { if (shell) return shell; throw e; }
    }
    return fetch(req);
  })());
});
