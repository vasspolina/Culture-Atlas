// Visit counting, without cookies and without anyone else's script. Off until window.ATLAS_ANALYTICS_URL (assets/config.js)
// holds the count address of a GoatCounter site, e.g. 'https://culture-atlas.goatcounter.com/count'.
//
// What is sent, as one small request per count: the page's path (never its query string or hash), its title, the site
// that linked here, and the screen width. For the three events below, a name instead of a path. Nothing is stored in the
// browser (but see ?count=off below), so a visitor is not followed from one day to the next. Never sent: what is typed into the chat, the text or
// files of a note, the settings, an API key.
//
// Nothing is sent when the browser asks not to be tracked (Do Not Track or Global Privacy Control), on localhost or a
// file opened from disk, or while a page is only being prerendered.
//
// To leave one browser out, open any page with ?count=off once; ?count=on counts it again. The choice is the one thing
// kept in local storage ('atlas-count' = 'off'), only in a browser that opened the link, and a short notice confirms it.
// The word is then taken off the address, so a link copied from the page does not switch anybody else off.
//
// Events: 'record/<id>' when a record is opened, 'chat/question' when a question is put to the chat (the words are not
// sent), 'gossip/on' when Gossip mode is switched on. window.atlasCount(name) adds one from anywhere on the page.
(function () {
  'use strict';
  var url = String(window.ATLAS_ANALYTICS_URL || '').replace(/\/+$/, '');
  var off = !/^https:\/\//.test(url)
    || navigator.doNotTrack === '1' || window.doNotTrack === '1' || navigator.globalPrivacyControl === true
    || location.protocol === 'file:'
    || /(^localhost$|^127\.|^10\.|^192\.168\.|^0\.0\.0\.0$|\.local$)/.test(location.hostname);

  var KEY = 'atlas-count';
  function notice(text) {
    var put = function () {
      var el = document.createElement('div');
      el.setAttribute('role', 'status');
      el.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:2147483647;max-width:calc(100vw - 32px);'
        + 'box-sizing:border-box;padding:12px 16px;background:#fff !important;color:#000 !important;border:1px solid #000;font-size:16px;line-height:1.4';
      document.body.appendChild(el);
      el.textContent = text;
      setTimeout(function () { el.remove(); }, 8000);
    };
    if (document.body) put(); else document.addEventListener('DOMContentLoaded', put);
  }
  var asked = (/[?&]count=(on|off)(?=&|$)/.exec(location.search) || [])[1];
  if (asked) {
    var kept = true;
    try { if (asked === 'off') localStorage.setItem(KEY, 'off'); else localStorage.removeItem(KEY); } catch (e) { kept = false; }
    notice(!kept ? 'This browser does not let the site keep the choice, so nothing changed.'
      : asked === 'off' ? 'Visits from this browser are no longer counted.' : 'Visits from this browser are counted again.');
    try {
      var rest = location.search.slice(1).split('&').filter(function (p) { return !/^count=(on|off)$/.test(p); }).join('&');
      history.replaceState(history.state, '', location.pathname + (rest ? '?' + rest : '') + location.hash);
    } catch (e) { /* the address keeps the word, nothing else changes */ }
  }
  try { if (localStorage.getItem(KEY) === 'off') off = true; } catch (e) { /* no storage: counted as before */ }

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
