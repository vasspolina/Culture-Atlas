// Culture Atlas Service Worker (network-first for the page, same-origin cache only)
const CACHE_NAME = 'culture-atlas-v1079';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './assets/institutions.js',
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

self.addEventListener('install', (event) => {
  self.skipWaiting();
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
        keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
      );
    })
  );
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
