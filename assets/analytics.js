// Visit counting, without cookies and without anyone else's script. Off until window.ATLAS_ANALYTICS_URL (assets/config.js)
// holds the count address of a GoatCounter site, e.g. 'https://culture-atlas.goatcounter.com/count'.
//
// What is sent, as one small request per count: the page's path (never its query string or hash), its title, the site
// that linked here, and the screen width. For the events below, a name instead of a path. Nothing about a visit is stored
// in the browser, so a visitor is not followed from one day to the next. Never sent: what is typed into the chat, the text or
// files of a note, the settings, an API key.
//
// Nothing is sent when the browser asks not to be tracked (Do Not Track or Global Privacy Control), on localhost or a
// file opened from disk, while a page is only being prerendered, or on a device switched off with #nocount.
//
// Opening the atlas with #nocount at the end of its address stops counting on that browser for good, whatever its
// network or VPN: one flag ('atlas-nocount') is kept in the browser's local storage, the only thing this file stores.
// #count switches it back on. The hash is taken off the address straight away, so a copied link does not carry it.
// GoatCounter's own switch (localStorage skipgc = 't') is honoured too.
//
// Events: 'record/<id>' when a record is opened, 'chat/question' when a question is put to the chat (the words are not
// sent), 'gossip/on' when Gossip mode is switched on, 'influence/on' when Influence mode is. window.atlasCount(name)
// adds one from anywhere on the page.
(function () {
  'use strict';
  var KEY = 'atlas-nocount';
  function stored(k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } }

  var flip = /^#(no)?count$/i.exec(location.hash);
  if (flip) {
    try {
      if (flip[1]) window.localStorage.setItem(KEY, '1'); else window.localStorage.removeItem(KEY);
    } catch (e) { /* storage blocked: the note below still says what was asked */ }
    try { history.replaceState(history.state, '', location.pathname + location.search); } catch (e) {}
    var saved = flip[1] ? stored(KEY) === '1' : stored(KEY) === null;
    note(!saved ? 'This browser blocks storage, so the setting could not be kept.'
      : flip[1] ? 'Visits from this browser are no longer counted.' : 'Visits from this browser are counted again.');
  }

  function note(text) {
    function show() {
      var el = document.createElement('div');
      el.setAttribute('role', 'status');
      el.textContent = text;
      el.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:2147483647;'
        + 'max-width:min(90vw,420px);padding:10px 16px;border-radius:8px;background:#111;color:#fff;'
        + 'font:14px/1.4 system-ui,sans-serif;text-align:center;box-shadow:0 4px 16px rgba(0,0,0,.25)';
      document.body.appendChild(el);
      setTimeout(function () { el.remove(); }, 5000);
    }
    if (document.body) show(); else document.addEventListener('DOMContentLoaded', show);
  }

  var url = String(window.ATLAS_ANALYTICS_URL || '').replace(/\/+$/, '');
  var off = stored(KEY) === '1' || stored('skipgc') === 't'
    || !/^https:\/\//.test(url)
    || navigator.doNotTrack === '1' || window.doNotTrack === '1' || navigator.globalPrivacyControl === true
    || location.protocol === 'file:'
    || /(^localhost$|^127\.|^10\.|^192\.168\.|^0\.0\.0\.0$|\.local$)/.test(location.hostname);

  function send(data) {
    if (off || document.visibilityState === 'prerender') return;
    data.s = window.screen ? window.screen.width : '';
    data.rnd = Math.random().toString(36).slice(2, 7);
    var q = Object.keys(data).filter(function (k) { return data[k] !== '' && data[k] != null && data[k] !== false; })
      .map(function (k) { return encodeURIComponent(k) + '=' + encodeURIComponent(data[k]); }).join('&');
    try {
      if (!(navigator.sendBeacon && navigator.sendBeacon(url + '?' + q))) { new Image().src = url + '?' + q; }
    } catch (e) { /* counting never breaks the page */ }
  }

  var last = '', lastAt = 0;
  window.atlasCount = function (name, title) {
    name = String(name || '').slice(0, 120);
    var now = Date.now();
    if (!name || (name === last && now - lastAt < 2000)) return;   // one open, one count
    last = name; lastAt = now;
    send({ p: name, t: title ? String(title).slice(0, 120) : '', e: true });
  };

  function view() {
    var ref = '';
    try { if (document.referrer && new URL(document.referrer).host !== location.host) ref = document.referrer.split('?')[0]; } catch (e) {}
    send({ p: location.pathname, t: document.title, r: ref });
  }
  if (document.visibilityState === 'visible' || !('visibilityState' in document)) view();
  else document.addEventListener('visibilitychange', function once() {
    if (document.visibilityState !== 'visible') return;
    document.removeEventListener('visibilitychange', once); view();
  });
})();
