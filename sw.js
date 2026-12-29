// Culture Atlas Service Worker (network-first for the page, same-origin cache only)
const CACHE_NAME = 'culture-atlas-v1358';
// The records (6 MB compressed) have a cache of their own that outlives a release. The address carries the hash of the file's
// contents and is written by tools/embed_data.py, so a stored copy is right for as long as the address is asked for, and
// a release that leaves the records alone downloads none of them again.
const RECORDS_CACHE = 'culture-atlas-records';
const RECORDS_URL = './assets/institutions.js?h=c6427a442aabe291';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './reports-admin.html',
  './manifest.json',
  './assets/icons/icon-192.png',
  './assets/icons/icon-512.png',
  './assets/icons/icon-512-maskable.png',
  './assets/icons/apple-touch-icon-180.png',
  './assets/icons/chat-mark.svg',
  './assets/atlas.css',
  './assets/sheet.css',
  './assets/maplibre-gl.css',
  './assets/funding-views.js',
  './assets/layers.js',
  './assets/years.js',
  './assets/building-detail.js',
  './assets/offices.js',
  './assets/offices/index.json',
  './assets/hq-detail.js',
  './assets/influence-lenses.js',
  './assets/influence-mode.js',
  './assets/influence.json',
  './assets/moma-influence.json',
  './assets/art-periods.json',
  './assets/bubbles.js',
  './assets/money-maps.json',
  './assets/studies.json',
  './assets/sites.json',
  './studies.html',
  './legal.html',
  './moma-money-map.html',
  './artists-images.html',
  './intro.html',
  './assets/intro-page-data.js',
  './assets/hq.json',
  './assets/money-ids.js',
  './assets/funder-logos.json',
  './assets/funder-profiles.json',
  './assets/funder-logos.png',
  './assets/config.js',
  './assets/analytics.js',
  './assets/typeset.js',
  './assets/intro-narration.js',
  './assets/first-search.js',
  './assets/permalinks.js',
  './assets/note-aids.js',
  './assets/note-files.js',
  './assets/place-list.js',
  './assets/chat-share.js',
  './assets/record-questions.js',
  './assets/landing.js',
  './assets/phone-maps.js',
  './assets/desktop-maps.js',
  './assets/chat-resize.js',
  './assets/frame-refusers.js',
  './assets/link-pane.js',
  './assets/tab-suggest.js',
  './assets/subtopic.js',
  './assets/names.js',
  './assets/grounding.js',
  './assets/repeats.js',
  './assets/plain-words.js',
  './assets/critic-answer.js',
  './assets/critique-gallery-data.js',
  './assets/critique-gallery.js',
  './assets/critique-collection-data.js',
  './assets/critique-additions-data.js',
  './assets/critique-captions.js',
  './assets/critique-stories.js',
  './assets/load-image-data.js',
  './assets/load-image.js'

];

// Stores a copy of the records only when its contents match the hash in its address. Just after a deploy the CDN can answer
// a new address with the old file; stored unchecked, that copy would be served for as long as the address lasts.
async function keepRecords(url, response) {
  if (!response || response.status !== 200) return false;
  const kept = response.clone();
  const digest = await crypto.subtle.digest('SHA-256', await response.arrayBuffer());
  const hex = Array.from(new Uint8Array(digest), (b) => b.toString(16).padStart(2, '0')).join('');
  const asked = new URL(url).searchParams.get('h');
  if (!asked || !hex.startsWith(asked)) return false;
  await (await caches.open(RECORDS_CACHE)).put(url, kept);
  return true;
}

// At install: nothing to do when the copy is already here. The page has usually just loaded the same address, so the
// browser's own cache answers; a copy that fails the check is asked for once more from the network.
async function installRecords() {
  const url = new URL(RECORDS_URL, self.location.href).href;
  if (await (await caches.open(RECORDS_CACHE)).match(url)) return;
  if (await keepRecords(url, await fetch(url))) return;
  await keepRecords(url, await fetch(url, { cache: 'reload' }));
}

// Older copies go only once the current one is stored, so there is always one to read offline.
async function dropOldRecords() {
  const url = new URL(RECORDS_URL, self.location.href).href;
  const cache = await caches.open(RECORDS_CACHE);
  if (!(await cache.match(url))) return;
  await Promise.all((await cache.keys()).filter((r) => r.url !== url).map((r) => cache.delete(r)));
}

self.addEventListener('install', (event) => {
  self.skipWaiting();
  event.waitUntil(installRecords().catch(() => {}));
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return Promise.all(
        ASSETS_TO_CACHE.map((u) =>
          fetch(u, { cache: 'no-cache' })
            .then((r) => (r && r.status === 200 ? cache.put(u, r) : null))
            .catch(() => {})
        )
      );
    })
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(
        keys.filter((key) => key !== CACHE_NAME && key !== RECORDS_CACHE).map((key) => caches.delete(key))
      );
    })
  );
  event.waitUntil(dropOldRecords().catch(() => {}));
  self.clients.claim();
  // Tell every open page which release is now live. The page decides whether to reload: a page that already
  // loaded this release stays as it is (the worker used to navigate every window here, which wiped a chat
  // that had just begun), and a page from an older release reloads only when nothing is in progress on it.
  event.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then((windows) => {
    windows.forEach((w) => { try { w.postMessage({ type: 'atlas-release', cache: CACHE_NAME }); } catch (e) {} });
  }));
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;

  // Other sites answer for themselves: nothing from them is cached here, so lookups are never served stale.
  let url;
  try { url = new URL(event.request.url); } catch (e) { return; }
  if (url.origin !== self.location.origin) return;
  // The latest-reports feed (assets/live.json and the stamp the page checks every minute) always comes from the network and
  // is never stored: each check has its own address, so storing them would fill the cache, and an old copy is no use.
  if (/\/assets\/live(-stamp)?\.json$/.test(url.pathname)) return;

  // THE RECORDS: the stored copy when there is one for this exact address, else the network. Offline, any copy will do.
  if (url.pathname.endsWith('/assets/institutions.js') && url.searchParams.has('h')) {
    const address = event.request.url;
    const answer = caches.open(RECORDS_CACHE).then((cache) => cache.match(address)).catch(() => null).then((stored) => {
      if (stored) return { response: stored };
      return fetch(address, { cache: 'no-cache' }).then((response) => ({ response, copy: response.clone() }))
        .catch((err) => caches.match(address, { ignoreSearch: true }).then((old) => { if (old) return { response: old }; throw err; }));
    });
    event.respondWith(answer.then((a) => a.response));
    event.waitUntil(answer.then((a) => (a.copy ? keepRecords(address, a.copy) : null)).catch(() => {}));
    return;
  }

  const isNavigation = event.request.mode === 'navigate' || event.request.destination === 'document';

  // NETWORK-FIRST FOR THE PAGE: always the server's current copy; the cached copy only when the network fails.
  if (isNavigation) {
    // GitHub Pages' CDN keeps a page for ten minutes and `no-cache` does not reach past it, so for a while after each
    // release some loads got the new page and some the old one, with the old welcome text (user, 30 Nov 2026: "sometimes
    // load on old welcome text"). An address the CDN has never seen is fetched from the origin; the page ignores `_r`.
    const fresh = new URL(event.request.url);
    fresh.searchParams.set('_r', String(Date.now()));
    event.respondWith(
      fetch(fresh.href, { cache: 'no-store' }).then((networkResponse) => {
        if (networkResponse && networkResponse.status === 200) {
          const responseToCache = networkResponse.clone();
          // One copy per page, whatever record its address names (?space=, ?funder=: assets/permalinks.js), so a visit
          // to many records does not store the page once for each.
          caches.open(CACHE_NAME).then((cache) => {
            cache.put(url.origin + url.pathname, responseToCache);
          });
        }
        return networkResponse;
      }).catch(() => {
        return caches.match(event.request, { ignoreSearch: true })
          .then((res) => res || caches.match('./index.html'))
          .then((res) => res || caches.match('./'));
      })
    );
    return;
  }

  // Network-first with cache fallback for the page's own files
  // Revalidated on every load, so a release is never hidden behind the host's ten-minute HTTP cache.
  event.respondWith(
    fetch(event.request.url, { cache: 'no-cache' }).then((networkResponse) => {
      if (networkResponse && networkResponse.status === 200) {
        const responseToCache = networkResponse.clone();
        caches.open(CACHE_NAME).then((cache) => {
          cache.put(event.request, responseToCache);
        });
      }
      return networkResponse;
    }).catch(() => {
      // The page asks for its files with a `?v=` release number; the copies put away at install have none. Offline,
      // either copy will do, so the search part is ignored.
      return caches.match(event.request, { ignoreSearch: true });
    })
  );
});
