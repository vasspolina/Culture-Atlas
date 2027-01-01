// Phone layout after a maps app (user, 3 Nov 2026: "make the cultural atlas work like the Google app on mobile").
// The globe fills the screen; the search and chat box floats over it at the bottom (user, 3 Nov 2026: "add a chat at the
// bottom not on top") with the suggested questions as a row of chips over it; a row of filters sits at the top, one at a time; Layers is a round button under it at the right that opens its menu as a sheet; a space's record is a sheet with three heights
// (peek, half, full) that follows the finger and snaps to the nearest one, and a pull down from peek closes it.
// Only phones (under 768px) are touched. The look itself is in assets/atlas.css, "PHONE: MAPS APP".
(function () {
  'use strict';
  const PHONE = () => window.innerWidth < 768;
  const root = document.documentElement;
  const $ = (id) => document.getElementById(id);

  // ---- Where a sheet's heights are, and where a released sheet lands (15 Nov 2026) ----
  // Shared by the record sheet and the reports sheet. Measured on a 390 x 664 phone, MoMA's record: peek was 354px and
  // half 365px, so a flick up from peek, or a tap on the grabber, moved the sheet 11px and looked like nothing; and a pull
  // down from full closed the record outright. So:
  // a height closer than 96px to the one under it, or to full, is not a stop (half goes when peek is already about half);
  // a flick lands on the next stop past where the finger is, in its direction, not one step from where the drag began;
  // only a sheet that began at its lowest stop is closed by a flick, and from higher up a pull lands on peek, unless it
  // is dragged slowly to under 60% of peek, which is putting it away by hand;
  // the speed is taken over the last 100ms of the drag, and a finger that rested before lifting has none.
  const STOP_GAP = 96;
  function sheetStops(names, heightOf) {
    const all = names.map((d) => ({ d, h: heightOf(d) }));
    const top = all.pop();
    const out = [all.shift()];
    all.forEach((s) => { if (s.h - out[out.length - 1].h >= STOP_GAP && top.h - s.h >= STOP_GAP) out.push(s); });
    out.push(top);
    return out;
  }
  // The stop a tap on the grabber goes to: one up, and from the top back to the lowest.
  function sheetStep(stops, detent) {
    const i = stops.findIndex((s) => s.d === detent);
    if (i < 0) return stops[stops.length - 1].d;   // at a height that is not a stop here (half, set from outside): up to full
    return stops[(i + 1) % stops.length].d;
  }
  // Times are the events' own (when the finger moved), not when the handler ran: the page is heavy, and a touchend that
  // waited on a busy frame read a quick flick as a finger that had stopped.
  function dragSpeed() {
    let pts = [];
    return {
      start(y, t) { pts = [{ y, t }]; },
      move(y, t) { pts.push({ y, t }); while (pts.length > 2 && t - pts[0].t > 100) pts.shift(); },
      // px per ms, positive downwards; none when the finger rested for 80ms before it lifted.
      end(t) {
        const a = pts[0], b = pts[pts.length - 1];
        if (!a || a === b || t - b.t > 80) return 0;
        return (b.y - a.y) / Math.max(1, b.t - a.t);
      },
    };
  }
  // Returns the name of the stop to land on, or null to close the sheet.
  function sheetLanding(stops, h, vel, from) {
    const low = stops[0];
    const fromLow = from === low.d || !stops.some((s) => s.d === from);
    if (Math.abs(vel) > 0.5) {
      if (vel < 0) return (stops.find((s) => s.h > h + 8) || stops[stops.length - 1]).d;
      const under = stops.filter((s) => s.h < h - 8).pop();
      if (under) return under.d;
      return fromLow ? null : low.d;
    }
    if (h < low.h * 0.6) return null;
    return stops.reduce((best, s) => (Math.abs(s.h - h) < Math.abs(best.h - h) ? s : best), low).d;
  }

  // ---- A mouse drags a sheet too (16 Dec 2026) ----
  // A desktop window under 768px gets the phone layout and has no finger. The sheets listened for touches only, so a mouse
  // could not move them (user: "bottom sheet cant drag on desctop"). The sheet's own start, move and end run from a mouse
  // or a pen as well: on.start(x, y, t, target) returns false to refuse, on.move(x, y, t, target, true) returns true once
  // the sheet is following, on.end(t) lands it. While it follows, nothing is selected and no link or picture is dragged
  // out of the page; the click a mouse sends when it lets go is swallowed, so a drag is never read as a press.
  function mouseDrag(el, on) {
    let down = null, dragged = false;
    const move = (e) => {
      if (!down || e.pointerId !== down.id) return;
      if (!on.move(e.clientX, e.clientY, e.timeStamp, down.target, true)) return;
      if (!dragged) {
        dragged = true;
        root.classList.add('gm-mouse-drag');
        const sel = window.getSelection && window.getSelection();
        if (sel && sel.removeAllRanges) sel.removeAllRanges();
      }
      e.preventDefault();
    };
    const up = (e) => {
      if (!down || e.pointerId !== down.id) return;
      down = null;
      ['pointermove', 'pointerup', 'pointercancel'].forEach((t) => window.removeEventListener(t, t === 'pointermove' ? move : up));
      on.end(e.timeStamp);
      if (!dragged) return;
      root.classList.remove('gm-mouse-drag');
      const eat = (c) => { c.stopPropagation(); c.preventDefault(); };
      window.addEventListener('click', eat, true);
      setTimeout(() => window.removeEventListener('click', eat, true), 0);
    };
    el.addEventListener('pointerdown', (e) => {
      if (e.pointerType === 'touch' || e.button !== 0 || down || !PHONE()) return;
      if (on.start(e.clientX, e.clientY, e.timeStamp, e.target, true) === false) return;
      down = { id: e.pointerId, target: e.target }; dragged = false;
      ['pointermove', 'pointerup', 'pointercancel'].forEach((t) => window.addEventListener(t, t === 'pointermove' ? move : up));
    });
    el.addEventListener('dragstart', (e) => { if (down) e.preventDefault(); });
  }

  function ready(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn);
    else fn();
  }

  ready(function () {
    // The chat's top bar is pulled down with a mouse as it is with a finger (index.html, attachPullToClose).
    (window.atlasChatPulls || []).forEach((p) => mouseDrag(p.head, p));

    const body = document.body;
    const sheet = $('dossier-bottom-sheet');
    const chatDrawer = $('curator-chat-drawer');
    const detailDrawer = $('detailDrawer');
    const card = $('mobileComposerCard');
    const input = $('chat-input');

    // ---- Which screen the phone is on --------------------------------------------------------------------------
    // gm-map: the map with nothing over it but the floating controls (the chat and the full record page are screens
    // of their own and keep the bar at the top). gm-sheet: a record sheet is up, so the search and chips step aside.
    function syncState() {
      const mode = body.dataset.mobileMode || 'map';
      const onMap = PHONE() && mode !== 'chat' && mode !== 'split'
        && !(chatDrawer && !chatDrawer.classList.contains('hidden'))
        && !(detailDrawer && !detailDrawer.classList.contains('hidden'));
      // gm-chat: the phone's chat, set as a sheet over the map like the record (user, 4 Nov 2026: "make chat part of the app,
      // same as the map"). The map stays drawn behind it.
      const onChat = PHONE() && mode === 'chat' && !(detailDrawer && !detailDrawer.classList.contains('hidden'));
      const changed = root.classList.contains('gm-map') !== onMap || root.classList.contains('gm-chat') !== onChat;
      root.classList.toggle('gm-chat', onChat);
      root.classList.toggle('gm-map', onMap);
      // The bar at the top comes and goes with this, so the map's height changes: let the globe redraw to fit.
      if (changed) requestAnimationFrame(() => window.dispatchEvent(new Event('resize')));
      root.classList.toggle('gm-sheet', onMap && !!sheet && !sheet.classList.contains('hidden'));
      // gm-record: the full record page is open. Its question box and top buttons are the map's (user, 16 Nov 2026: "make it
      // same as on other modes"); assets/atlas.css and assets/sheet.css key the box off :is(.gm-map,.gm-record).
      const onRecord = PHONE() && !!detailDrawer && !detailDrawer.classList.contains('hidden');
      if (root.classList.contains('gm-record') !== onRecord) { root.classList.toggle('gm-record', onRecord); requestAnimationFrame(() => window.dispatchEvent(new Event('resize'))); }
      if (!onMap && !onChat && !onRecord) closeMenu();
    }
    const watch = new MutationObserver(syncState);
    watch.observe(body, { attributes: true, attributeFilter: ['data-mobile-mode', 'class'] });
    [sheet, chatDrawer, detailDrawer].forEach((el) => el && watch.observe(el, { attributes: true, attributeFilter: ['class'] }));
    window.addEventListener('resize', syncState);

    // ---- Search box: a magnifier at the start, a menu at the end ------------------------------------------------
    let menuBtn = null, menu = null, anchorBtn = null;
    if (card && input) {
      // No icon before the words (user, 16 Nov 2026: "delete chat icon next to text in chat"): the box was led by a speech mark.
      // The desktop's prompt, word for word (user, 16 Nov 2026: "chat window says ask the atlas but it should say same as on
      // desktop"); it was "Ask the atlas". The box's name also says it finds places.
      // "a city" is out of the prompt (user, 30 Nov 2026: the first search field "also asks for a city"); a city's name
      // still finds the city.
      input.setAttribute('aria-label', 'Ask about a museum or a funder, or type a name to open its record');
      input.setAttribute('placeholder', 'Ask about a museum or a funder…');
      input.addEventListener('focus', () => { if (window.atlasLoadFunders) window.atlasLoadFunders(); });

      // Finding: a space's or a city's name on its own goes to the map (the record opens, or the map flies to the city)
      // instead of the chat. It is a find only when it has no question mark, is six words or fewer and names exactly one
      // space (the page's own matcher, or a name that starts with it) or one city; anything else is a question for the chat.
      const fold = (t) => String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
      function findOnMap(q) {
        const raw = String(q || '').trim();
        if (!raw || /\?/.test(raw) || raw.split(/\s+/).length > 6) return null;
        const A = window.ALL_INSTITUTIONS || (typeof ALL_INSTITUTIONS !== 'undefined' ? ALL_INSTITUTIONS : []);
        const f = fold(raw);
        if (f.length < 3) return null;
        const cities = window.ALL_CITIES_REGISTRY || (() => { try { return (0, eval)('ALL_CITIES_REGISTRY'); } catch (_) { return []; } })();
        const city = (cities || []).find((c) => fold(c.name) === f);
        if (city) return { city };
        const names = (i) => [i.name].concat(i.aliases || []).map(fold);
        const exact = A.filter((i) => names(i).includes(f));
        if (exact.length === 1) return { inst: exact[0] };
        // One word on its own finds a space only by its full name or a recorded short name: a word that only starts a name
        // ("tate" for Tate Modern) goes to the chat, which can say what is on the atlas under that word (user, 4 Nov 2026).
        const oneWord = f.split(' ').length === 1;
        if (oneWord) return null;
        const prefix = A.filter((i) => names(i).some((n) => n.startsWith(f + ' ') || n === f));
        if (prefix.length === 1) return { inst: prefix[0] };
        let m = null;
        try { m = window.AtlasNames && window.AtlasNames.findNamedSpace ? window.AtlasNames.findNamedSpace(raw, A) : null; } catch (_) { m = null; }
        // The matcher also finds a name inside a sentence; a find is the name alone, so its words must be most of the query.
        if (m && fold(m.name).split(' ').length >= f.split(' ').length - 1) return { inst: m };
        return null;
      }
      function find(e) {
        if (!PHONE() || !root.classList.contains('gm-map')) return;
        const hit = findOnMap(input.value);
        // A funder's whole name opens its record (assets/first-search.js), as a space's name opens the space's.
        const funder = !hit && !/\?/.test(input.value) && window.atlasFindFunder ? window.atlasFindFunder(input.value) : null;
        if (funder) {
          e.preventDefault(); e.stopImmediatePropagation();
          input.value = '';
          input.dispatchEvent(new Event('input', { bubbles: true }));
          try { input.blur(); } catch (_) {}
          funder.open();
          return;
        }
        if (!hit) return;
        e.preventDefault(); e.stopImmediatePropagation();
        input.value = '';
        input.dispatchEvent(new Event('input', { bubbles: true }));
        try { input.blur(); } catch (_) {}
        const g = (n) => { try { return (0, eval)(n); } catch (_) { return undefined; } };
        if (hit.city) { const fc = g('filterByCity'); if (typeof fc === 'function') fc(hit.city.name, true, false); return; }
        if (typeof window.selectInstitution === 'function') window.selectInstitution(hit.inst, false);
        const fly = g('flyTo'), base = g('baseRadius');
        if (typeof fly === 'function' && typeof hit.inst.lon === 'number') fly(hit.inst.lon, hit.inst.lat, typeof base === 'number' ? base * 6 : null);
      }
      // Caught first, before the page's own send, so a find never reaches the chat.
      input.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey) find(e); }, true);
      const sendBtn = $('mobileStickySendBtn');
      if (sendBtn) sendBtn.addEventListener('click', find, true);
      window.atlasFindOnMap = findOnMap;

      // The box is the chat's: with a conversation under way, a tap on the empty box goes back to it.
      input.addEventListener('focus', () => {
        if (!PHONE() || input.value.trim()) return;
        const hasTalk = !!document.querySelector('#curatorMessages > *:not(#curatorHeroGreeting):not(#curatorStarterPrompts)');
        if (hasTalk) { input.blur(); openChat(); }
      });

      // Chat stays one tap away on the map (user, 3 Nov 2026: "keep features like chat"): a button in the box opens
      // the conversation where it was left, or a fresh one when there is none yet. The menu's New chat starts over.
      const chatBtn = document.createElement('button');
      chatBtn.type = 'button';
      chatBtn.id = 'gmChatBtn';
      chatBtn.setAttribute('aria-label', 'Open the chat');
      chatBtn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg><span>Chat</span>';
      chatBtn.addEventListener('click', openChat);
      card.appendChild(chatBtn);

      menuBtn = document.createElement('button');
      menuBtn.type = 'button';
      menuBtn.id = 'gmMenuBtn';
      menuBtn.setAttribute('aria-label', 'Menu');
      menuBtn.setAttribute('aria-haspopup', 'true');
      menuBtn.setAttribute('aria-expanded', 'false');
      menuBtn.setAttribute('aria-controls', 'gmMenu');
      menuBtn.innerHTML = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>';
      card.appendChild(menuBtn);

      menu = document.createElement('div');
      menu.id = 'gmMenu';
      menu.setAttribute('role', 'menu');
      menu.setAttribute('aria-label', 'Menu');
      menu.hidden = true;
      // The menu is the page's own, not the search box's: the map's box and the chat's header both open it.
      document.body.appendChild(menu);

      // The menu holds the controls the top bar holds on the other screens, and calls the same buttons, so their
      // labels and pressed states are always the bar's own.
      // Gossip mode and Dark are on the buttons at the top of the screen, and Share information under the chat's box
      // (user, 16 Nov 2026), so they are not repeated here.
      const items = [
        ['mobileStickyVoiceBtn', 'Read answers aloud'],
        ['reset-state-btn', 'New chat'],
        ['topImagesBtn', 'Artists’ images'],   // a link: its click opens artists-images.html
      ];
      const buildMenu = () => {
        menu.innerHTML = '';
        items.forEach(([id, label]) => {
          const src = $(id);
          if (!src) return;
          const b = document.createElement('button');
          b.type = 'button';
          b.setAttribute('role', 'menuitem');
          b.textContent = label || src.textContent.trim();
          const pressed = src.getAttribute('aria-pressed');
          if (pressed !== null) { b.setAttribute('role', 'menuitemcheckbox'); b.setAttribute('aria-checked', pressed); }
          b.addEventListener('click', () => { closeMenu(true); src.click(); });
          menu.appendChild(b);
        });
        // The way back to the whole globe, from a city, a country or the street map. On a phone it was two buttons in the
        // street map's old bar (Exit and World) and the brand button in the top bar; now it is here, once.
        const g = (n) => { try { return (0, eval)(n); } catch (_) { return undefined; } };
        const zoomedIn = g('isCityStreetViewActive') || (g('selectedCityFilter') && g('selectedCityFilter') !== 'all') || (g('selectedCountryFilter') && g('selectedCountryFilter') !== 'all') || (g('currentRadius') > g('baseRadius') * 1.3);
        if (zoomedIn) {
          const w = document.createElement('button');
          w.type = 'button';
          w.setAttribute('role', 'menuitem');
          w.textContent = 'Whole world';
          w.addEventListener('click', () => {
            closeMenu(true);
            const back = $('backToWorldBtn');
            if (g('isCityStreetViewActive') && back) back.click();
            else if (typeof window.resetGlobeView === 'function') window.resetGlobeView();
          });
          menu.insertBefore(w, menu.firstChild);
        }
      };
      menuBtn.addEventListener('click', () => (menu.hidden ? openMenu(menuBtn) : closeMenu(true)));
      window.atlasToggleMenu = (anchor) => (menu.hidden ? openMenu(anchor) : closeMenu(true));
      function openMenu(anchor) {
        buildMenu();
        anchorBtn = anchor || menuBtn;
        // Under the button when it is in the top half of the screen, over it when in the bottom half.
        const r = anchorBtn.getBoundingClientRect();
        menu.style.right = Math.max(12, window.innerWidth - r.right) + 'px';
        if (r.top > window.innerHeight / 2) { menu.style.top = 'auto'; menu.style.bottom = (window.innerHeight - r.top + 6) + 'px'; }
        else { menu.style.bottom = 'auto'; menu.style.top = (r.bottom + 6) + 'px'; }
        menu.hidden = false;
        anchorBtn.setAttribute('aria-expanded', 'true');
        const first = menu.querySelector('button');
        if (first) first.focus();
      }
      menu.addEventListener('keydown', (e) => {
        const list = [...menu.querySelectorAll('button')];
        const i = list.indexOf(document.activeElement);
        if (e.key === 'Escape') { e.preventDefault(); closeMenu(true); }
        else if (e.key === 'ArrowDown') { e.preventDefault(); list[(i + 1) % list.length].focus(); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); list[(i - 1 + list.length) % list.length].focus(); }
      });
      document.addEventListener('pointerdown', (e) => {
        if (menu && !menu.hidden && !menu.contains(e.target) && !(anchorBtn && anchorBtn.contains(e.target))) closeMenu(false);
      });
    }
    function openChat() {
      closeMenu(false);
      // From the full record page (Back to chat, Share information): the record closes, as its cross does.
      if (detailDrawer && !detailDrawer.classList.contains('hidden')) detailDrawer.classList.add('hidden');
      const hasTalk = !!document.querySelector('#curatorMessages > *:not(#curatorHeroGreeting):not(#curatorStarterPrompts)');
      if (!hasTalk && typeof window.resetToNewChat === 'function') window.resetToNewChat();
      chatDrawer && chatDrawer.classList.add('hidden');
      sheet && sheet.classList.add('hidden');
      if (typeof window.setMobileViewMode === 'function') window.setMobileViewMode('chat');
      document.getElementById('tab-chat')?.classList.add('is-on');
      const box = $('workInput');
      if (box) setTimeout(() => { try { box.focus({ preventScroll: true }); } catch (_) { box.focus(); } }, 60);
    }
    window.atlasOpenPhoneChat = openChat;
    function closeMenu(refocus) {
      if (!menu || menu.hidden) return;
      menu.hidden = true;
      const a = anchorBtn || menuBtn;
      a.setAttribute('aria-expanded', 'false');
      if (refocus) a.focus();
    }

    // ---- The chat's header, as the record sheet's: a title, the same menu, and one cross ----------------------------
    // The chat's box keeps the desktop's prompt (user, 16 Nov 2026: "it should say same as on desktop"). It had been cut to
    // "Ask about a space or a funder" when the box was a one-line pill; it is now the full width over its buttons, so the
    // whole prompt fits.

    const chatHead = $('phoneChatHead');
    if (chatHead) {
      // Chat and Details are tabs (user, 9 Nov 2026: "chat details into tab"), as the Claude app sets Chat and Preview over
      // an artifact: a strip at the left of the head, the open one underlined, the ⋮ menu and the cross at the right. In
      // the chat the Chat tab is the open one and does nothing; Details opens the record as a page of its own, whose own
      // strip (below) has Details open and Chat as the way back. Details is there only once a space is known.
      const title = chatHead.querySelector('.flex-1');
      const strip = document.createElement('div');
      strip.className = 'gm-head-tabs';
      strip.setAttribute('role', 'tablist');
      strip.setAttribute('aria-label', 'Chat or the museum\u2019s details');
      const chatTab = document.createElement('button');
      chatTab.type = 'button';
      chatTab.id = 'gmChatTab';
      chatTab.setAttribute('role', 'tab');
      chatTab.setAttribute('aria-selected', 'true');
      chatTab.textContent = 'Chat';
      strip.appendChild(chatTab);
      const det = $('phoneChatDetailsBtn');
      if (det) { det.setAttribute('role', 'tab'); det.setAttribute('aria-selected', 'false'); strip.appendChild(det); }
      if (title) title.replaceWith(strip); else chatHead.insertBefore(strip, chatHead.firstElementChild ? chatHead.firstElementChild.nextSibling : null);
      const b = document.createElement('button');
      b.type = 'button';
      b.id = 'gmChatMenuBtn';
      b.setAttribute('aria-label', 'Menu');
      b.setAttribute('aria-haspopup', 'true');
      b.setAttribute('aria-expanded', 'false');
      b.setAttribute('aria-controls', 'gmMenu');
      b.innerHTML = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>';
      b.addEventListener('click', () => { if (window.atlasToggleMenu) window.atlasToggleMenu(b); });
      const close = $('phoneChatCloseBtn');
      chatHead.insertBefore(b, close || null);
      // The head's fade shows only once the conversation is scrolled under it (assets/sheet.css, "THE CHAT WINDOW, SET AS
      // AN iOS SHEET"), as an iOS sheet's bar does.
      const scroller = $('curatorScrollArea');
      if (scroller) {
        const mark = () => chatHead.toggleAttribute('data-scrolled', scroller.scrollTop > 2);
        scroller.addEventListener('scroll', mark, { passive: true });
        mark();
      }
      // The Share information form as the chat (user, 17 Nov 2026: "Make the share information form look like this too"). The
      // form opens in the chat's window, so it takes the chat's head instead of its own row (Back, the title, Close): the title
      // centred where Chat stands, and the round cross at the left closing the form back to the chat, where in the chat it
      // closes the chat to the map. The form's own row is put away in assets/sheet.css; its heading stays for screen readers,
      // so the head's copy of it is hidden from them. The form scrolls in #workBottomDock, so the head's fade follows that too.
      const shareTitle = document.createElement('span');
      shareTitle.className = 'gm-share-title';
      shareTitle.setAttribute('aria-hidden', 'true');
      shareTitle.textContent = ($('noteFormTitle') && $('noteFormTitle').textContent.trim()) || 'Share information';
      strip.appendChild(shareTitle);
      const inShare = () => body.classList.contains('chat-input-mode-active');
      const closeLabel = close ? close.getAttribute('aria-label') : '';
      if (close) {
        close.addEventListener('click', (e) => {
          if (!PHONE() || !inShare() || typeof window.toggleChatShare !== 'function') return;
          e.preventDefault(); e.stopImmediatePropagation();
          window.toggleChatShare();
        }, true);
      }
      const dock = $('workBottomDock');
      const markDock = () => { if (inShare() && dock) chatHead.toggleAttribute('data-scrolled', dock.scrollTop > 2); };
      if (dock) dock.addEventListener('scroll', markDock, { passive: true });
      new MutationObserver(() => {
        if (close) close.setAttribute('aria-label', inShare() ? 'Close the note and go back to the chat' : closeLabel);
        if (inShare()) markDock(); else if (scroller) chatHead.toggleAttribute('data-scrolled', scroller.scrollTop > 2);
      }).observe(body, { attributes: true, attributeFilter: ['class'] });
    }

    // ---- Buttons at the top of the screen: Back to chat, Dark, Gossip mode (user, 16 Nov 2026) ----------------------
    // On the map and in the chat the phone's top bar is hidden, so Dark and Gossip mode had been two taps away in the ⋮
    // menu. They sit in a row at the top instead, with Back to chat beside them wherever the chat is not what is on screen:
    // on the map, and on the Share information form. The row calls the top bar's own buttons, so their labels and pressed
    // states stay the bar's. The look, and where it shows, is in assets/atlas.css, "PHONE: TOP BUTTONS".
    if (!$('gmTopBtns')) {
      const bar = document.createElement('div');
      bar.id = 'gmTopBtns';
      bar.setAttribute('role', 'toolbar');
      bar.setAttribute('aria-label', 'Chat, dark mode and gossip mode');
      const mk = (id, label, onClick) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.id = id;
        b.textContent = label;
        b.addEventListener('click', onClick);
        bar.appendChild(b);
        return b;
      };
      mk('gmBackChatBtn', 'Back to chat', () => {
        // On the note form it leaves the note; anywhere else it opens the conversation where it was left.
        if (body.classList.contains('chat-input-mode-active') && typeof window.toggleChatShare === 'function') window.toggleChatShare();
        else openChat();
      });
      const themeBtn = mk('gmThemeBtn', 'Dark', () => { if (typeof window.toggleTheme === 'function') window.toggleTheme(); });
      const gossipBtn = mk('gmGossipBtn', 'Gossip mode', () => { if (typeof window.toggleGossipMode === 'function') window.toggleGossipMode(); });
      body.appendChild(bar);
      const srcTheme = $('mobileThemeBtn'), srcGossip = $('mobileGossipBtn');
      const mirror = () => {
        if (srcTheme) {
          themeBtn.textContent = srcTheme.textContent.trim() || 'Dark';
          const l = srcTheme.getAttribute('aria-label');
          if (l) themeBtn.setAttribute('aria-label', l);
        }
        gossipBtn.setAttribute('aria-pressed', srcGossip ? srcGossip.getAttribute('aria-pressed') || 'false' : String(body.classList.contains('gossip-mode-active')));
      };
      [srcTheme, srcGossip].forEach((el) => el && new MutationObserver(mirror).observe(el, { attributes: true, childList: true, characterData: true, subtree: true }));
      mirror();
    }
    // ---- Share information under the map's box too (user, 16 Nov 2026: "where is share information button underneath
    // the chat like on desktop?") ----
    // The map's box is the chat's way in, so Share information hangs under it as it does under the chat's own box. The bar
    // is a reversed column (the box at the bottom), so the button goes in first to land under the box. It opens the chat
    // and the note form in it, where the note is written. The look is in assets/sheet.css, "THE PHONE'S TOP BUTTONS".
    const stickyBar = $('mobileStickyInputBar');
    if (stickyBar && !$('gmMapShareBtn')) {
      const ms = document.createElement('button');
      ms.type = 'button';
      ms.id = 'gmMapShareBtn';
      ms.textContent = 'Share information';
      ms.title = 'Share information: add what you know, or what the atlas is missing';
      ms.addEventListener('click', () => {
        openChat();
        setTimeout(() => {
          if (!body.classList.contains('chat-input-mode-active') && typeof window.toggleChatShare === 'function') window.toggleChatShare();
        }, 80);
      });
      stickyBar.insertBefore(ms, stickyBar.firstChild);
    }

    // The filter row hangs under these buttons, and the chat sheet and the Layers button hang under the row by --gmChips-h
    // (assets/sheet.css). Nothing set it, so they used its 46px fallback while the row, wrapped to two lines, was taller.
    // It is the row's bottom edge, measured whenever the row changes size; a hidden row keeps the last value.
    const publishChips = () => {
      const row = $('gmChips');
      if (!row || !row.offsetHeight) return;
      root.style.setProperty('--gmChips-h', Math.round(row.getBoundingClientRect().bottom) + 'px');
      // The globe is fitted into the room under the row (index.html, measureWtPhoneRoom).
      if (typeof window.atlasMeasurePhoneRoom === 'function') window.atlasMeasurePhoneRoom();
    };
    const watchChips = () => {
      const row = $('gmChips');
      if (!row) return false;
      if (window.ResizeObserver) new ResizeObserver(publishChips).observe(row);
      new MutationObserver(publishChips).observe(root, { attributes: true, attributeFilter: ['class'] });
      publishChips();
      return true;
    };
    if (!watchChips()) ready(() => setTimeout(watchChips, 0));

    // ---- One of each in the chat (user, 6 Nov 2026: "make chat window not repeating buttons") ----
    // The keyboard's own close key does what the composer's chevron did, and the chevron sat over the words being typed,
    // so on a phone it goes. On the note screen itself it stays. Share information is no longer hidden here: it hangs under
    // the chat's box (user, 16 Nov 2026; assets/sheet.css places it) and has left the ⋮ menu instead.
    const shareBtn = $('chatShareBtn');
    if (shareBtn) {
      const syncShare = () => {
        const off = PHONE() && !body.classList.contains('chat-input-mode-active');
        [$('workKbCloseBtn')].forEach((el) => {
          if (!el) return;
          if (off) el.style.setProperty('display', 'none', 'important');
          else el.style.removeProperty('display');
        });
      };
      new MutationObserver(syncShare).observe(body, { attributes: true, attributeFilter: ['class'] });
      window.addEventListener('resize', syncShare);
      syncShare();
    }

    // ---- The street map's bar: one back button and the place's name -------------------------------------------------
    // The old bar held Exit, World, the country and the place in a square box; Exit and World both left the street map. On a
    // phone it is a round back button (what Exit did: back to the globe at this place) beside the place's name, and Whole
    // world is in the menu.
    const exitBtn = $('exitStreetViewBtn');
    if (exitBtn) {
      exitBtn.setAttribute('aria-label', 'Back to the globe');
      const ico = document.createElement('span');
      ico.className = 'gm-back-ico';
      ico.setAttribute('aria-hidden', 'true');
      ico.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>';
      exitBtn.insertBefore(ico, exitBtn.firstChild);
    }

    // ---- Layers: a round button; the panel is a sheet from the bottom --------------------------------------------
    const layersBtn = $('layersBtn');
    if (layersBtn) {
      layersBtn.setAttribute('aria-label', 'Layers');
      const icon = document.createElement('span');
      icon.className = 'gm-layers-icon';
      icon.setAttribute('aria-hidden', 'true');
      icon.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M12 3 2.5 8.5 12 14l9.5-5.5z"/><path d="m4.6 12.3-2.1 1.2L12 19l9.5-5.5-2.1-1.2"/></svg>';
      layersBtn.insertBefore(icon, layersBtn.firstChild);
    }

    // The sheet's scrim is #layersControl's own ::before (atlas.css, PHONE: LAYERS SHEET AND COLOUR KEY), so a tap on it lands
    // on the control itself, which the menu's own outside-tap rule counts as inside: it closes the sheet here instead.
    const layersControl = $('layersControl');
    layersControl?.addEventListener('click', (e) => {
      if (e.target === layersControl && PHONE()) layersControl.querySelector('.layers-close')?.click();
    });

    // ---- Colour key: in the Layers sheet, not on the map (user, 9 Nov 2026: "rethink the color key") --------------
    // On a phone the key is the first section of the Layers sheet, whose title already says legend: the map carries only the
    // Layers and location buttons, as a maps app does, and what the colours mean is read where the layers are chosen. Open on
    // the map by default it had covered it (at 320px wide it left 31px of map between its foot and the composer), and folded
    // to a button of three dots, earlier the same day, it was a mark that said nothing. The desktop key stays on the map: the
    // section goes back to its place when the window grows past a phone.
    const key = $('mapColourKey'), layersPanel = $('layersPanel');
    if (key && layersPanel) {
      const home = key.parentNode, after = key.nextSibling;
      const head = layersPanel.querySelector('.layers-header');
      const place = () => {
        const inPanel = key.parentNode === layersPanel;
        if (PHONE() && !inPanel) { key.classList.add('layers-section'); if (head) head.insertAdjacentElement('afterend', key); else layersPanel.prepend(key); }
        else if (!PHONE() && inPanel) { key.classList.remove('layers-section'); home.insertBefore(key, after); }
      };
      place();
      window.addEventListener('resize', place);
    }

    // ---- The filter row at the top of the map --------------------------------------------------------------------
    // All spaces, then one chip per filter from the Layers menu, one at a time (user, 7 Nov 2026: "make filters above
    // instead of layers, so if clicked it only shows what clicked"). assets/layers.js builds the row and owns the rule.
    // The look is in assets/atlas.css under PHONE: MAPS APP (#gmChips); it shows on the map screen only.
    if (!$('gmChips')) {
      const row = document.createElement('div');
      row.id = 'gmChips';
      body.appendChild(row);
      // Clean, Flagged and Unverified follow the other filters, as on the desktop (user, 11 Nov 2026: "filters and chat need
      // to match desktop version"). They drive the grade filter in assets/layers.js; one at a time, pressed again for all.
      // Unverified is not a filter (user, 15 Nov 2026: "delete images filter and unverified").
      // The five funding grades, A to F, in place of Clean and Flagged, as on the desktop (user, 19 Nov 2026): they drive
      // the grade filter the list of grades does (assets/layers.js atlasSetLetterGrade). data-grade is 1 to 5.
      // One grade chip, grade A, named Untainted funding, in place of the five (user, 1 Dec 2026: "delete grades from filters,
      // just add one for grade a and call it Untainted funding"; then of Grade F: "rename grade f filter as well", "Flagged").
      // Each drives the same grade filter, set to 1 or 5.
      // Named by the grade (a review of the page, 5 Dec 2026: the chips and the letters under How grades work were two words for
      // one filter): "Grade A, untainted" and "Grade F, flagged".
      const GRADES = [[1, 'Grade A, untainted', 'Show only grade A spaces, untainted funding (amounts published, no flagged funder)'], [5, 'Grade F, flagged', 'Show only grade F spaces, flagged (two or more flagged funders, or one and a protest)']];
      const gradeChips = () => {
        if (typeof window.atlasSetLetterGrade !== 'function' || !row.querySelector('button')) return;
        if (!row.querySelector('button[data-grade]')) GRADES.forEach(([n, l, t]) => {
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'gm-filter-chip sh-grade-chip sh-letter-chip';
          b.dataset.grade = String(n);
          b.textContent = l;
          b.title = `${t}; press again to show every space`;
          b.addEventListener('click', () => window.atlasSetLetterGrade(window.atlasLetterGrade() === n ? null : n));
          row.appendChild(b);
        });
        const on = window.atlasLetterGrade();
        row.querySelectorAll('button[data-grade]').forEach((b) => b.setAttribute('aria-pressed', String(Number(b.dataset.grade) === on)));
      };
      document.addEventListener('atlas:letter-grade', () => gradeChips());
      // After assets/layers.js has repainted the row, which marks every chip without a layer as "All".
      document.addEventListener('atlas:filter', () => setTimeout(gradeChips));
      const build = () => typeof window.atlasFilterChips === 'function' && window.atlasFilterChips(row, 'gm-filter-chip') && (gradeChips(), true);
      if (!build()) {
        const t = setInterval(() => { if (build()) clearInterval(t); }, 500);
        setTimeout(() => clearInterval(t), 20000);
      }
    }

    // ---- Record sheet: peek, half and full, like a maps app's place sheet -----------------------------------------
    if (sheet) {
      // The actions (Ask in chat, Full record, Money map, Website…) go straight under the name, as a place sheet's
      // row of buttons, so they are in reach at the peek height. The sheet is the phone's only; the desktop is untouched.
      const titleBlock = sheet.querySelector('.sheet-title-block');
      const actions = sheet.querySelector('.record-action-row');
      if (titleBlock && actions) {
        actions.classList.add('gm-actions');
        titleBlock.parentNode.insertBefore(actions, titleBlock.nextSibling);
      }

      buildPlaceCard(sheet, titleBlock, actions);

      const sizeBtn = $('sheet-size-btn');
      const closeBtn = $('close-sheet-btn');
      // The sheet's cross is the only one: on a funder's record (assets/hq-detail.js) it closes that record too, and says
      // the visitor closed it, so the influence map lets the funder go: until 14 Dec 2026 the map stayed pale round the
      // funder's museums with no record open (the card at peek already leaves the map in sight). A pull down and Escape
      // close the sheet through this button too.
      closeBtn?.addEventListener('click', () => { if (sheet.classList.contains('is-hq-sheet') && typeof window.atlasHqClose === 'function') window.atlasHqClose(true); });
      const chrome = $('sheet-drag-handle');
      // Two heights on a phone (user, 20 Nov 2026: "interaction between half sheet and then full sheet ... I like to be able to
      // browse on the map"): a short card over the foot of the map, and the full page. A space or a city chosen on the map
      // opens as the card, so the map stays in sight and the next space is one tap away; pulled up, or its grabber or a tab
      // tapped, it is the full page of 19 Nov, with the chat's Chat and Details tabs. Opened from the chat it is that page at
      // once. The third height, half, went: three stops a few dozen pixels apart were what made the sheet hard to place.
      const DETENTS = ['peek', 'full'];
      let detent = 'peek';
      // The drag listener follows the height (placeMove, below); it is set up after the sheet's first heights.
      let moveReady = false;
      // Opened from the chat (its Details tab, a link in an answer): the full page, never the card.
      let viaChat = false;
      // The page's look (the chat's head, no grabber) is the root class gm-from-chat; it is on whenever the sheet is full.
      let pageLook = () => {};

      // The height is the custom property --gm-h, not style.height: an older phone rule pins the sheet's height with
      // !important, which an inline height cannot beat (atlas.css, "PHONE: MAPS APP").
      // The heights are measured against the map the sheet sits in, so they hold with the keyboard and on any phone.
      const room = () => (sheet.parentElement ? sheet.parentElement.clientHeight : window.innerHeight);
      const safeBottom = (() => {
        let v = null;
        return () => {
          if (v !== null) return v;
          const probe = document.createElement('div');
          probe.style.cssText = 'position:fixed;left:0;bottom:0;width:1px;height:env(safe-area-inset-bottom,0px);visibility:hidden;pointer-events:none';
          document.body.appendChild(probe); v = probe.offsetHeight || 0; probe.remove();
          return v;
        };
      })();
      function heightOf(d) {
        const h = room();
        if (d === 'full') {
          // Full opens up to the row of top buttons and no further, as the chat does (user, 17 Nov 2026: "Make other windows
          // look like this too"): it stops 4px under the row's foot. Opened from the chat it is a page of its own, the whole map.
          const row = $('gmTopBtns');
          if (root.classList.contains('gm-from-chat') || !row || !row.offsetHeight || !sheet.parentElement) return h;
          const over = Math.round(row.getBoundingClientRect().bottom + 4 - sheet.parentElement.getBoundingClientRect().top);
          return over > 0 ? h - over : h;
        }
        if (d === 'half') return Math.round(h * 0.55);
        // Peek holds the title and the description (user, 3 Nov 2026: "bottom drawer needs to fit title and description"):
        // for a space, its name, grade, place and actions down to the end of its summary; for a funder's record (assets/hq-detail.js),
        // its head block (kind, name, place, source). Never more than 70% of the map, so some map stays in sight, never less than 168px.
        const bottomOf = (el) => (el && el.offsetParent !== null ? el.getBoundingClientRect().bottom - sheet.getBoundingClientRect().top + sheet.scrollTop : 0);
        let end = 0;
        if (sheet.classList.contains('is-hq-sheet')) {
          // A funder's record opens with a head block: its kind, its name, Ask in chat, its place and its source. That is its
          // title and description, so peek ends under it.
          const panel = $('hqPanel');
          const head = panel && (panel.querySelector('.record-head') || panel.querySelector('h2'));
          end = bottomOf(head);
        } else {
          // The tabs (Overview, Funding, Record, Sources) are the first row, then the title block with the description, then
          // the actions: peek ends under the actions, whole, or under the title block when there are none.
          end = bottomOf(actions) || bottomOf(titleBlock);
        }
        // The iPhone's home strip covers the page's bottom edge (the page runs under it, viewport-fit=cover), so peek leaves
        // room for it, or the actions sat under it (user, 4 Nov 2026: text overlapped at the bottom when a space was opened).
        // The card never takes more than 45% of the map, so the spaces around the chosen one stay in sight (it was 70%).
        // Where the actions do not fit under that, the card ends under the description, whole, and not through the middle of
        // the buttons: they are the first thing in the page when it is pulled up.
        const cap = Math.round(h * 0.45), pad = 20 + safeBottom();
        if (end && end + pad > cap && !sheet.classList.contains('is-hq-sheet')) {
          const title = bottomOf(titleBlock);
          if (title && title + 12 + safeBottom() <= cap) return Math.max(168, Math.round(title + 12 + safeBottom()));
        }
        end = end ? end + pad : 168;
        return Math.max(168, Math.min(Math.round(end), cap));
      }
      function setDetent(d, animate) {
        if (viaChat) d = 'full';   // opened from the chat: a page of its own, always full
        if (d === 'half') d = 'peek';
        pageLook(d === 'full');    // before the height is read: the page is the whole screen, the card stops under the top row
        detent = d;
        sheet.dataset.detent = d;
        sheet.classList.toggle('is-large', d === 'full');
        // gm-still: no animation (the CSS transition is !important, so an inline 'none' would not stop it).
        sheet.classList.toggle('gm-still', animate === false);
        if (animate === false) requestAnimationFrame(() => requestAnimationFrame(() => sheet.classList.remove('gm-still')));
        sheet.style.setProperty('--gm-h', heightOf(d) + 'px');
        if (d !== 'full') sheet.scrollTop = 0;
        // The map is fitted and centred in the room over the card (index.html, measureWtBand), so it is told the card's new height.
        if (typeof window.atlasMeasurePhoneRoom === 'function') window.atlasMeasurePhoneRoom();
        if (moveReady) placeMove();
        if (sizeBtn) {
          sizeBtn.setAttribute('aria-expanded', String(d === 'full'));
          sizeBtn.setAttribute('aria-label', d === 'full' ? 'Shrink museum details' : 'Expand museum details');
        }
      }
      // A record asked for at full (the Full record action, a link in the chat) stays at full: the sheet's own "a new
      // record opens at peek" below runs a frame later and used to undo it, so Full record often opened at peek (15 Nov 2026).
      // The ask holds until the sheet is closed and stays closed (opening a record can hide and show it in one go), or is
      // moved by hand or by the map to another height.
      let askedFull = false;
      const openAt = () => (viaChat || askedFull ? 'full' : 'peek');
      window.atlasSetSheetDetent = (d) => { if (!DETENTS.includes(d)) return; askedFull = d === 'full'; setDetent(d); };

      // The grabber, tapped or pressed with Enter, steps up a height, and from full goes back to peek.
      sizeBtn?.addEventListener('click', () => { askedFull = false; setDetent(sheetStep(sheetStops(DETENTS, heightOf), detent)); });

      // A new record opens at peek, scrolled to its name, so the space stays in sight on the map above it.
      // A funder's record opening in the sheet, or giving way to the space again, starts at peek too.
      let wasHidden = sheet.classList.contains('hidden'), wasHq = sheet.classList.contains('is-hq-sheet');
      new MutationObserver(() => {
        const hidden = sheet.classList.contains('hidden'), hq = sheet.classList.contains('is-hq-sheet');
        if (hidden) { sheet.scrollTop = 0; sheet.style.removeProperty('--gm-h'); setTimeout(() => { if (sheet.classList.contains('hidden')) askedFull = false; }, 0); }
        else if ((wasHidden || hq !== wasHq) && PHONE()) requestAnimationFrame(() => setDetent(openAt(), false));
        wasHidden = hidden; wasHq = hq;
      }).observe(sheet, { attributes: true, attributeFilter: ['class'] });
      const name = $('dossier-sheet-name');
      if (name) new MutationObserver(() => {
        sheet.scrollTop = 0;
        if (PHONE() && !sheet.classList.contains('hidden')) requestAnimationFrame(() => setDetent(detent === 'full' ? 'full' : openAt(), false));
      }).observe(name, { childList: true, characterData: true, subtree: true });
      // Not for the record opened from the chat: its page is pinned to the screen by its own rules, and setting the height
      // again restyled the page while it was being scrolled, which on an iPhone stops the scroll (28 Nov 2026).
      // Nor for any record at full: opened from the map and pulled up it is the same pinned page (pageLook), and an iPhone
      // fires resize while it scrolls (its toolbar grows and shrinks), so each one rewrote the sheet's height and classes
      // under the finger and the scroll froze mid-page (user, 6 Dec 2026: "still stuck on mobile"). Only the card is refitted.
      window.addEventListener('resize', () => { if (PHONE() && !viaChat && detent !== 'full' && !sheet.classList.contains('hidden')) setDetent(detent, false); });
      // While at peek, a record that fills in after it opened (a funder's record waits for assets/hq.json) is measured again.
      let remeasure = 0;
      const body = $('dossier-sheet-scrollable-body');
      if (body) new MutationObserver(() => {
        if (!PHONE() || sheet.classList.contains('hidden') || detent !== 'peek') return;
        cancelAnimationFrame(remeasure);
        // Checked again in the frame: the sheet may have been sent to full since this was queued, and peek then undid it.
        remeasure = requestAnimationFrame(() => { if (detent === 'peek') setDetent('peek', false); });
      }).observe(body, { childList: true, subtree: true });
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (PHONE() && !sheet.classList.contains('hidden') && detent === 'peek') setDetent('peek', false); });

      // Dragging. Below full the whole sheet moves with the finger; at full the record scrolls, and only a pull down
      // from its top bar (the cross, Chat and Details) moves the sheet. On release it snaps to the nearest height, a flick
      // goes one further, and a pull well below peek closes it.
      // A drag may start anywhere but a text field (12 Nov 2026). It used to skip buttons and links, and below full the sheet
      // does not scroll, so a swipe that began on the actions, the tabs, the Overview rows or a city's list of spaces moved
      // nothing at all. A tap is still a tap: only a move past 6px becomes a drag, and a drag is never read as a click.
      // A sideways move is left to the rows that scroll sideways (the actions, the tabs).
      let x0 = 0, y0 = null, h0 = 0, dragging = false;
      const speed = dragSpeed();
      // A finger and a mouse share the three steps below (mouseDrag, at the top of this file).
      const dragStart = (x, y, t, target) => {
        // Opened from the chat, the record is a page of its own at full height: it only scrolls, it is never dragged.
        if (!PHONE() || viaChat) { y0 = null; return false; }
        if (target.closest('input, textarea, select, [contenteditable="true"]')) { y0 = null; return false; }
        x0 = x; y0 = y; h0 = sheet.offsetHeight; dragging = false; speed.start(y0, t);
        return true;
      };
      sheet.addEventListener('touchstart', (e) => {
        if (e.touches.length !== 1) { y0 = null; return; }
        dragStart(e.touches[0].clientX, e.touches[0].clientY, e.timeStamp, e.target);
      }, { passive: true });
      // True once the sheet is following the finger or the mouse.
      const dragMove = (x, y, t, target) => {
        if (y0 === null) return false;
        const d = y - y0;
        if (!dragging) {
          if (Math.abs(d) < 6) { if (Math.abs(x - x0) >= 6) y0 = null; return false; }
          if (Math.abs(x - x0) > Math.abs(d)) { y0 = null; return false; }
          const inChrome = chrome && chrome.contains(target);
          // At full, the record scrolls; only a pull from the top bar moves the sheet (the listener is only there, below).
          if (detent === 'full' && !inChrome) { y0 = null; return false; }
          dragging = true;
          sheet.classList.add('gm-still');
          // The full page is pinned to the whole screen by its own rules, whatever --gm-h says: the pull down followed the
          // finger in the variable only, and the release read the pinned height and went back to full. So the page's look
          // comes off for the length of the pull, and the sheet under it moves; landing at full puts it back.
          if (detent === 'full') pageLook(false);
        }
        speed.move(y, t);
        sheet.style.setProperty('--gm-h', Math.max(64, Math.min(room(), h0 - d)) + 'px');
        return true;
      };
      const onSheetMove = (e) => {
        if (dragMove(e.touches[0].clientX, e.touches[0].clientY, e.timeStamp, e.target) && e.cancelable) e.preventDefault();
      };
      // The listener can stop a scroll, so the browser asks the page before it scrolls the record at all, and waits for the
      // answer while the page is busy: on an iPhone the scroll then stuck. The record opened from the chat is never
      // dragged, so it has no listener (28 Nov 2026). The full record opened from the map kept one on the whole sheet, for a
      // pull down from the record's top, and froze mid-page the same way (user, 2 Dec 2026: "the scroll still is getting
      // stuck on details on mobile", "freezes mid-page"). At full the listener sits on the top bar alone, so the record
      // itself scrolls without asking; below full it is on the whole sheet, which moves rather than scrolls.
      let moveAt = null;
      function placeMove() {
        const want = viaChat ? null : (detent === 'full' && chrome ? chrome : sheet);
        if (want === moveAt) return;
        if (moveAt) moveAt.removeEventListener('touchmove', onSheetMove);
        if (want) want.addEventListener('touchmove', onSheetMove, { passive: false });
        moveAt = want;
      }
      moveReady = true;
      placeMove();
      const dragEnd = (t) => {
        if (y0 === null) return;
        y0 = null;
        if (!dragging) return;
        dragging = false;
        sheet.classList.remove('gm-still');
        const to = sheetLanding(sheetStops(DETENTS, heightOf), sheet.offsetHeight, speed.end(t), detent);
        askedFull = false;
        if (to === null) { closeBtn?.click(); return; }
        setDetent(to);
      };
      const end = (e) => dragEnd(e.timeStamp);
      sheet.addEventListener('touchend', end, { passive: true });
      sheet.addEventListener('touchcancel', end, { passive: true });
      mouseDrag(sheet, { start: dragStart, move: dragMove, end: dragEnd });

      // The wheel (16 Dec 2026). Below full the sheet moves and does not scroll, so a mouse wheel or a trackpad over the
      // card did nothing, and with no finger to pull it up the rest of the record could not be reached (user: "the scroll
      // through content still getting stuck"). A scroll down over the card opens the full page, which then scrolls.
      // The listener is passive: it never holds up a scroll.
      let wheelSum = 0, wheelAt = 0;
      sheet.addEventListener('wheel', (e) => {
        if (!PHONE() || viaChat || detent === 'full' || dragging || sheet.classList.contains('hidden')) return;
        if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
        if (e.timeStamp - wheelAt > 300) wheelSum = 0;
        wheelAt = e.timeStamp;
        wheelSum += e.deltaMode === 1 ? e.deltaY * 16 : e.deltaY;
        if (wheelSum > 24) { wheelSum = 0; askedFull = false; setDetent('full'); }
      }, { passive: true });

      // ---- Details from the chat, as the Claude app opens an artifact (user, 6 Nov 2026: "function more like Claude with
      // details toggle and back button"; 9 Nov 2026: "chat details into tab") ----
      // The chat's Details tab opens the record as a page of its own: full height, scrolling, never dragged, with the same
      // strip of two tabs at its top as the chat's head, Chat and Details, Details now the open one. Chat goes back to the
      // conversation where it was left, scrolled where it was. The sheet's grabber and cross are put away while it is open,
      // so no control is on screen twice; Ask in chat stays, pressed, and is a second way back (see the toggles below).
      const fromChatBar = document.createElement('div');
      fromChatBar.className = 'gm-from-chat-bar';
      fromChatBar.setAttribute('role', 'tablist');
      fromChatBar.setAttribute('aria-label', 'Chat or the museum\u2019s details');
      fromChatBar.innerHTML = '<button type="button" id="gmDetailsBackBtn" role="tab" aria-selected="false">Chat</button>'
        + '<button type="button" id="gmDetailsToggleBtn" role="tab" aria-selected="true">Details</button>';
      fromChatBar.hidden = true;
      if (chrome) chrome.appendChild(fromChatBar);
      // The cross stays (17 Nov 2026): the record opened from the chat has the chat's head, the round cross at the left that
      // closes it to the map, as the chat's own cross does (assets/sheet.css, "Details from the chat as the chat").
      const putAway = () => [sheet.querySelector('.sheet-grabber'), sizeBtn].filter(Boolean);
      let chatScrollTop = 0;
      function markFromChat() {
        if (!PHONE()) return;
        viaChat = true;
        placeMove();
        const sc = $('curatorScrollArea');
        chatScrollTop = sc ? sc.scrollTop : 0;
        showPage();
      }
      // What the browser draws over the foot of the page (an iPhone browser's bottom bar, where the page runs under it):
      // the full page stops above it (--gm-under, assets/sheet.css). Not while the keyboard is open or the page is zoomed,
      // when the visible area is smaller for another reason.
      function fitUnder() {
        const vv = window.visualViewport;
        let under = 0;
        if (vv && PHONE() && Math.abs(vv.scale - 1) < 0.01 && !root.classList.contains('kb-open')) {
          under = Math.round(window.innerHeight - (vv.offsetTop + vv.height));
          if (under < 1 || under > window.innerHeight * 0.25) under = 0;
        }
        // Written only when it changes, and never while the record is scrolling: moving the page's foot under a finger or
        // a flick changes the scroller's size, and an iPhone then drops the scroll ("details window still getting stuck on
        // scroll on mobile", 28 Nov 2026). The value waits for the scroll to settle.
        const want = under ? under + 'px' : '';
        if (want === root.style.getPropertyValue('--gm-under')) return;
        if (performance.now() - lastSheetScroll < 300 || sheetTouched) { clearTimeout(underLater); underLater = setTimeout(fitUnder, 320); return; }
        if (want) root.style.setProperty('--gm-under', want); else root.style.removeProperty('--gm-under');
      }
      let lastSheetScroll = -1e9, sheetTouched = false, underLater = 0;
      sheet.addEventListener('scroll', () => { lastSheetScroll = performance.now(); }, { passive: true });
      sheet.addEventListener('touchstart', () => { sheetTouched = true; }, { passive: true });
      ['touchend', 'touchcancel'].forEach((t) => sheet.addEventListener(t, () => { sheetTouched = false; lastSheetScroll = performance.now(); }, { passive: true }));
      if (window.visualViewport) window.visualViewport.addEventListener('resize', fitUnder);
      window.addEventListener('resize', fitUnder);
      function showPage() {
        fitUnder();
        if (!PHONE() || root.classList.contains('gm-from-chat')) return;
        root.classList.add('gm-from-chat');
        fromChatBar.hidden = false;
        $('dossier-sheet-ask-btn')?.setAttribute('aria-pressed', 'true');
        // Inline and !important: the sheet's controls are drawn by rules that are themselves !important (atlas.css).
        putAway().forEach((el) => el.style.setProperty('display', 'none', 'important'));
      }
      function clearFromChat() { viaChat = false; placeMove(); hidePage(); }
      function hidePage() {
        if (!root.classList.contains('gm-from-chat')) return;
        root.classList.remove('gm-from-chat');
        fromChatBar.hidden = true;
        $('dossier-sheet-ask-btn')?.setAttribute('aria-pressed', 'false');
        putAway().forEach((el) => el.style.removeProperty('display'));
      }
      function backToChat() {
        clearFromChat();
        sheet.classList.add('hidden');
        $('tab-dossier')?.classList.remove('is-on');
        if (typeof window.setMobileViewMode === 'function') window.setMobileViewMode('chat');
        $('tab-chat')?.classList.add('is-on');
        // The conversation comes back where it was left, and focus returns to the button that opened the record.
        // The chat is laid out again once it is shown, so the scroll is put back over a few frames.
        const restore = () => { const sc = $('curatorScrollArea'); if (sc) sc.scrollTop = chatScrollTop; };
        requestAnimationFrame(() => requestAnimationFrame(restore));
        setTimeout(() => {
          restore();
          const d = $('phoneChatDetailsBtn');
          if (d && d.offsetParent !== null) { try { d.focus({ preventScroll: true }); } catch (_) { d.focus(); } }
        }, 120);
      }
      window.atlasMarkDetailsFromChat = markFromChat;
      window.atlasDetailsBackToChat = backToChat;
      $('gmDetailsBackBtn')?.addEventListener('click', backToChat);   // the open tab, Details, does nothing
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && root.classList.contains('gm-from-chat') && !sheet.classList.contains('hidden')) { e.preventDefault(); closeBtn?.click(); }
      });
      // Anything else that closes the record (a link to another screen, the map's own controls) ends the mode too.
      // The record is the same full page wherever it is opened from (user, 19 Nov 2026: "make it full sheet mode always
      // covering full screen", "where is chat details button"): opened from the map it takes the chat's Chat and Details
      // tabs, the cross at the left and the whole screen, instead of a half sheet that jumped to full. Chat opens the chat.
      // Since 20 Nov 2026 that page is the sheet's full height only: from the map it opens as the card first (see DETENTS).
      pageLook = (on) => { if (on) showPage(); else if (!viaChat) hidePage(); };
      new MutationObserver(() => { if (sheet.classList.contains('hidden')) clearFromChat(); })
        .observe(sheet, { attributes: true, attributeFilter: ['class'] });
      window.addEventListener('resize', () => { if (!PHONE()) clearFromChat(); });

      // ---- The record's actions as toggles (user, 7 Nov 2026: "make buttons toggles") ----
      // Ask in chat is pressed while the record is open over the chat, and pressing it then goes back to the chat. Money map is
      // pressed while the money layers (the funders and their ties) are on, and pressing it then turns them off; off, it opens
      // the money map as before. The record's own click handlers run only when a button is not pressed: this listener sits on
      // the sheet in the capture phase, so it is reached first.
      const askBtn = $('dossier-sheet-ask-btn'), moneyBtn = $('dossier-sheet-moneymap-btn');
      // A layer box holds several keys (the Funding box is money and ties), so the layers' own API says which box is which.
      const api = () => window.atlasLayersAPI || null;
      const layerBox = (k) => { const a = api(); return a && a.boxes ? a.boxes().find((i) => a.keysOfBox(i).includes(k)) : null; };
      const moneyOn = () => { const a = api(); return !!(a && a.L && a.L.money); };
      function syncToggles() {
        if (!PHONE()) return;
        if (moneyBtn) moneyBtn.setAttribute('aria-pressed', String(moneyOn()));
        if (askBtn) askBtn.setAttribute('aria-pressed', String(root.classList.contains('gm-from-chat')));
      }
      sheet.addEventListener('click', (e) => {
        if (!PHONE()) return;
        const t = e.target.closest('button');
        if (!t || t.getAttribute('aria-pressed') !== 'true') return;
        if (t === askBtn) { e.preventDefault(); e.stopPropagation(); backToChat(); }
        if (t === moneyBtn) {
          e.preventDefault(); e.stopPropagation();
          ['money', 'ties'].forEach((k) => { const b = layerBox(k); if (b && b.checked) { b.checked = false; b.dispatchEvent(new Event('change', { bubbles: true })); } });
          syncToggles();
        }
      }, true);
      document.getElementById('layersPanel')?.addEventListener('change', syncToggles);
      new MutationObserver(syncToggles).observe(sheet, { attributes: true, attributeFilter: ['class'] });
      syncToggles();
    }

    // ---- The record as a maps app's place card (user, 3 Nov 2026) ----
    // Under the name, a rating line: the funding grade as the words "Grade B" in its colour, where a place card has stars.
    // The actions are pills of words, the first one filled. Then tabs (Overview, Funding, Record, Sources) with the
    // open one underlined, and on Overview the visiting facts as rows: address, hours, admission, website. No icons on the
    // pills or the rows, and no Website pill while the website is one of the rows (user, 7 Nov 2026: "delete slop").
    // The record's own blocks are moved into the tabs, never copied, so everything the sheet showed is still in it.
    function buildPlaceCard(sheet, titleBlock, actions) {
      const pane = $('dossier-sheet-verified-pane');
      const name = $('dossier-sheet-name');
      if (!pane || !titleBlock || !name) return;
      // Rating line, between the name and the place.
      const rating = document.createElement('p');
      rating.className = 'gm-rating';
      name.insertAdjacentElement('afterend', rating);

      // Tabs, at the top of the record.
      const TABS = [['overview', 'Overview'], ['funding', 'Funding'], ['record', 'Record'], ['images', 'Images'], ['sources', 'Sources']];
      const tabs = document.createElement('div');
      tabs.className = 'gm-tabs';
      tabs.setAttribute('role', 'tablist');
      tabs.setAttribute('aria-label', 'Museum details');
      TABS.forEach(([key, label]) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('role', 'tab');
        b.id = 'gmTab-' + key;
        b.dataset.tab = key;
        b.setAttribute('aria-controls', 'dossier-sheet-verified-pane');
        b.textContent = label;
        // A tab is read at full height, with the tabs at the top and its first lines under them: the name, the description
        // and the actions scroll away under the tabs, which stay.
        b.addEventListener('click', () => {
          setTab(key);
          if (window.atlasSetSheetDetent && sheet.dataset.detent !== 'full') window.atlasSetSheetDetent('full');
          requestAnimationFrame(() => {
            const top = pane.getBoundingClientRect().top - sheet.getBoundingClientRect().top + sheet.scrollTop;
            const bar = $('sheet-drag-handle');
            sheet.scrollTop = Math.max(0, Math.round(top - (bar ? bar.offsetHeight : 0) - tabs.offsetHeight - 12));
          });
        });
        tabs.appendChild(b);
      });
      tabs.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        const list = [...tabs.querySelectorAll('button:not([hidden])')];
        const i = list.indexOf(document.activeElement);
        if (i < 0) return;
        e.preventDefault();
        const next = list[(i + (e.key === 'ArrowRight' ? 1 : -1) + list.length) % list.length];
        next.focus(); setTab(next.dataset.tab);
      });
      // The tabs are the record's first row, over its name (user, 14 Nov 2026: "put overview funding on top"): they are in
      // sight and in reach before anything is scrolled, and stay there as the record scrolls under them (sticky, atlas.css).
      titleBlock.insertAdjacentElement('beforebegin', tabs);
      pane.setAttribute('role', 'tabpanel');

      // Overview's rows of visiting facts, after the summary.
      const info = document.createElement('ul');
      info.className = 'gm-info';
      info.dataset.tab = 'overview';
      pane.prepend(info);
      // The full record lives in the sheet's tabs (user, 3 Nov 2026: the sheet and the separate Full record page showed the
      // same things twice). recordHtml is the page's own record, the one the Full record page and the desktop's Details show;
      // its sections are sorted into the tabs, and the sheet's shorter blocks that say the same give way to it.
      const full = document.createElement('div');
      full.id = 'gmFull';
      // recordHtml has already taken its own repeats out. The sheet's pass (updateMobileDossier, index.html) runs over the
      // whole pane each time the sheet is written, and on a second write for the same space it read the sheet's hidden
      // Funding block first and then cut the same lines from this copy, the one on screen: Funding showed the grade and
      // nothing under it (19 Nov 2026, Neue Nationalgalerie opened from the chat). data-repeat-ok keeps it out of that pass.
      full.setAttribute('data-repeat-ok', '');
      pane.appendChild(full);
      // How a flagged section is filed (tabOf, below). FLAG_MONEY: its title names money, a funder's trade or a penalty on
      // a funder. FLAG_EVENT: its title names something that happened at the space (a dismissal, a censored work, a theft).
      // FLAG_LEAD and FLAG_FUNDER: its text says who the named party is to the space, a sponsor, donor, trustee or partner.
      // Read against all 1,535 flagged sections on 19 Nov 2026, title by title.
      const FLAG_MONEY = /fund|sponsor|donor|donat|benefactor|supporter|membership|partner|naming rights|money|fortune|endow|bequest|wealth|patron|financ|budget|subsid(?:y|ies|i[sz])|\bgrants?\b|gift|\bbanks?\b|banka\b|banking|bankrupt|fossil|\boil\b|\bgas\b|coal|mining|petrol|energy|tobacco|cigarette|\barms\b|defen[cs]e|gambl|gaming|betting|casino|lotter|opioid|sackler|\bkoch\b|sanction|launder|\btax|debt|receivable|deficit|operating loss|loss in \d|insolven|going concern|cost|spent|spending|\bpaid\b|payment|revenue|income|invest|shareholder|\bowned\b|\bowner|billionaire|oligarch|gulf state|state body|government body|government backing|epstein|philanthrop|trustee|name to know|settlement(?! perf)|\bplea\b|penalt|\bfines?\b|briber|\bbp\b/;
      const FLAG_EVENT = /governance|labou?r|staff|union|strike|layoff|job (?:cuts|losses)|dismiss|ouster|resign|director|curator|leadership|management|censor|punish|pressure|police|arrest|looted|holdings|provenance|restitution|return|antiquit|human remains|dispute|petition|open letter|campaign|cancel|withdr[ae]w|removal|removed|closure|closed|delay|audit|allegation|racism|racist|occupation|sit-in|encampment|vandal|threat|damage|theft|stolen|fire\b|earthquake|\bwar\b|misconduct|abuse|inquiry|criticism|rebrand|deaccession|sale of|missing|expansion|commission|debate|journalist|exhibit|ticket|performance|takeover/;
      const FLAG_LEAD = /\b(?:sponsor\w*|funder\w*|funded|funds|donor\w*|donat\w*|benefactor\w*|patrons?|supporters?|supports|supported|backers?|trustees?|board (?:member|chair|seat)\w*|gift\w*|gave|partners?|maintainer|owned by|owner|parent company)\b/i;
      const FLAG_FUNDER = /\b(?:sponsor\w*|funder\w*|donor\w*|benefactor\w*|(?:corporate|founding|main|lead|major|principal|official) (?:member|partner)\w*)\b/i;
      const PROTEST_MONEY = /sponsor|donor|donat|benefactor|funder|\bfund(?:ing|ed|s)?\b|partnership|corporate ties|naming|patron|\bbanks?\b|fossil|\boil\b|\bgas\b|\bcoal\b|mining|tobacco|\barms\b|weapon|gambl|casino|opioid|sackler|\bkoch\b|invest|trustee|ownership|\bbp\b|money/;
      const PROTEST_SPONSOR = /\b(?:sponsor(?:s|ed|ship|ships|ing)?|donors?|benefactors?|(?:corporate|founding|main|lead|major|principal|official) partners?)\b/i;
      // Flags about a sponsor, a donor, a founder's company or the source of the money whose titles name an event, not the
      // money ("BHP and the 2015 Samarco dam collapse", "Vingroup's 2025 defamation suits", "Petition to drop Hennessy, Soho
      // House and BNP Paribas"), so the word rules below read them as Record. Each was read in full on 20 Nov 2026 (user:
      // "put the remaining sponsor flags under Funding too") and is listed by space id and title, since several titles are
      // as plain as "Protest or boycott" and the same title elsewhere is about something else. A flag that only mentions a
      // funder in passing (the Goldin slide, the Walker's Scaffold, the Haub collection's pictures) is not listed.
      const FLAG_FUNDING_BY_SPACE = new Set([
        "museum-of-norilsk|nornickel's 2020 diesel spill in norilsk",
        "a4-arts-foundation-cape-town|2018 boycott call over the kirsh family's israel ties",
        "art-belarus-gallery-belgazprombank-corporate-collection-minsk|2020 state seizure of the collection and the babaryka case",
        "art-gallery-of-south-australia-adelaide|bhp and the 2015 samarco dam collapse",
        "art-institute-of-chicago-chicago|gaza encampment and arrests, 2024",
        "bangkok-kunsthalle|protest by artn't at the opening show",
        "biennale-of-sydney-sydney|2026 opening night and pwc's withdrawal",
        "cheongju-craft-biennale-cheongju|hyundai motor subsidiary named in a us child labour complaint",
        "dhaka-art-summit-dhaka|reported closeness to the hasina family",
        "fondation-cartier|cartier's gold and the yanomami (2023)",
        "fondation-louis-vuitton-paris|labour exploitation at an lvmh unit",
        "frist-art-museum-nashville|nurses' protests at the frist gala",
        "fundação-sindika-dokolo-luanda|us corruption designation",
        "galleria-nazionale-d-arte-moderna-e-contemporanea|autostrade per l'italia and the morandi bridge",
        "gwangju-biennale-gwangju|park seo-bo art prize dropped after protest (2023)",
        "hamburger-bahnhof-berlin|protest over the flick collection",
        "hasty-pudding-theatricals-cambridge|petitions against the chair",
        "hay-festival-hay-on-wye|baillie gifford suspended under campaign pressure",
        "he-art-museum-foshan|midea factories in the uyghur labour-transfer scheme",
        "heidi-horten-collection|protest: the christie's jewellery sale",
        "ica-london|protests and staff dispute over palestine",
        "imma-dublin|petition to drop hennessy, soho house and bnp paribas",
        "kiasma-museum-of-contemporary-art|protest or boycott (kiasma strike, 2022 to 2023)",
        "kunsthalle-bielefeld-bielefeld|protest over the kaselowsky name",
        "kunsthalle-praha-prague|opening-day protest over artwashing",
        "maat-lisbon|edp leadership case",
        "maxxi|boycott over eni, leonardo and gaza",
        "nam-june-paik-art-center-yongin|hyundai and child labour at a subsidiary",
        "pérez-art-museum-miami-miami|campaigned name, the 2011 renaming",
        "riga-international-biennial-of-contemporary-art-riboca|boycott and campaign against the biennial",
        "science-museum-london|campaigns",
        "the-broad|eli broad's move from the grand avenue committee to a museum site on public land",
        "the-national-museum-of-western-art|protest or boycott",
        "tselinny-center-of-contemporary-culture-almaty|founder's conviction and asset handover",
        "villa-des-arts-de-casablanca-casablanca|al mada transparency",
        "vincom-center-for-contemporary-art-hanoi|vingroup's 2025 defamation suits",
        "vizcaya-museum-and-gardens|ken griffin, protested at another museum",
        "yarat-contemporary-art-space-baku|ties to the aliyev family and state",
        "zabludowicz-collection-london|boycott and protest over the founders' ties to israel"
      ]);
      // "Also reported" is the line the record's watch note becomes when it is printed as a flag, and on the 106 spaces with
      // one it is nearly always about the money: a sponsor, a donor, an owner, a founder's fortune or the funding itself (BP at
      // the British Museum, Getty Oil's endowment, Casinos Austria at the Burgtheater). Each was read on 20 Nov 2026 (user:
      // "put the remaining sponsor flags under Funding too"); it goes under Funding except on these spaces, where it is about a
      // director, a protest over a work, a theft or a contractor. The word rules were no help here: they missed most of the
      // money and caught job-cut protests on the word "supporters".
      const ALSO_REPORTED_IN_RECORD = new Set([
        "art-gallery-of-new-south-wales",
        "field-museum",
        "ges-2-house-of-culture-moscow",
        "grand-people-s-study-house-pyongyang",
        "hungarian-national-museum",
        "mansudae-overseas-project-group-of-companies-mansudae-overseas-projects-pyongyang",
        "museo-nacional-de-colombia",
        "museum-of-cycladic-art",
        "national-gallery-of-ireland",
        "national-museum-of-bosnia-and-herzegovina",
        "new-orleans-museum-of-art-new-orleans",
        "palacio-de-bellas-artes",
        "palacio-libertad-buenos-aires",
        "penn-museum",
        "royal-ontario-museum",
        "state-russian-museum-st-petersburg",
        "sydney-opera-house",
        "trinity-church-bellingshausen",
        "victoria-gallery-samara",
        "victorious-fatherland-liberation-war-museum",
        "victory-museum-central-museum-of-the-great-patriotic-war",
        "whanki-museum-seoul"
      ]);
      let tabSpace = '';
      const tabOf = (el) => {
        if (el.matches('figure')) return 'overview';
        // Titles are typeset too (a no-break space before the last word), so they are read with plain spaces.
        const t = ((el.querySelector('.d-row-title') || {}).textContent || '').replace(/\s+/g, ' ').trim().toLowerCase();
        // The rows were renamed after these tests were written ("Bottom line" to "In short", "Scale and money" to "Size and
        // money"), and both then fell through to Record (19 Nov 2026: 1,880 and 666 spaces). Both names are kept.
        if (/^(overview|what it publishes|bottom line|in short|highlight)\b/.test(t)) return 'overview';
        if (/^(funding|scale and money|size and money)\b/.test(t)) return 'funding';
        // The accounts note is about money; a row that only lists what the space is linked to stays in Record.
        if (/^accounts and links\b/.test(t)) return /accounts:/i.test(el.textContent || '') ? 'funding' : 'record';
        // Address, hours and admission are Overview's own rows (info, above); under Record they were said a second time.
        if (el.classList.contains('d-row-visit')) return 'visit';
        if (/^sources\b/.test(t)) return 'sources';
        // The artists' images of a space (assets/critique-gallery.js) have a tab of their own (user, 14 Nov 2026: "add images
        // tab"). Few spaces have any, and the tab is offered only for those.
        if (/^artists.? images\b/.test(t)) return 'images';
        // A flag about money (fossil fuels, opioids, arms, tobacco and the rest) is about who funds the space; a protest,
        // a case or a personal account is part of its record. A flag goes under Funding only when its title names money or
        // a funder, or, where the title names neither money nor an event, when its text names a sponsor or donor. Before
        // 19 Nov 2026 every flag went there unless its title held one of seven words, so "2024 dispute over a Nan Goldin
        // slide", censorship, governance and labour disputes were all read under Funding (user: "this is funding but the
        // info it's not funding").
        // A protest or boycott over a sponsor, a donor, a trustee or the source of the money is about who funds the space
        // (user, 20 Nov 2026: "put protest over sponsors under Funding"): its title says so ("Protest over BP",
        // "Protests against Koç sponsorship"), or its opening lines name the sponsorship protested, or its text speaks of
        // the sponsorships. A protest over a director, a work or a cancelled show stays in Record. Read against the 170
        // protest and boycott sections in the records: 31 moved to Funding, the rest stay in Record.
        if (el.classList.contains('is-flag') && FLAG_FUNDING_BY_SPACE.has(tabSpace + '|' + t)) return 'funding';
        if (el.classList.contains('is-flag') && t === 'also reported') return ALSO_REPORTED_IN_RECORD.has(tabSpace) ? 'record' : 'funding';
        if (el.classList.contains('is-flag') && /protest|boycott/.test(t)) {
          const body = (el.textContent || '').replace(/\s+/g, ' ').trim().slice(t.length);
          const lead = body.slice(0, 260);
          const denied = (x) => /\b(?:no|not|without)\b[^.]{0,40}\b(?:sponsor|funder|donor)/i.test(x);
          if (PROTEST_MONEY.test(t.replace(/state-funded/g, ''))) return 'funding';
          if (PROTEST_SPONSOR.test(lead) && !denied(lead)) return 'funding';
          if (/\bsponsorships?\b/i.test(body) && !denied(body)) return 'funding';
          return 'record';
        }
        // A title that names a sponsor, funder, donor or corporate partner is about the money, even when it also says
        // "accounts" ("Corporate partner Deutsche Bank and its 2020 penalty over Jeffrey Epstein's accounts", Städel, added
        // on 20 Nov 2026), which the next test reads as someone's personal account.
        if (el.classList.contains('is-flag') && FLAG_FUNDER.test(t)) return 'funding';
        if (el.classList.contains('is-flag') && !/case|account|gossip|talk|report/.test(t)) {
          // "Flagged" is the row that says why the space is flagged, and a space is flagged for who funds or owns it.
          if (t === 'flagged') return 'funding';
          // The West Bank is a place, not a bank.
          const title = t.replace(/west bank/g, '');
          if (FLAG_MONEY.test(title)) return 'funding';
          if (!FLAG_EVENT.test(title)) {
            const body = (el.textContent || '').replace(/\s+/g, ' ').trim().slice(t.length);
            if (FLAG_LEAD.test(body.slice(0, 220)) || FLAG_FUNDER.test(body)) return 'funding';
          }
        }
        return 'record';
      };
      function buildFull(inst) {
        tabSpace = inst.id || '';
        const key = (inst.id || inst.name) + '|' + (window.isGossipModeActive ? 1 : 0) + '|' + (window.dossierVcIndex || 0);
        if (full.dataset.key === key) return full.childElementCount > 0;
        full.dataset.key = key;
        let html = '';
        try {
          html = typeof recordHtml === 'function' ? recordHtml(inst) : '';
          if (html && typeof linkRecordSpaces === 'function') html = linkRecordSpaces(html, inst);
        } catch (_) { html = ''; }
        full.innerHTML = html;
        full.querySelectorAll('.record-head').forEach((e) => e.remove());
        // The same record also sits in the page's Full record copy; its ids are dropped here so none is on the page twice.
        full.querySelectorAll('[id]').forEach((e) => e.removeAttribute('id'));
        const secs = [...full.querySelectorAll('section.d-row, figure.standalone-quote')];
        const conts = new Set();
        secs.forEach((sec) => {
          sec.dataset.tab = tabOf(sec);
          // A section named as its tab is (Overview, Funding, Sources) does not say its name again under the tab.
          const t = ((sec.querySelector('.d-row-title') || {}).textContent || '').trim().toLowerCase();
          if (t && t === sec.dataset.tab) sec.classList.add('gm-same-as-tab');
          for (let p = sec.parentElement; p && p !== full; p = p.parentElement) conts.add(p);
        });
        // Under its own tab a picture is not a 120px thumbnail in a strip: each one is set at the width of the column, from
        // the middle-sized file, with its title and artist under it. It is still the button that opens the gallery.
        const sp = window.CRITIQUE_GALLERY && inst.id ? window.CRITIQUE_GALLERY.spaces[inst.id] : null;
        if (sp) full.querySelectorAll('[data-tab="images"] [data-cg-open]').forEach((btn) => {
          const im = sp.images[+btn.dataset.cgOpen], img = btn.querySelector('img');
          if (!im || !img) return;
          if (im.mid) { img.srcset = im.thumb + ' 480w, ' + im.mid + ' 1000w'; img.sizes = 'calc(100vw - 28px)'; }
          img.width = im.w; img.height = im.h;
          const cap = document.createElement('span');
          cap.className = 'gm-img-cap';
          const title = document.createElement('i');
          title.textContent = im.project || '';
          cap.append(title, im.artist ? ', ' + im.artist : '');
          btn.appendChild(cap);
        });
        // Anything else in the record that is not a section (a card, a note) belongs to Record.
        [full, ...conts].forEach((c) => [...c.children].forEach((ch) => { if (!conts.has(ch) && !ch.dataset.tab) ch.dataset.tab = 'record'; }));
        return full.childElementCount > 0;
      }

      // The description sits under the name and place, before the actions, as a place card's does: it is the first thing read, at
      // every height. At peek it is cut to three lines (atlas.css); higher up it is whole.
      const summaryEl = $('dossier-sheet-summary');
      if (summaryEl) { summaryEl.classList.add('gm-desc'); titleBlock.appendChild(summaryEl); }
      const blockTab = { 'dossier-sheet-visit': 'visit', 'dossier-sheet-funding': 'funding', 'dossier-sheet-record': 'record', 'dossier-sheet-sources': 'sources' };
      let current = 'overview';
      const filled = (el) => !!el && !el.classList.contains('hidden') && el.textContent.trim().length > 0;
      function setTab(key) {
        current = key;
        tabs.querySelectorAll('button').forEach((b) => {
          const on = b.dataset.tab === key;
          b.setAttribute('aria-selected', String(on));
          b.tabIndex = on ? 0 : -1;
        });
        pane.setAttribute('aria-labelledby', 'gmTab-' + key);
        Object.entries(blockTab).forEach(([id, tab]) => { const el = $(id); if (el) el.toggleAttribute('data-gm-off', tab !== key); });
        full.querySelectorAll('[data-tab]').forEach((el) => el.toggleAttribute('data-gm-off', el.dataset.tab !== key));
        info.toggleAttribute('data-gm-off', key !== 'overview');
      }

      const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
      function fill() {
        // The space the sheet is about is the one its name says: the chat writes a space into the sheet without selecting it,
        // and the selected space is then another one (9 Nov 2026: the sheet said MoMA over ARoS's grade and sources). The
        // selected space is the fallback, for a sheet whose name is not a space's (a funder's record).
        const sel = (typeof selectedInstitution !== 'undefined' && selectedInstitution) || null;
        // The name on the sheet is typeset: its last two words are held together with a no-break space, so it is compared
        // with every run of spaces read as one plain space. Compared as written, 1,935 of the 2,091 names matched no space
        // (19 Nov 2026) and a sheet the chat had written took the selected space's record instead of its own.
        const plain = (t) => String(t || '').replace(/[\s\u00a0\u202f\u2009\u2060]+/g, ' ').trim();
        const nameText = plain(name.textContent);
        const all = window.ALL_INSTITUTIONS || (typeof ALL_INSTITUTIONS !== 'undefined' ? ALL_INSTITUTIONS : []);
        const inst = (sel && plain(sel.name) === nameText ? sel : null) || (nameText && all.find((i) => plain(i.name) === nameText)) || sel;
        if (!inst) return;
        // Rating line.
        let g = null;
        try { g = (typeof GRADE !== 'undefined' && inst.grade && GRADE[inst.grade]) || null; } catch (_) { g = null; }
        let status = '';
        try { status = typeof tierName === 'function' ? tierName(inst) : ''; } catch (_) { status = ''; }
        if (g) {
          // The grade as a maps app writes a place's standing ("Open" in green, "Closed" in red): the words
          // "Grade F" in the grade's colour, and nothing after them. No letter in a circle (user, 7 Nov 2026: "Don't do F in
          // circles on mobile. Just say grade F"), and no phrase from the grade's label after a dot ("One flagged funder":
          // user, 9 Nov 2026, "do not add phrases like 1 flagged funder, this is slop"). What the grade means is the i
          // button's panel beside it.
          rating.innerHTML = '<span class="gm-grade-text">'
            + '<span class="gm-grade-word" data-grade="' + esc(g.letter) + '">Grade ' + esc(g.letter) + '</span></span>';
        } else {
          rating.innerHTML = status ? '<span class="gm-grade-text">' + esc(status) + '</span>' : '';
        }
        // The i button on the rating line opens how grades work, this space's grade marked (user, 6 Nov 2026).
        const parts = typeof window.atlasGradeInfoParts === 'function' && rating.innerHTML ? window.atlasGradeInfoParts(inst) : null;
        const oldPanel = rating.nextElementSibling && rating.nextElementSibling.classList.contains('grade-info') ? rating.nextElementSibling : null;
        if (oldPanel) oldPanel.remove();
        if (parts) { rating.insertAdjacentHTML('beforeend', parts.btn); rating.insertAdjacentHTML('afterend', parts.panel); }
        rating.hidden = !rating.innerHTML;
        // Visiting rows.
        let web = '';
        try { web = typeof getValidWebUrl === 'function' ? getValidWebUrl(inst) : (inst.website || ''); } catch (_) { web = inst.website || ''; }
        // The address row is the street address only: without one it would say the place line again (and "Windhoek, Namibia,
        // Namibia", since the location already names the country). And when the record's overview opens with the street itself
        // ("Natural history museum at 200 Central Park West in Theodore Roosevelt Park ..."), the row would say it twice over.
        const street = String(inst.address || '').split(',')[0].trim();
        const overview = (((inst.details || {}).overview) || []).slice(0, 2).join(' ');
        const place = street.length > 4 && overview.includes(street) ? '' : (inst.address || '');
        const rows = [
          ['place', place],
          ['hours', inst.opening_hours],
          ['ticket', inst.admission_fee || inst.admission_policy],
          ['web', web ? '<a href="' + esc(web) + '" target="_blank" rel="noopener noreferrer">' + esc(web.replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '')) + '</a>' : '', true],
        ].filter((r) => r[1]);
        const rowsHtml = rows.map(([k, v, html]) => '<li><span>' + (html ? v : esc(v)) + '</span></li>').join('');
        // The website is one of the rows, so the Website pill would say it twice.
        const webBtn = $('dossier-sheet-link-web');
        if (webBtn) webBtn.toggleAttribute('data-gm-off', !!web);
        // Only when it differs (against what was last written: the browser serializes it back differently), since writing
        // the rows is a change in the pane, which this function is listening to.
        if (info.dataset.src !== rowsHtml) { info.dataset.src = rowsHtml; info.innerHTML = rowsHtml; }
        // The visit block's facts are Overview's rows now.
        const visit = $('dossier-sheet-visit');
        if (visit && !visit.hasAttribute('data-gm-dup')) visit.setAttribute('data-gm-dup', '');
        // The full record in the tabs; when it is there, the sheet's own shorter blocks would say the same again, so they go.
        const hasFull = PHONE() && buildFull(inst);
        ['dossier-sheet-funding', 'dossier-sheet-record', 'dossier-sheet-sources'].forEach((id) => {
          const el = $(id); if (el && el.hasAttribute('data-gm-dup') !== hasFull) el.toggleAttribute('data-gm-dup', hasFull);
        });
        // A tab is offered only when something can be read under it: an element tagged for it with words or a picture in it. The
        // reviews list is tagged Record and is empty until a place has approved reviews, so a record with nothing else under
        // Record offered an empty tab (user, 9 Nov 2026, Hamhung Grand Theatre: "Slop"). When reviews arrive the pane changes
        // and the tabs are filled again, so the tab appears then.
        const inFull = (t) => [...full.querySelectorAll('[data-tab="' + t + '"]')].some((el) => el.textContent.trim().length > 0 || el.querySelector('img, svg, figure, video'));
        // A tab with nothing in it is not offered; the open one falls back to Overview.
        const has = hasFull
          ? { overview: true, funding: inFull('funding'), record: inFull('record'), images: inFull('images'), sources: inFull('sources') }
          : { overview: true, funding: filled($('dossier-sheet-funding')), record: filled($('dossier-sheet-record')), sources: filled($('dossier-sheet-sources')) };
        tabs.querySelectorAll('button').forEach((b) => { b.hidden = !has[b.dataset.tab]; });
        tabs.hidden = Object.values(has).filter(Boolean).length < 2;
        setTab(has[current] ? current : 'overview');
      }
      let queued = false;
      const refill = () => { if (queued) return; queued = true; requestAnimationFrame(() => { queued = false; fill(); }); };
      // A new space opens on Overview.
      new MutationObserver(() => { current = 'overview'; refill(); }).observe(name, { childList: true, characterData: true, subtree: true });
      new MutationObserver(refill).observe(pane, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
      // Gossip mode changes what the record says, so the tabs are filled again.
      const gb = $('mobileGossipBtn');
      if (gb) new MutationObserver(refill).observe(gb, { attributes: true, attributeFilter: ['aria-pressed'] });
      window.atlasRefillSheet = () => { full.dataset.key = ''; refill(); };
      fill();
    }

    // ---- The map's gestures and buttons, as a maps app's (user, 3 Nov 2026) ----
    // The globe already turns with one finger (with momentum), zooms with two about the point between them, and zooms in
    // on a double click. On a phone this adds: a double tap zooms in where it lands (phones do not all send a double
    // click), a tap with two fingers zooms out, panning the map lowers a half-open record to its peek so the map is free,
    // and a location button flies to where the visitor is and marks it with a dot. The globe's own functions do the
    // work (flyTo, the zoom keys, project); none of them is changed.
    (function mapGestures() {
      const canvas = $('globeCanvas');
      if (!canvas) return;
      const g = (name) => { try { return (0, eval)(name); } catch (_) { return undefined; } };

      // Double tap: zoom in where the second tap lands. A browser that also sends its own double click after it is not
      // let through, or the globe would zoom twice.
      let lastTap = null, synthAt = 0, t1 = null;
      canvas.addEventListener('touchstart', (e) => {
        if (!PHONE()) return;
        if (e.touches.length === 1) t1 = { x: e.touches[0].clientX, y: e.touches[0].clientY, t: Date.now() };
        else t1 = null;
      }, { passive: true });
      canvas.addEventListener('touchend', (e) => {
        if (!PHONE() || !t1 || e.touches.length) return;
        const p = e.changedTouches[0], now = Date.now();
        const tap = Math.hypot(p.clientX - t1.x, p.clientY - t1.y) < 10 && now - t1.t < 250;
        t1 = null;
        if (!tap) { lastTap = null; return; }
        if (lastTap && now - lastTap.t < 320 && Math.hypot(p.clientX - lastTap.x, p.clientY - lastTap.y) < 40) {
          lastTap = null; synthAt = now;
          canvas.dispatchEvent(new MouseEvent('dblclick', { clientX: p.clientX, clientY: p.clientY, bubbles: true, cancelable: true }));
        } else {
          lastTap = { x: p.clientX, y: p.clientY, t: now };
        }
      }, { passive: true });
      canvas.addEventListener('dblclick', (e) => {
        if (e.isTrusted && Date.now() - synthAt < 600) { e.stopImmediatePropagation(); e.preventDefault(); }
      }, true);

      // Two-finger tap: zoom out a step, the same step as the minus key.
      let two = null;
      canvas.addEventListener('touchstart', (e) => {
        if (!PHONE()) return;
        if (e.touches.length === 2) {
          const [a, b] = e.touches;
          two = { t: Date.now(), d: Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), mx: (a.clientX + b.clientX) / 2, my: (a.clientY + b.clientY) / 2, moved: false };
        } else if (e.touches.length > 2) two = null;
      }, { passive: true });
      canvas.addEventListener('touchmove', (e) => {
        if (!two || e.touches.length !== 2) return;
        const [a, b] = e.touches;
        const d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
        if (Math.abs(d - two.d) > 12 || Math.hypot((a.clientX + b.clientX) / 2 - two.mx, (a.clientY + b.clientY) / 2 - two.my) > 12) two.moved = true;
      }, { passive: true });
      canvas.addEventListener('touchend', (e) => {
        if (!two || e.touches.length) return;
        const quick = Date.now() - two.t < 300 && !two.moved;
        two = null;
        if (quick) window.dispatchEvent(new KeyboardEvent('keydown', { key: '-', bubbles: true }));
      }, { passive: true });

      // Panning the map with a record half open lowers it to its peek, so the map is free to look at.
      let pan = null;
      canvas.addEventListener('pointerdown', (e) => { pan = PHONE() ? { x: e.clientX, y: e.clientY } : null; });
      window.addEventListener('pointermove', (e) => {
        if (!pan || Math.hypot(e.clientX - pan.x, e.clientY - pan.y) < 12) return;
        pan = null;
        if (sheet && !sheet.classList.contains('hidden') && sheet.dataset.detent === 'half' && window.atlasSetSheetDetent) window.atlasSetSheetDetent('peek');
      });
      window.addEventListener('pointerup', () => { pan = null; });

      // Your location: a round button at the bottom right, over the chips. The first tap asks the browser for the
      // position and flies there at the zoom a city gets; the place is marked with a dot in a ring, which follows the
      // globe as it turns and is hidden on its far side and on the street map.
      if (!('geolocation' in navigator)) return;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.id = 'gmLocateBtn';
      btn.setAttribute('aria-label', 'Show my location');
      btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="6.5"/><circle cx="12" cy="12" r="2.2" fill="currentColor"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3"/></svg>';
      const note = document.createElement('p');
      note.id = 'gmLocateNote';
      note.setAttribute('role', 'status');
      note.setAttribute('aria-live', 'polite');
      const viewport = $('globeViewport') || document.body;
      viewport.appendChild(btn);
      viewport.appendChild(note);
      const dot = document.createElement('span');
      dot.id = 'gmHereDot';
      dot.setAttribute('aria-hidden', 'true');
      viewport.appendChild(dot);

      let here = null, noteTimer = 0;
      const say = (t) => { note.textContent = t; note.classList.toggle('is-on', !!t); clearTimeout(noteTimer); if (t) noteTimer = setTimeout(() => say(''), 4000); };
      const nearestCity = (lat, lon) => {
        const list = g('ALL_CITIES_REGISTRY') || [];
        let best = null, bd = Infinity;
        const R = Math.PI / 180;
        list.forEach((c) => {
          if (typeof c.lat !== 'number' || typeof c.lon !== 'number') return;
          const d = Math.acos(Math.min(1, Math.sin(lat * R) * Math.sin(c.lat * R) + Math.cos(lat * R) * Math.cos(c.lat * R) * Math.cos((lon - c.lon) * R)));
          if (d < bd) { bd = d; best = c; }
        });
        return best ? { city: best, km: Math.round(bd * 6371) } : null;
      };
      btn.addEventListener('click', () => {
        btn.setAttribute('aria-busy', 'true');
        say('Finding where you are…');
        navigator.geolocation.getCurrentPosition((pos) => {
          btn.removeAttribute('aria-busy');
          btn.classList.add('is-on');
          here = { lat: pos.coords.latitude, lon: pos.coords.longitude };
          window.atlasHere = here;
          document.dispatchEvent(new CustomEvent('atlas:here'));
          const flyTo = g('flyTo'), cityR = g('getCityTargetRadius');
          const near = nearestCity(here.lat, here.lon);
          let r = null;
          try { r = near && typeof cityR === 'function' ? cityR(near.city.name) : null; } catch (_) { r = null; }
          if (typeof flyTo === 'function') flyTo(here.lon, here.lat, r);
          say(near ? 'You are here. The nearest city on the atlas is ' + near.city.name + (near.km > 5 ? ', ' + near.km + ' km away.' : '.') : 'You are here.');
        }, (err) => {
          btn.removeAttribute('aria-busy');
          say(err && err.code === 1 ? 'Location is turned off for this site. Allow it in the browser to use this.' : 'Your location could not be found.');
        }, { enableHighAccuracy: false, timeout: 12000, maximumAge: 300000 });
      });

      // The dot follows the globe.
      (function follow() {
        requestAnimationFrame(follow);
        // Nothing to follow while a phone's full-screen record covers the map (22 Nov 2026, see renderFrame in index.html).
        if (root.classList.contains('gm-from-chat')) return;
        if (!here) { dot.classList.remove('is-on'); return; }
        const project = g('project'), r = g('currentRadius'), w = g('width'), h = g('height');
        if (typeof project !== 'function' || g('isCityStreetViewActive')) { dot.classList.remove('is-on'); return; }
        // The map's own projection (window.__project): the globe's centre sits under the atlas's name, not at half the canvas.
        const p = window.__project ? window.__project(here.lon, here.lat) : project(here.lon, here.lat, r, w / 2, h / 2);
        const rect = canvas.getBoundingClientRect(), vr = viewport.getBoundingClientRect();
        dot.classList.toggle('is-on', !!p.front);
        if (p.front) dot.style.transform = 'translate(' + (rect.left - vr.left + p.x) + 'px,' + (rect.top - vr.top + p.y) + 'px)';
      })();
    })();

    // ---- Top story, alerts and the minute-by-minute check (user, 3 Nov 2026) ----
    // "Add the top story UI features like last reports on culture spaces", "add alerts about a scandal or protest at the museum
    // at the moment", "gossip mode needs super recent info, updated up to the minute", "make sure the info is not made up".
    //
    // Nothing here is written: every item is a record's own dated gossip item (gossip_data.gossip, under notes/gossip-criteria.md)
    // or dated case note, and one is shown only if it can be traced: a headline, a date, at least one web address, and for gossip
    // who says it, where, and the day the editor last opened its addresses. tools/build_live_feed.py writes the same items, with
    // the same test, to assets/live.json on every deploy; this page checks assets/live-stamp.json every minute while it is open
    // and, when the stamp changes, loads the new items without a reload. So the page is as current as the records, never ahead
    // of them: a report reaches it once the editor has checked it and it is deployed.
    //
    // The rules of notes/gossip-criteria.md hold: outside Gossip mode only what is confirmed or resolved, and documented cases;
    // in Gossip mode talk and denials too, each labelled, with the reply. Every card says what kind of source it rests on, and
    // says outright when that source is user-generated (anonymous posts, reviews).
    (function topStory() {
      const g = (name) => { try { return (0, eval)(name); } catch (_) { return undefined; } };
      const bar = $('mobileStickyInputBar');
      if (!bar) return;
      const esc = (t) => String(t == null ? '' : t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
      const gossipOn = () => !!window.isGossipModeActive;
      const store = { get(k) { try { return localStorage.getItem(k); } catch (_) { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (_) {} } };
      // Plain words, not research terms (user, 13 Nov 2026: "doesn't need to act like research, use plain language").
      const STATUS = { confirmed: 'Confirmed', resolved: 'Settled', talk: 'Rumour', denied: 'Denied', stale: 'Old rumour', documented: 'Documented', user: 'Not checked' };
      const KIND = { dispute: 'Dispute', report: 'Report', departure: 'Departure', money: 'Money', allegation: 'Allegation', leak: 'Leak', rumour: 'Rumour', case: 'Case', account: 'Post' };
      // What the item rests on, said outright. The two user-generated kinds say so.
      const SOURCE = {
        press: ['Press', false], court_or_regulator: ['Court', false], union: ['Union', false],
        open_letter: ['Open letter', false], campaign: ['Campaign', false], social_named: ['Social media', false],
        social_anonymous: ['Anonymous post', true], review_platform: ['Review site', true], case: ['Case file', false],
        // Not every item is the press: posts by staff and visitors, and leaked documents, are on the record too.
        user_post: ['Staff or visitor post', true], leak: ['Leak', false],
      };
      const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
      const parse = (w) => { const m = /^(\d{4})-(\d{2})(?:-(\d{2}))?/.exec(String(w || '')); return m ? { d: new Date(Date.UTC(+m[1], +m[2] - 1, m[3] ? +m[3] : 1)), day: !!m[3] } : null; };
      const dateText = (w) => { const p = parse(w); if (!p) return ''; const d = p.d; return (p.day ? d.getUTCDate() + ' ' : '') + MONTHS[d.getUTCMonth()] + ' ' + d.getUTCFullYear(); };
      const ago = (w) => {
        const p = parse(w); if (!p) return '';
        const days = Math.floor((Date.now() - p.d.getTime()) / 864e5);
        if (!p.day || days > 60) return dateText(w);
        if (days <= 0) return 'today';
        if (days === 1) return 'yesterday';
        if (days < 14) return days + ' days ago';
        return Math.round(days / 7) + ' weeks ago';
      };
      const since = (t) => { const s = Math.round((Date.now() - t) / 1000); return s < 10 ? 'just now' : s < 60 ? s + ' s ago' : Math.round(s / 60) + ' min ago'; };
      const http = (u) => typeof u === 'string' && /^https?:\/\//.test(u.trim());

      // The items, from the records the page loaded, or from assets/live.json once a newer one has been deployed.
      let live = null;
      const recordOf = (() => { let map = null; return (id) => { if (!map) { map = new Map(); (g('ALL_INSTITUTIONS') || []).forEach((i) => { map.set(i.id || i.name, i); map.set(i.name, i); }); } return map.get(id); }; })();
      // An item's retelling in the voice of Gossip mode (told, tools/tell_gossip.py), from the feed file or else the record.
      const toldOf = (inst, id) => { const it = (((inst || {}).gossip_data || {}).gossip || []).find((q) => q && q.id === id); return (it && it.told) || ''; };
      function allItems() {
        const out = [];
        if (live) {
          live.items.forEach((x) => {
            const inst = recordOf(x.inst) || { id: x.inst, name: x.name, city: x.city, country: x.country, lat: x.lat, lon: x.lon };
            out.push({ key: x.type + ':' + (x.id || x.headline) + (x.type === 'leak' || x.type === 'account' ? ':' + x.inst + ':' + String(x.said).length : ''), inst, type: x.type, when: x.when, head: x.headline, said: x.said, told: x.type === 'gossip' ? (x.told || toldOf(inst, x.id)) : '', where: x.where, who: x.type === 'case' ? 'case' : x.who_says, urls: (x.urls || []).filter(http), status: x.status, kind: x.kind, reply: x.response, outcome: x.outcome, checked: x.checked, role: x.role || '', dated: x.dated || '' });
          });
        } else {
          (g('ALL_INSTITUTIONS') || []).forEach((inst) => {
            ((inst.gossip_data || {}).gossip || []).forEach((it) => {
              const urls = (it && it.urls || []).filter(http);
              // The same test as tools/build_live_feed.py: nothing without a date, an address, a named source and a check date.
              if (!it || !it.headline || !parse(it.when) || !urls.length || !it.who_says || !it.where || !/^\d{4}-\d{2}-\d{2}$/.test(it.retrieved_on || '')) return;
              out.push({ key: 'gossip:' + (it.id || it.headline), inst, type: 'gossip', when: it.when, head: it.headline, said: it.said, told: it.told || '', where: it.where, who: it.who_says, urls, status: it.status || 'talk', kind: it.kind || 'report', reply: it.response || '', outcome: it.outcome || '', checked: it.retrieved_on });
            });
            // Staff and visitor posts, read as the record reads them (accountView), with the date from the post's own fields.
            ((inst.gossip_data || {}).accounts || []).forEach((a) => {
              const urls = (a && a.sources || []).map((u) => (typeof u === 'string' ? u : u && u.url)).filter(http);
              const F = {}; (a && a.fields || []).forEach((f) => { F[f[0]] = f[1]; });
              const part = (v, k) => String(v || '').split(/\s*·\s*/)[k] || '';
              const date = F['Original post date'] || (F['Subreddit / post date'] ? part(F['Subreddit / post date'], 1) : '') || part(F['Posted · self-described role'], 0) || part(F['Posting date and claimed role'], 0);
              let v = null; try { v = typeof accountView === 'function' ? accountView(a, inst) : null; } catch (_) { v = null; }
              if (!v || !v.summary || !/^\d{4}-\d{2}(-\d{2})?$/.test(date) || !urls.length) return;
              const first = (v.summary.match(/^.+?[.!?](?=\s|$)/) || [v.summary])[0];
              const head = first.length > 160 ? first.slice(0, 157).replace(/\s+\S*$/, '') + '…' : first;
              const [where, role] = v.title.split(' · ');
              out.push({ key: 'account:' + (a.id || head) + ':' + (inst.id || inst.name) + ':' + v.summary.length, inst, type: 'account', when: date, head, said: v.summary, where: where.replace(/ review$/, ''), who: 'user_post', urls, status: 'user', kind: 'account', reply: '', outcome: '', checked: '', role: role || '' });
            });
            // Leaked documents on the record.
            (inst.wikileaks_records || []).forEach((w) => {
              const urls = (w && w.sources || []).filter(http);
              const months = String(w && w.date || '').match(/\d{4}-\d{2}/g);
              if (!w || !months || !w.what_shows || !urls.length) return;
              out.push({ key: 'leak:' + (w.doc_id || '') + ':' + (inst.id || inst.name) + ':' + w.what_shows.length, inst, type: 'leak', when: months[months.length - 1], head: w.doc_id || 'Leaked document', said: w.what_shows, where: 'WikiLeaks', who: 'leak', urls, status: 'documented', kind: 'leak', reply: '', outcome: '', checked: '', dated: String(w.date) });
            });
            (inst.case_notes || []).forEach((c, i) => {
              const urls = (c && c.sources || []).map((u) => (typeof u === 'string' ? u : u && u.url)).filter(http);
              if (!c || !c.title || !/^\d{4}-\d{2}-\d{2}$/.test(c.meta || '') || !urls.length) return;
              out.push({ key: 'case:C-' + (inst.id || inst.name) + '-' + i, inst, type: 'case', when: c.meta, head: c.title, said: c.text, where: '', who: 'case', urls, status: 'documented', kind: 'case', reply: '', outcome: '', checked: '' });
            });
          });
        }
        out.forEach((x) => { if (x.type === 'case' && !x.where) { try { x.where = new URL(x.urls[0]).hostname.replace(/^www\./, ''); } catch (_) { x.where = ''; } } });
        out.sort((a, b) => String(b.when).localeCompare(String(a.when)));
        return out;
      }
      // What the visitor may see in the current mode.
      // Posts by staff and visitors are on the record outside Gossip mode too (its Personal accounts), always marked as user posts.
      const shown = (x) => gossipOn() || x.status === 'confirmed' || x.status === 'resolved' || x.status === 'documented' || x.status === 'user';
      function items() { return allItems().filter(shown); }

      // ---- Added by readers (user, 6 Dec 2026: "How to invite users to work on content, think of Wikipedia") ----
      // People add what they know once they see that others do, so the newest notes readers sent, and the editor let
      // through, have a section of their own in Latest. They come from the report service (GET /api/reviews/recent,
      // server/app.js), which lists approved reviews only, each under the id of its record. They are readers' own words
      // and the section says so. Nothing is drawn while there are none, when the service is off, or when it is an older
      // one without the list. The list is asked for when the page opens and again when Latest is opened, at most once a
      // minute.
      const NOTE_CUT = 320;
      let readerNotes = [], readerAsked = 0;
      // A long note is cut at the end of a sentence, or else of a word; the record holds the whole of it.
      const noteLead = (t) => {
        const s = String(t || '').replace(/\s+/g, ' ').trim();
        if (s.length <= NOTE_CUT) return s;
        const head = s.slice(0, NOTE_CUT), stop = Math.max(head.lastIndexOf('. '), head.lastIndexOf('? '), head.lastIndexOf('! '));
        return stop > NOTE_CUT / 2 ? head.slice(0, stop + 1) + ' …' : head.replace(/\s+\S*$/, '') + '…';
      };
      function readReaderNotes(rows) {
        return (Array.isArray(rows) ? rows : []).map((r) => {
          const inst = r && recordOf(r.placeId);
          const p = r && parse(r.createdAt);
          const text = r && typeof r.content === 'string' ? r.content.trim() : '';
          if (!inst || !inst.id || !text) return null;
          return { id: String(r.id || ''), inst, text, by: String(r.authorLabel || '').trim() || 'Whistleblower', when: p ? String(r.createdAt).slice(0, 10) : '' };
        }).filter(Boolean).slice(0, 20);
      }
      async function loadReaderNotes() {
        const base = String(window.ATLAS_REPORT_API_URL || '').replace(/\/+$/, '');
        if (!base || Date.now() - readerAsked < 60000) return;
        readerAsked = Date.now();
        try {
          const r = await fetch(base + '/api/reviews/recent', { cache: 'no-store' });
          if (!r.ok) return;
          const next = readReaderNotes(await r.json());
          const same = next.length === readerNotes.length && next.every((n, i) => n.id === readerNotes[i].id && n.text === readerNotes[i].text);
          readerNotes = next;
          if (!same && !feed.hidden) { const sc = feed.scrollTop; render(); feed.scrollTop = sc; }
        } catch (_) {}
      }

      // Alerts: a scandal or protest at a space now. Reported in the last 60 days, not resolved or stale, and about a protest,
      // strike, boycott, dispute, allegation, leak, dismissal or the like by its kind or its own words. Outside Gossip mode only
      // confirmed ones. The rule is shown on the page with the alerts.
      const ALERT_DAYS = 60;
      const TOPIC = /protest|strike|boycott|walk-?out|picket|petition|open letter|occupation|sit-in|demonstrat|lawsuit|sued|tribunal|resign|dismiss|fired|sacked|censor|cancel|scandal|harass|layoff|redundanc|union/i;
      function isAlert(x) {
        const p = parse(x.when);
        if (!p || Date.now() - p.d.getTime() > ALERT_DAYS * 864e5) return false;
        if (x.status === 'resolved' || x.status === 'stale') return false;
        // A user post or an old document does not raise an alert outside Gossip mode, and a document never does.
        if (x.type === 'leak' || (x.status === 'user' && !gossipOn())) return false;
        return ['dispute', 'allegation', 'leak'].includes(x.kind) || TOPIC.test(x.head + ' ' + (x.said || ''));
      }
      const placeOf = (inst) => [inst.city, inst.country].filter(Boolean).join(', ');
      const shareUrl = (inst) => location.origin + location.pathname + '?inst=' + encodeURIComponent(inst.id || inst.name);

      // The strip on the map.
      const strip = document.createElement('button');
      strip.type = 'button';
      strip.id = 'gmStoryStrip';
      bar.appendChild(strip);
      // On desktop the same strip, feed, toast and alert marks serve the wide window (user, 4 Nov 2026: "add notifications same
      // as on mobile on desktop"). The strip and the toast float over the globe there, so they move into its viewport; the feed
      // opens as a panel at the left of the globe. The look is in assets/atlas.css, "DESKTOP: TOP STORY AND ALERTS".
      const placeStrip = () => {
        const home = PHONE() ? bar : ($('globeViewport') || document.body);
        if (strip.parentNode !== home) home.appendChild(strip);
        const th = PHONE() ? document.body : home; if (toast.parentNode !== th) th.appendChild(toast);
      };
      function paintStrip(list, alerts) {
        const top = alerts[0] || list.find((x) => x.status !== 'stale');
        strip.hidden = !top;
        if (!top) return;
        strip.classList.toggle('is-alert', !!alerts.length);
        // An alert now is the top story (user, 4 Nov 2026: "make alert to be a top story"): the strip keeps its name, takes the
        // alert's colour and headline, and says the report is an alert, and how many more there are.
        // The panel is called Latest (user, 12 Nov 2026, picked from a list of names; Recent news since 11 Nov 2026), and so is
        // the strip that opens it.
        const label = 'Latest';
        const more = alerts.length > 1 ? ', ' + (alerts.length - 1) + ' more' : '';
        // No "Alert" word on the strip either (user, 5 Nov 2026): the meta line is the space, when, and how many more.
        const meta = top.inst.name + ', ' + ago(top.when) + more;
        // No badge: the strip is its headline and meta line only (user, 5 Nov 2026: "delete icon"); its aria-label still says "Latest".
        strip.innerHTML = '<span class="gm-strip-head">' + esc(top.head) + '</span><span class="gm-strip-meta">' + esc(meta) + '</span>';
        strip.setAttribute('aria-label', label + (alerts.length ? ', an alert now' : '') + ': ' + top.head + '. ' + top.inst.name + ', ' + ago(top.when) + more + '. Open the latest reports');
      }

      // The feed.
      const feed = document.createElement('section');
      feed.id = 'gmFeed';
      feed.hidden = true;
      // Not modal (user, 5 Nov 2026: "make this notification UI work like google map"): the feed is a maps app's results
      // panel, so the map stays in sight and in use beside it or above it, and focus is not held inside it.
      feed.setAttribute('role', 'region');
      feed.setAttribute('aria-labelledby', 'gmFeedTitle');
      document.body.appendChild(feed);
      // On desktop the panel has a tab on its right edge, as the maps app's side panel does, that folds it away to the left
      // and brings it back. It sits outside the feed, since the feed scrolls and would clip it.
      const tab = document.createElement('button');
      tab.type = 'button';
      tab.id = 'gmFeedTab';
      tab.hidden = true;
      tab.setAttribute('aria-controls', 'gmFeed');
      tab.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 6l-6 6 6 6"/></svg>';
      document.body.appendChild(tab);
      const toast = document.createElement('div');
      toast.id = 'gmToast';
      toast.setAttribute('role', 'status');
      toast.setAttribute('aria-live', 'polite');
      document.body.appendChild(toast);
      placeStrip();
      // The notice is set as typography, not as a line of text (user, 5 Nov 2026: "design mobile notifications as detailed
      // typography"). A plain message (Alerts on, blocked) is one line of Serrif. A report or an alert is four lines, each in its
      // own voice: a kicker in tracked capitals over a hairline (what kind of notice, with how long ago hung on the right in
      // tabular figures), the name of the space large and tight in Jokker, the headline in Serrif Light, and a meta line of
      // status, source and place. The look is in assets/atlas.css, "NOTIFICATIONS AS TYPOGRAPHY". It stays up longer the more
      // there is to read: 6s, plus a quarter second a word past the first twelve, to 12s.
      let toastTimer = 0, toastClear = 0;
      const nb = (t) => esc(t).replace(/ (\S+)$/, '\u00a0$1');
      const dot = ', ';   // parts are set off by commas, not middle dots (user, 15 Nov 2026)
      const noteHtml = (n) => '<p class="gm-toast-kick"><span class="gm-toast-mark" data-tone="' + esc(n.tone || 'report') + '" aria-hidden="true"></span>'
        + '<span class="gm-toast-label">' + n.label.map(esc).join(dot) + '</span>'
        + (n.when ? '<span class="gm-toast-when">' + esc(n.when) + '</span>' : '') + '</p>'
        + '<p class="gm-toast-name">' + nb(n.name) + '</p>'
        + (n.head ? '<p class="gm-toast-head">' + nb(n.head) + '</p>' : '')
        + (n.meta && n.meta.length ? '<p class="gm-toast-meta">' + n.meta.map((m, i, a) => '<span>' + esc(m) + (i < a.length - 1 ? ',' : '') + '</span>').join(' ') + '</p>' : '');
      const say = (t) => {
        clearTimeout(toastTimer); clearTimeout(toastClear);
        if (!t) { toast.classList.remove('is-on'); toastClear = setTimeout(() => { toast.innerHTML = ''; }, 250); return; }
        const rich = typeof t === 'object';
        toast.classList.toggle('is-rich', rich);
        toast.dataset.tone = rich ? (t.tone || 'report') : '';
        toast.innerHTML = rich ? noteHtml(t) : '<p class="gm-toast-text">' + nb(t) + '</p>';
        toast.classList.add('is-on');
        const words = toast.textContent.trim().split(/\s+/).length;
        toastTimer = setTimeout(() => say(''), Math.min(12000, 6000 + Math.max(0, words - 12) * 250));
      };
      // One report or alert as a notice. The meta line names the status first, so talk is never read as a finding.
      const note = (x, alert) => ({
        tone: alert ? 'alert' : (x.status === 'talk' || x.status === 'user' ? 'talk' : 'report'),
        label: ['New report', KIND[x.kind] || ''].filter(Boolean),
        when: ago(x.when),
        name: x.inst.name,
        head: x.head,
        meta: [STATUS[x.status], (SOURCE[x.who] || [''])[0], x.where, placeOf(x.inst)].filter(Boolean),
      });
      let lastFocus = null;


      // A post's headline is its own first sentence, so its text below starts after it and does not say it twice.
      const saidRest = (x) => {
        const said = String(x.said || ''), head = String(x.head || '').replace(/…$/, '');
        if (x.type === 'account' && head && said.startsWith(head)) return said.slice(head.length).replace(/^[\s.;,]+/, '');
        return said;
      };
      const monthsText = (t) => String(t || '').replace(/\d{4}-\d{2}(?:-\d{2})?/g, (m) => dateText(m));
      let list = [];
      // The feed is set as an info block (user, 5 Nov 2026: "layout needs to be similar to
      // this and use serif font, delete slop like icons, greyed out text etc, badges"). A 4px ink rule and a large plain title;
      // each part of a report under a small uppercase label with a 1px rule beneath it; the headline and the words in Serrif;
      // the facts as key and value lines, the key hung in a column. No icons, no pills, no status colours, no grey type: the
      // status is a line in the facts, said in words. Ink and paper only. The look is "TOP STORY: INFO BLOCK" in atlas.css.
      const row = (k, v) => v ? '<div class="ts-row"><dt>' + esc(k) + '</dt><dd>' + v + '</dd></div>' : '';
      function card(x, poster, alert) {
        const i = list.indexOf(x);
        const n = x.urls.length;
        const src = SOURCE[x.who] || [x.urls[0] ? String(x.urls[0]).replace(/^https?:\/\/(www\.)?/, '').split('/')[0] : '', false];
        // A reply printed in full is its own part; only its absence is a line in the facts.
        const hasReply = x.type === 'gossip' && x.reply && !/^no reply/i.test(x.reply);
        // Each fact is said once (user, 4 Nov 2026: "remove all repetition"). A leak's own dating (months) is kept when it says
        // more than the day.
        // Four short lines (user, 13 Nov 2026: "Outcome and details is a slop", then "use plain language and do not be overly
        // descriptive"): status, date, place, source. The source's name is its link; a user post says "(unverified)" and no more.
        const day = dateText(x.when);
        const leakDated = x.type === 'leak' && x.dated ? monthsText(x.dated) : '';
        // In Gossip mode a gossip report is told in the mode's voice where it has a retelling (user, 21 Nov 2026: "it just not
        // changing content to gossip", then "Retell in gossip voice"); otherwise the record's own words.
        const said = gossipOn() && x.told ? x.told : saidRest(x);
        const place = x.inst.city && x.inst.city === x.inst.country ? x.inst.city : placeOf(x.inst);
        const link = (u, t) => '<a href="' + esc(u) + '" target="_blank" rel="noopener noreferrer">' + t + '</a>';
        const sourceName = esc(x.where || src[0]) + (x.role ? ', ' + esc(x.role) : '');
        const source = (n ? link(x.urls[0], sourceName) : sourceName)
          + x.urls.slice(1).map((u, k) => ', ' + link(u, String(k + 2))).join('');
        const facts = '<dl class="ts-rows">'
          + row('Status', esc(STATUS[x.status] || ''))
          + row('Date', esc(day || ago(x.when)))
          + (leakDated && leakDated !== day ? row('Document', esc(leakDated)) : '')
          + row('Place', esc(place))
          + row(n > 1 ? 'Sources' : 'Source', source + (src[1] ? ' (unverified)' : ''))
          + '</dl>';
        // An outcome that only says nothing is known, or what the sources did not say, is left out rather than filled.
        const outcome = /^(not yet known|no outcome found|unknown|none|pending|n\/a)\.?$|not (yet )?(known|reported|verified|confirmed)|sources read|no .{0,40} found/i.test(String(x.outcome || '').trim()) ? '' : x.outcome;
        // Each article opens with a title, the space's name on a stone band (user, 11 Nov 2026: "add titles to top story
        // articles and color background to the titles"). The name is the way from a report to its place on the map, so the
        // Space line in the facts is gone and the name is not said twice.
        return '<article class="gm-story ts-story' + (poster ? ' is-top' : '') + (alert ? ' is-alert' : '') + '" data-i="' + i + '" data-key="' + esc(x.key) + '" data-type="' + esc(x.type) + '">'
          + '<p class="ts-name"><button type="button" class="gm-open ts-space" data-i="' + i + '">' + esc(x.inst.name) + '</button></p>'
          // The label is the kind alone: no "Alert" word and no middle dot (user, 15 Nov 2026).
          + '<p class="ts-label">' + esc(KIND[x.kind] || 'Report') + '</p>'
          + '<h3 class="ts-headline">' + esc(x.head) + '</h3>'
          + (said ? '<p class="ts-prose">' + esc(said) + '</p>' : '')
          + (hasReply ? '<p class="ts-label">Reply</p><p class="ts-prose">' + esc(x.reply) + '</p>' : '')
          + (outcome ? '<p class="ts-label">Outcome</p><p class="ts-prose">' + esc(outcome) + '</p>' : '')
          + facts
          + '<button type="button" class="gm-share ts-share' + (poster ? ' is-main' : '') + '" data-i="' + i + '">Share</button></article>';
      }

      // A reader's note as a card of the feed: the space's name opens its record, where the whole note and its files are.
      // The facts say who it is from (the name the reader chose, or Whistleblower) and when it was sent.
      function noteCard(n) {
        const place = n.inst.city && n.inst.city === n.inst.country ? n.inst.city : placeOf(n.inst);
        return '<article class="gm-story ts-story ts-reader">'
          + '<p class="ts-name"><button type="button" class="gm-open ts-space" data-place="' + esc(n.inst.id) + '">' + esc(n.inst.name) + '</button></p>'
          + '<p class="ts-label">Note</p>'
          + '<p class="ts-prose">' + esc(noteLead(n.text)) + '</p>'
          + '<dl class="ts-rows">' + row('From', esc(n.by)) + row('Date', esc(dateText(n.when))) + row('Place', esc(place)) + '</dl>'
          + '</article>';
      }
      function readerSection() {
        if (!readerNotes.length) return '';
        return '<section class="ts-sec ts-readers"><h2 class="ts-sec-title"><span>Added by readers</span></h2>'
          + '<p class="ts-prose ts-note">Readers’ own words, read by the editor first. Not checked.</p>'
          + readerNotes.map(noteCard).join('')
          + '<button type="button" class="ts-share ts-add">Share information</button></section>';
      }

      // Checking for new reports.
      let checkedAt = 0, checkFailed = false, baseline = null, liveDigest = null;
      const notifyOn = () => store.get('atlas-alerts') === 'on' && 'Notification' in window && Notification.permission === 'granted';
      function render() {
        list = items();
        const alerts = list.filter(isAlert);
        const seen = new Set();
        const take = (arr) => arr.filter((x) => !seen.has(x) && seen.add(x));
        const here = window.atlasHere;
        const R = Math.PI / 180;
        const km = (i) => (here && typeof i.lat === 'number' && typeof i.lon === 'number') ? 6371 * Math.acos(Math.min(1, Math.sin(here.lat * R) * Math.sin(i.lat * R) + Math.cos(here.lat * R) * Math.cos(i.lat * R) * Math.cos((here.lon - i.lon) * R))) : Infinity;
        // The top story is the first alert now when there is one, else the newest report; the other alerts follow it.
        const fresh = list.filter((x) => x.status !== 'stale');
        const top = take(alerts.length ? alerts.slice(0, 1) : fresh.slice(0, 1))[0];
        const topIsAlert = !!(top && alerts.includes(top));
        const alertList = take(alerts);
        const near = here ? take(list.filter((x) => km(x.inst) < 400)) : [];
        // Reports and documented cases first; posts by staff and visitors and leaked documents in sections of their own, so
        // the press is not drowned out by visitor comments and every kind of source is told apart at a glance.
        const world = take(list.filter((x) => x.type === 'gossip' || x.type === 'case')).slice(0, 30);
        const posts = take(list.filter((x) => x.type === 'account')).slice(0, 15);
        const docs = take(list.filter((x) => x.type === 'leak')).slice(0, 10);
        // A section is a plain title on a 4px ink rule with its count beside it, the reports under it.
        const sec = (title, meta, arr, alert, note) => arr.length ? '<section class="ts-sec"><h2 class="ts-sec-title"><span>' + title + '</span>' + (meta ? '<span class="ts-sec-meta">' + meta + '</span>' : '') + '</h2>'
          + (note ? '<p class="ts-prose ts-note">' + note + '</p>' : '') + arr.map((x) => card(x, false, alert)).join('') + '</section>' : '';
        const bellOn = store.get('atlas-alerts') === 'on';
        // What the feed holds, and the rule for an alert, are said once, at the foot, in the same ink as the rest.
        const about = (gossipOn()
            ? 'Gossip mode is on, so rumours and denials are shown too.'
            : 'Confirmed news only. Turn on Gossip mode to see rumours.');
        const alertRule = 'Alerts are protests, strikes, disputes and allegations from the last ' + ALERT_DAYS + ' days that are still open.';
        // The close is the record's big thin cross, two 1.1px lines on a paper square with no circle (user, 7 Nov 2026: "make proper
        // cross like big one with no outline"). It sits before the head in a sticky holder of no height, so the head scrolls away with
        // the reports and the cross alone stays at the top right (user, 7 Nov 2026: "keep cross on scroll").
        feed.innerHTML = '<div class="ts">'
          + '<div class="ts-pin"><button type="button" class="gm-feed-close ts-btn ts-x" aria-label="Close the reports"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.1" aria-hidden="true"><line x1="21" y1="3" x2="3" y2="21"></line><line x1="3" y1="3" x2="21" y2="21"></line></svg></button></div>'
          + '<header class="gm-feed-head ts-bar"><button type="button" class="ts-grab" aria-label="' + grabLabel() + '"></button><h2 id="gmFeedTitle" class="ts-title">Latest</h2>'
          + ('Notification' in window ? '<button type="button" class="gm-bell ts-btn" aria-pressed="' + bellOn + '">' + (bellOn ? 'Alerts on' : 'Alert me') + '</button>' : '')
          + '</header>'
          + (top ? card(top, true, topIsAlert) : '')
          + sec(topIsAlert ? 'More stories' : 'Alerts now', '', alertList, true)
          // What readers added comes before the long lists, where it is seen (user, 6 Dec 2026).
          + readerSection()
          + sec('Near you', near.length + (near.length === 1 ? ' report' : ' reports'), near, false)
          // No count beside Latest (user, 7 Nov 2026: "delete 1 in the past 30 days").
          // Worldwide in every case now that the panel itself is called Latest (12 Nov 2026); it was Latest after alerts or Near you.
          + sec('Worldwide', '', world, false)
          + sec('From staff and visitors', 'User posts', posts, false, 'From review sites and Reddit. Not checked.')
          + sec('Leaks', '', docs, false)
          + '<section class="ts-sec"><h2 class="ts-sec-title"><span>About</span></h2>'
          + (!list.length ? '<p class="ts-prose ts-note">No news yet.</p>' : '')
          + '<p class="ts-prose ts-note">' + about + '</p>'
          + (alertList.length || topIsAlert ? '<p class="ts-prose ts-note">' + alertRule + '</p>' : '')
          + '</section></div>';
      }
      // The line that said when the reports were last checked and the newest date on record is gone (user, 7 Nov 2026:
      // "delete this text Checked for new reports 41 s ago · newest on record 28 Oct 2026"); the check itself still runs.

      // Map marks for the alerts: a ring at each space with an alert now, which opens the alert.
      const marks = new Map();
      const viewport = $('globeViewport') || document.body;
      const canvas = $('globeCanvas');
      // Pixel alerts (user, 1 Dec 2026: "design these circles as pixelated things ... can be always different"): each alert
      // is its own mirrored 5 by 5 glyph in black, set in a one-cell outline of the mark colour, on a 7 by 7 grid. The glyph
      // is drawn from a seed taken from the alert's space, so each alert keeps its own glyph and no two look alike. Only the
      // alerts are pixelated; the spaces' dots stay dots (user, 1 Dec 2026: "i meant just for news alerts").
      function pixelGlyph(name) {
        let h = 2166136261;
        for (let i = 0; i < name.length; i++) { h ^= name.charCodeAt(i); h = Math.imul(h, 16777619); }
        const rnd = () => { h = (h + 0x6D2B79F5) | 0; let t = Math.imul(h ^ (h >>> 15), 1 | h); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
        // One piece: every cell reaches every other through its sides, so the glyph reads as one figure and not as crumbs.
        const onePiece = (g, n) => {
          const start = g.flat().indexOf(true); if (start < 0) return false;
          const seen = new Set([start]), todo = [start];
          while (todo.length) {
            const i = todo.pop(), r = Math.floor(i / 5), c = i % 5;
            [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]].forEach(([rr, cc]) => {
              const j = rr * 5 + cc;
              if (rr >= 0 && rr < 5 && cc >= 0 && cc < 5 && g[rr][cc] && !seen.has(j)) { seen.add(j); todo.push(j); }
            });
          }
          return seen.size === n;
        };
        let g = null;
        for (let tries = 0; tries < 60; tries++) {
          const t = [];
          let n = 0;
          for (let r = 0; r < 5; r++) {
            const half = [rnd() < 0.62, rnd() < 0.62, rnd() < 0.62];
            const row = [half[0], half[1], half[2], half[1], half[0]];
            row.forEach(v => { if (v) n++; });
            t.push(row);
          }
          if (n >= 14 && n <= 21 && onePiece(t, n)) { g = t; break; }
        }
        return g || [0, 1, 2, 3, 4].map(() => [true, true, true, true, true]);
      }
      function alertGlyph(k) {
        const g = pixelGlyph('alert|' + k);
        const on = (r, c) => r >= 1 && r <= 5 && c >= 1 && c <= 5 && g[r - 1][c - 1];
        let ink = '', rim = '';
        for (let r = 0; r < 7; r++) for (let c = 0; c < 7; c++) {
          if (on(r, c)) { ink += `M${c} ${r}h1v1h-1z`; continue; }
          let near = false;
          for (let dr = -1; dr <= 1 && !near; dr++) for (let dc = -1; dc <= 1; dc++) if (on(r + dr, c + dc)) { near = true; break; }
          if (near) rim += `M${c} ${r}h1v1h-1z`;
        }
        return `<svg class="gm-alert-px" viewBox="0 0 7 7" width="28" height="28" aria-hidden="true" focusable="false" shape-rendering="crispEdges"><path class="gm-alert-rim" d="${rim}"/><path class="gm-alert-ink" d="${ink}"/></svg>`;
      }
      function paintMarks(alerts) {
        const want = new Map();
        alerts.forEach((x) => { const k = x.inst.id || x.inst.name; if (!want.has(k) && typeof x.inst.lat === 'number') want.set(k, x); });
        marks.forEach((el, k) => { if (!want.has(k)) { el.remove(); marks.delete(k); } });
        want.forEach((x, k) => {
          let el = marks.get(k);
          if (!el) {
            el = document.createElement('button');
            el.type = 'button';
            el.className = 'gm-alert-mark';
            el.innerHTML = '<span aria-hidden="true">!</span>' + alertGlyph(k);
            el.addEventListener('click', () => open(el.dataset.key));
            viewport.appendChild(el);
            marks.set(k, el);
          }
          el.dataset.key = x.key;
          el._x = x;
          el.setAttribute('aria-label', 'Alert at ' + x.inst.name + ': ' + x.head);
        });
      }
      (function follow() {
        requestAnimationFrame(follow);
        // Not while a phone's full-screen record covers the map (22 Nov 2026): each ring's place was written again on
        // every frame, which restyled the page under a record that was being scrolled.
        if (!marks.size || (PHONE() && root.classList.contains('gm-from-chat'))) return;
        const project = g('project'), r = g('currentRadius'), w = g('width'), h = g('height');
        const ok = (PHONE() ? root.classList.contains('gm-map') : root.classList.contains('gmd')) && typeof project === 'function' && !g('isCityStreetViewActive') && canvas;
        const rect = ok ? canvas.getBoundingClientRect() : null, vr = ok ? viewport.getBoundingClientRect() : null;
        // A filter on the map (assets/layers.js) hides the ring of a museum it does not keep, as it hides the museum's dot
        // (user, 28 Nov 2026: "show only independent"). The alert stays in the Latest list.
        const keep = ok && typeof window.atlasLayerKeep === 'function' ? window.atlasLayerKeep() : null;
        marks.forEach((el) => {
          const x = el._x;
          // The map's own projection (window.__project, index.html): since the globe was centred under the atlas's name
          // (globeCY), half the canvas's height put each ring about 40px above its space (user, 20 Nov 2026: "fix overlap").
          const p = ok ? (window.__project ? window.__project(x.inst.lon, x.inst.lat) : project(x.inst.lon, x.inst.lat, r, w / 2, h / 2)) : null;
          const on = !!(p && p.front) && (!keep || keep(x.inst));
          el.classList.toggle('is-on', on);
          el.tabIndex = on ? 0 : -1;
          if (on) el.style.transform = 'translate(' + (rect.left - vr.left + p.x) + 'px,' + (rect.top - vr.top + p.y) + 'px)';
        });
      })();

      function refresh() {
        render();
        const alerts = list.filter(isAlert);
        paintStrip(list, alerts);
        paintMarks(alerts);
        // The reports are also listed in the desktop sheet's index column (assets/desktop-maps.js): it reads them from here.
        window.atlasReports = list.map((x) => ({ key: x.key, head: x.head, space: x.inst && x.inst.name, inst: x.inst, when: ago(x.when), alert: isAlert(x) }));
        document.dispatchEvent(new CustomEvent('atlas:reports'));
        return alerts;
      }
      // New alerts since the visitor last looked: said on the page, and as a notification if they asked for one. The first
      // run only remembers what is there, so opening the page never sets off a burst of old alerts.
      function announce(alerts, quiet) {
        let seenKeys = [];
        try { seenKeys = JSON.parse(store.get('atlas-alerts-seen') || '[]'); } catch (_) { seenKeys = []; }
        const fresh = alerts.filter((x) => !seenKeys.includes(x.key));
        store.set('atlas-alerts-seen', JSON.stringify(alerts.map((x) => x.key).concat(seenKeys).slice(0, 300)));
        if (quiet || !fresh.length) return;
        const x = fresh[0];
        say(note(x, true));
        // The system notification cannot be styled, so its text carries the same order: the space as the title, then the
        // kicker, the headline, and status, source and place, each on its own line.
        if (notifyOn()) {
          const n = note(x, true);
          try { new Notification(n.name, { body: n.label.join(', ') + ', ' + n.when + '\n' + n.head + '\n' + n.meta.join(', '), tag: x.key }); } catch (_) {}
        }
      }

      async function check() {
        if (document.visibilityState === 'hidden') return;
        try {
          const r = await fetch('assets/live-stamp.json?t=' + Date.now(), { cache: 'no-store' });
          if (!r.ok) throw new Error(String(r.status));
          const s = await r.json();
          checkedAt = Date.now(); checkFailed = false;
          // The first stamp is the one the page loaded with; only a later one means new reports.
          if (baseline === null) { baseline = s.digest; liveDigest = s.digest; }
          else if (s.digest !== liveDigest) {
            const lr = await fetch('assets/live.json?t=' + Date.now(), { cache: 'no-store' });
            if (lr.ok) {
              const data = await lr.json();
              if (data && Array.isArray(data.items)) {
                const before = new Set(allItems().map((x) => x.key));
                live = data; liveDigest = s.digest;
                const alerts = refresh();
                const added = items().filter((x) => !before.has(x.key));
                if (added.length === 1) say(note(added[0], false));
                else if (added.length) {
                  const names = [...new Set(added.map((y) => y.inst.name))];
                  const shown = names.slice(0, 2).join(', ') + (names.length > 2 ? ' and ' + (names.length - 2) + ' more' : '');
                  say({ tone: 'report', label: ['New reports'], when: 'now', name: added.length + ' new reports', head: shown, meta: ['On the record', 'Open Latest to read them'] });
                }
                announce(alerts, false);
                if (!feed.hidden) { const sc = feed.scrollTop; render(); feed.scrollTop = sc; }
                return;
              }
            }
          }
        } catch (_) { checkFailed = true; }
      }
      setInterval(check, 60000);
      document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') check(); });

      // ---- The feed as a maps app's results panel (user, 5 Nov 2026: "make this notification UI work like google map") ----
      // On a phone it is a bottom sheet with three heights, as the maps app's list is: peek (the title and the top story's
      // headline, with the map in sight above), half, and full, where the reports scroll. It follows the finger and snaps to
      // the nearest height, a flick goes one further, and a pull down from peek closes it; the grabber, tapped, steps up a
      // height and from full goes back to peek. Tapping a report puts the list away and opens that space's record on the map;
      // when the record is closed the list comes back where it was, as the maps app's Back to results does. On desktop it is
      // the side panel: the full height of the map at its left edge, folded away and back by the tab on its edge.
      const DETENTS = ['peek', 'half', 'full'];
      let detent = 'peek', collapsed = false, parked = null;
      const safe = (() => {
        const v = {};
        return (side) => {
          if (v[side] != null) return v[side];
          const probe = document.createElement('div');
          probe.style.cssText = 'position:fixed;left:0;top:0;width:1px;height:env(safe-area-inset-' + side + ',0px);visibility:hidden;pointer-events:none';
          document.body.appendChild(probe); v[side] = probe.offsetHeight || 0; probe.remove();
          return v[side];
        };
      })();
      // Full stops 4px under the row of top buttons, as the chat does (user, 17 Nov 2026: "Make the reports feed look like this
      // too"); with the row away it is the phone's own top, as before.
      const room = () => {
        const row = $('gmTopBtns');
        if (row && row.offsetHeight) return Math.round(window.innerHeight - row.getBoundingClientRect().bottom - 4);
        return window.innerHeight - safe('top') - 8;
      };
      function grabLabel() {
        return detent === 'full' ? 'Shrink the reports to the top story' : detent === 'half' ? 'Expand the reports to full screen' : 'Expand the reports';
      }
      function heightOf(d) {
        const h = room();
        if (d === 'full') return h;
        if (d === 'half') return Math.round(h * 0.55);
        // Peek ends under the top story's headline, so its alert and its words are read with the map still in sight; never
        // more than 70% of the screen and never less than the head alone.
        const fr = feed.getBoundingClientRect();
        const head = feed.querySelector('.is-top .ts-headline') || feed.querySelector('.ts-bar');
        const end = head ? head.getBoundingClientRect().bottom - fr.top + feed.scrollTop + 24 + safe('bottom') : 0;
        return Math.max(160, Math.min(Math.round(end) || 160, Math.round(h * 0.7), Math.round(h * 0.55) - 1));
      }
      function setDetent(d, animate) {
        if (!PHONE()) return;
        detent = d;
        feed.dataset.detent = d;
        feed.classList.toggle('gm-still', animate === false);
        if (animate === false) requestAnimationFrame(() => requestAnimationFrame(() => feed.classList.remove('gm-still')));
        feed.style.setProperty('--ts-h', heightOf(d) + 'px');
        if (d !== 'full') feed.scrollTop = 0;
        const g = feed.querySelector('.ts-grab');
        if (g) { g.setAttribute('aria-label', grabLabel()); g.setAttribute('aria-expanded', String(d === 'full')); }
      }
      function setCollapsed(c) {
        collapsed = !!c && !PHONE();
        root.classList.toggle('ts-collapsed', collapsed);
        feed.inert = collapsed;
        tab.setAttribute('aria-expanded', String(!collapsed));
        tab.setAttribute('aria-label', collapsed ? 'Show the reports panel' : 'Hide the reports panel');
      }
      function layout(animate) {
        tab.hidden = feed.hidden || PHONE();
        if (feed.hidden) return;
        if (PHONE()) { setCollapsed(false); setDetent(detent, animate); }
        else { feed.style.removeProperty('--ts-h'); delete feed.dataset.detent; }
      }

      function open(focusKey) {
        lastFocus = document.activeElement;
        parked = null;
        render();
        feed.hidden = false;
        root.classList.add('gm-feed-open');
        setCollapsed(false);
        feed.scrollTop = 0;
        check();
        loadReaderNotes();
        const target = focusKey && feed.querySelector('.gm-story[data-key="' + (window.CSS && CSS.escape ? CSS.escape(focusKey) : focusKey) + '"]');
        // From an alert mark the sheet opens full at that alert; from the strip it opens at peek, on the top story.
        detent = target ? 'full' : 'peek';
        layout(false);
        // The headline is plain text now, so the report itself takes the focus.
        if (target) { target.scrollIntoView({ block: 'start' }); target.classList.add('is-focus'); target.tabIndex = -1; target.focus({ preventScroll: true }); }
        else { const c = feed.querySelector('.gm-feed-close'); if (c) c.focus({ preventScroll: true }); }
      }
      function close(refocus) {
        parked = null;
        if (feed.hidden) return;
        feed.hidden = true;
        root.classList.remove('gm-feed-open');
        setCollapsed(false);
        layout();
        if (refocus !== false && lastFocus && lastFocus.focus) lastFocus.focus();
      }
      // Put the list away while a space's record is up, and bring it back, at the same height and place, when it closes.
      function park() {
        parked = { detent, top: feed.scrollTop };
        feed.hidden = true;
        root.classList.remove('gm-feed-open');
        layout();
      }
      const dossier = $('dossier-bottom-sheet');
      if (dossier) {
        let was = dossier.classList.contains('hidden');
        new MutationObserver(() => {
          const now = dossier.classList.contains('hidden');
          if (now && !was && parked && PHONE()) {
            const p = parked; parked = null;
            feed.hidden = false;
            root.classList.add('gm-feed-open');
            detent = p.detent;
            layout(false);
            feed.scrollTop = p.top;
          }
          was = now;
        }).observe(dossier, { attributes: true, attributeFilter: ['class'] });
      }
      window.atlasOpenTopStory = open;
      strip.addEventListener('click', () => open());
      tab.addEventListener('click', () => {
        setCollapsed(!collapsed);
        if (!collapsed) { const c = feed.querySelector('.gm-feed-close'); if (c) c.focus({ preventScroll: true }); }
      });
      window.addEventListener('resize', () => { layout(false); });
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (!feed.hidden && detent === 'peek') layout(false); });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && !feed.hidden && feed.contains(document.activeElement)) { e.preventDefault(); e.stopPropagation(); close(); }
      }, true);
      // Below full the sheet does not scroll, so a key that moves focus to a report under its edge raises it to full first.
      feed.addEventListener('focusin', (e) => {
        if (!PHONE() || detent === 'full' || e.target.closest('.ts-bar')) return;
        if (e.target.getBoundingClientRect().bottom > feed.getBoundingClientRect().bottom) setDetent('full');
      });
      feed.addEventListener('click', async (e) => {
        if (e.target.closest('.gm-feed-close')) { close(); return; }
        if (e.target.closest('.ts-grab')) { setDetent(sheetStep(sheetStops(DETENTS, heightOf), detent)); return; }
        const bell = e.target.closest('.gm-bell');
        if (bell) {
          if (store.get('atlas-alerts') === 'on') { store.set('atlas-alerts', 'off'); }
          else {
            let perm = Notification.permission;
            if (perm === 'default') { try { perm = await Notification.requestPermission(); } catch (_) { perm = 'denied'; } }
            if (perm === 'granted') { store.set('atlas-alerts', 'on'); say('Alerts on. You will be told of a new alert while the atlas is open.'); }
            else say('Notifications are blocked for this site. Allow them in the browser to get alerts.');
          }
          const on = store.get('atlas-alerts') === 'on';
          bell.setAttribute('aria-pressed', String(on));
          bell.lastChild.textContent = on ? 'Alerts on' : 'Alert me';
          return;
        }
        const sh = e.target.closest('.gm-share');
        if (sh) {
          const x = list[+sh.dataset.i]; if (!x) return;
          const url = shareUrl(x.inst), title = x.head;
          if (navigator.share) navigator.share({ title, text: x.inst.name + ': ' + title, url }).catch(() => {});
          else if (navigator.clipboard) navigator.clipboard.writeText(url).then(() => { sh.lastChild.textContent = 'Link copied'; setTimeout(() => { sh.lastChild.textContent = 'Share'; }, 2000); }).catch(() => {});
          return;
        }
        // Share information under the readers' notes: the feed steps aside and the chat asks for the note.
        if (e.target.closest('.ts-add')) {
          close(false);
          if (typeof window.toggleChatShare === 'function') window.toggleChatShare();
          return;
        }
        // Only the space's name, the article's title, opens the space (user, 5 Nov 2026: "Headline stops being a link").
        const go = e.target.closest('.gm-open');
        if (!go) return;
        // A reader's note names its record by id; a report is found by its place in the list.
        const noteOf = go.dataset.place ? recordOf(go.dataset.place) : null;
        const x = noteOf ? { inst: noteOf } : list[+go.dataset.i]; if (!x) return;
        const hasRecord = typeof window.selectInstitution === 'function' && !!recordOf(x.inst.id || x.inst.name);
        // As in the maps app: on a phone the list steps aside for the space's record (or drops to peek when there is no
        // record, so the map shows the place). On desktop the panel closes, so the space's record and the map have the room
        // (user, 5 Nov 2026: "close panel on desktop too when opening museum").
        if (PHONE()) { if (hasRecord) park(); else setDetent('peek'); }
        else close(false);
        if (hasRecord) window.selectInstitution(x.inst, false);
        const fly = g('flyTo');
        if (typeof fly === 'function' && typeof x.inst.lon === 'number') fly(x.inst.lon, x.inst.lat);
      });
      // Dragging the sheet (phone). Below full the whole sheet follows the finger; at full the reports scroll, and only a
      // pull down from their top, or a drag on the grabber, moves the sheet.
      // As on the record sheet, a drag may start on a headline, a space's name or Share as well (12 Nov 2026); a tap stays a tap.
      let x0 = 0, y0 = null, h0 = 0, dragging = false;
      const speed = dragSpeed();
      // A finger and a mouse share the three steps below (mouseDrag, at the top of this file).
      const dragStart = (x, y, t, target) => {
        if (!PHONE()) { y0 = null; return false; }
        if (target.closest('input, textarea, select, [contenteditable="true"]')) { y0 = null; return false; }
        x0 = x; y0 = y; h0 = feed.offsetHeight; dragging = false; speed.start(y0, t);
        return true;
      };
      feed.addEventListener('touchstart', (e) => {
        if (e.touches.length !== 1) { y0 = null; return; }
        dragStart(e.touches[0].clientX, e.touches[0].clientY, e.timeStamp, e.target);
      }, { passive: true });
      // True once the sheet is following. At full a mouse moves it from its top bar only: on the reports it selects words.
      const dragMove = (x, y, t, target, mouse) => {
        if (y0 === null) return false;
        const d = y - y0;
        if (!dragging) {
          if (Math.abs(d) < 6) { if (Math.abs(x - x0) >= 6) y0 = null; return false; }
          if (Math.abs(x - x0) > Math.abs(d)) { y0 = null; return false; }
          if (detent === 'full' && !target.closest(mouse ? '.ts-bar' : '.ts-grab') && (mouse || d < 0 || feed.scrollTop > 0)) { y0 = null; return false; }
          dragging = true;
          feed.classList.add('gm-still');
        }
        speed.move(y, t);
        feed.style.setProperty('--ts-h', Math.max(64, Math.min(room(), h0 - d)) + 'px');
        return true;
      };
      feed.addEventListener('touchmove', (e) => {
        if (dragMove(e.touches[0].clientX, e.touches[0].clientY, e.timeStamp, e.target, false) && e.cancelable) e.preventDefault();
      }, { passive: false });
      const dragEnd = (t) => {
        if (y0 === null) return;
        y0 = null;
        if (!dragging) return;
        dragging = false;
        feed.classList.remove('gm-still');
        const to = sheetLanding(sheetStops(DETENTS, heightOf), feed.offsetHeight, speed.end(t), detent);
        if (to === null) { close(false); return; }
        setDetent(to);
      };
      const touchEnd = (e) => dragEnd(e.timeStamp);
      feed.addEventListener('touchend', touchEnd, { passive: true });
      feed.addEventListener('touchcancel', touchEnd, { passive: true });
      mouseDrag(feed, { start: dragStart, move: dragMove, end: dragEnd });
      // The wheel: below full the reports do not scroll, so a scroll down over them opens the next height (16 Dec 2026).
      let wheelSum = 0, wheelAt = 0;
      feed.addEventListener('wheel', (e) => {
        if (!PHONE() || feed.hidden || detent === 'full' || dragging) return;
        if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
        if (e.timeStamp - wheelAt > 300) wheelSum = 0;
        wheelAt = e.timeStamp;
        wheelSum += e.deltaMode === 1 ? e.deltaY * 16 : e.deltaY;
        if (wheelSum > 24) { wheelSum = 0; setDetent('full'); }
      }, { passive: true });

      // Gossip mode and a known location change what is shown.
      const gb = $('mobileGossipBtn');
      if (gb) new MutationObserver(() => { refresh(); }).observe(gb, { attributes: true, attributeFilter: ['aria-pressed'] });
      document.addEventListener('atlas:here', () => { if (!feed.hidden) render(); });
      // Crossing between the phone and desktop layouts closes the feed, since it is a sheet on one and a panel on the other.
      let wasPhone = PHONE();
      window.addEventListener('resize', () => { if (PHONE() !== wasPhone) { wasPhone = PHONE(); close(false); placeStrip(); } });
      // A click on the map no longer closes the feed (user, 5 Nov 2026: "work like google map"): the panel stays beside the
      // map while it is panned and zoomed, and is folded away by its tab or closed by Close.
      window.atlasAlerts = () => list.filter(isAlert);
      announce(refresh(), true);
      check();
      loadReaderNotes();

      // The bottom stack's height, for the buttons that sit over it.
      if (window.ResizeObserver) new ResizeObserver(() => root.style.setProperty('--gm-stack-h', bar.offsetHeight + 'px')).observe(bar);
    })();

    // ---- Suggested questions from where the visitor is (user, 3 Nov 2026: "make prompt suggestions hooked to location") ----
    // The chips over the search box ask about the place in view: the visitor's own city once the location button has found
    // them, otherwise the city the map is looking at when zoomed in, otherwise the city picked on the map. Each question is one
    // the chat answers from the records (who funds a named space, the flagged spaces in a city, the oil and gas money there,
    // and in Gossip mode what is being said). A space with an alert now gets its own chip. Zoomed out, the general chips return.
    (function locationChips() {
      const box = $('mobileSuggestChips');
      const input = $('chat-input');
      const send = $('mobileStickySendBtn');
      if (!box || !input || !send) return;
      const g = (name) => { try { return (0, eval)(name); } catch (_) { return undefined; } };
      const original = [...box.children];
      let shownFor = '';
      const R = Math.PI / 180;
      const dist = (a, b) => 6371 * Math.acos(Math.min(1, Math.sin(a.lat * R) * Math.sin(b.lat * R) + Math.cos(a.lat * R) * Math.cos(b.lat * R) * Math.cos((a.lon - b.lon) * R)));
      function nearestCity(pt, maxKm) {
        let best = null, bd = Infinity;
        (g('ALL_CITIES_REGISTRY') || []).forEach((c) => { if (typeof c.lat !== 'number') return; const d = dist(pt, c); if (d < bd) { bd = d; best = c; } });
        return best && bd <= maxKm ? { city: best, km: bd } : null;
      }
      function placeNow() {
        const here = window.atlasHere;
        if (here) { const n = nearestCity(here, 250); if (n) return { city: n.city, why: 'near you' }; }
        const r = g('currentRadius'), base = g('baseRadius');
        if (typeof r === 'number' && typeof base === 'number' && r > base * 2.2) {
          const n = nearestCity({ lat: g('rotLat'), lon: g('rotLon') }, 300);
          if (n) return { city: n.city, why: 'on the map' };
        }
        const sel = g('selectedCityFilter');
        if (sel && sel !== 'all') { const c = (g('ALL_CITIES_REGISTRY') || []).find((x) => x.name === sel); if (c) return { city: c, why: 'on the map' }; }
        return null;
      }
      const ask = (q) => { input.value = q; input.dispatchEvent(new Event('input', { bubbles: true })); send.click(); };
      function chip(label, q, cls) {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'curator-suggest-chip gm-loc-chip' + (cls ? ' ' + cls : '');
        b.textContent = label;
        if (q) { b.dataset.query = q; b.addEventListener('click', () => ask(q)); }
        return b;
      }
      function paint() {
        const p = placeNow();
        const gossip = !!window.isGossipModeActive;
        const key = p ? p.city.name + '|' + p.why + '|' + gossip : 'none|' + gossip;
        if (key === shownFor) return;
        shownFor = key;
        if (!p) { box.replaceChildren(...original); box.setAttribute('aria-label', 'Suggested questions'); return; }
        const C = p.city.name;
        const spaces = (g('ALL_INSTITUTIONS') || []).filter((i) => i.city === C);
        const big = spaces.slice().sort((a, b) => ({ L: 3, M: 2, S: 1 }[b.size] || 0) - ({ L: 3, M: 2, S: 1 }[a.size] || 0) || ((b.gossip_data ? 1 : 0) - (a.gossip_data ? 1 : 0)))[0];
        const alerts = (typeof window.atlasAlerts === 'function' ? window.atlasAlerts() : []).filter((x) => x.inst.city === C);
        const label = chip(C + (p.why === 'near you' ? ', near you' : ''), '', 'gm-loc-label');
        // The place chip looked like a button and did nothing; now it takes the map to the place.
        label.setAttribute('aria-label', 'Show ' + C + ' on the map');
        label.addEventListener('click', () => { const f = g('filterByCity'); if (typeof f === 'function') f(C, true, false); });
        const chips = [label];
        if (alerts[0]) chips.push(chip('What is happening at ' + alerts[0].inst.name + '?', 'What is happening at ' + alerts[0].inst.name + '?', 'is-alert'));
        if (big) chips.push(chip('Who funds ' + big.name + '?', 'Who funds ' + big.name + '?'));
        chips.push(chip('Flagged in ' + C, 'Which museums in ' + C + ' are flagged, and why?'));
        chips.push(chip('Oil and gas money in ' + C, 'Which museums in ' + C + ' take oil and gas money?'));
        if (gossip) chips.push(chip('Gossip in ' + C, "What's the gossip at museums in " + C + '?'));
        box.replaceChildren(...chips);
        box.setAttribute('aria-label', 'Suggested questions about ' + C);
      }
      document.addEventListener('atlas:here', paint);
      const gb = $('mobileGossipBtn');
      if (gb) new MutationObserver(paint).observe(gb, { attributes: true, attributeFilter: ['aria-pressed'] });
      setInterval(() => { if (PHONE() && root.classList.contains('gm-map')) paint(); }, 1500);
      paint();
    })();

    // ---- One record view on the phone: the separate Full record page gives way to the sheet ----
    // Whatever opens the Full record page on a phone (a link in the chat, the Details button, the next critique) opens the
    // record sheet at full height instead, on the same space; the sheet's tabs hold the whole record.
    (function oneRecordView() {
      const drawer = $('detailDrawer');
      const body = $('detailBody');
      if (!drawer || !body) return;
      const g = (name) => { try { return (0, eval)(name); } catch (_) { return undefined; } };
      new MutationObserver(() => {
        if (!PHONE() || drawer.classList.contains('hidden')) return;
        const head = body.querySelector('.dossier-main-heading');
        const nameText = head ? head.textContent.trim() : '';
        const inst = nameText && (g('ALL_INSTITUTIONS') || []).find((i) => i.name === nameText);
        if (!inst) return;   // not a space's record (the Share form, a funder's page): left as it is
        drawer.classList.add('hidden');
        const sel = g('selectedInstitution');
        if (sel !== inst && typeof window.selectInstitution === 'function') window.selectInstitution(inst, false);
        else if (typeof window.atlasRefillSheet === 'function') window.atlasRefillSheet();
        if (sheet && sheet.classList.contains('hidden') && typeof window.atlasOpenPhoneDetails === 'function') window.atlasOpenPhoneDetails();
        requestAnimationFrame(() => { if (window.atlasSetSheetDetent) window.atlasSetSheetDetent('full'); });
      }).observe(drawer, { attributes: true, attributeFilter: ['class'] });
    })();

    // ---- The chat's suggestions on a phone (user, 21 Nov 2026) ----
    // Over the box of an empty chat stand the short suggestions in one row that scrolls sideways ("make suggestions
    // scroll"), as round buttons holding a few words each, with no icons. It began as a sheet under the box with marks in circles and tiles of longer questions; the user took the
    // icons out ("no icons"), then the sheet ("don't do it half sheet"), then most of the questions ("make them more
    // concise and these are too many"). The buttons are the suggestion chips of the map's search box (#mobileSuggestChips),
    // so they follow the place in view as those do, said shorter. Each is a .starter-prompt with its question in data-query,
    // so the page's one click handler asks it. They go when the first question is asked and while a note is written
    // (assets/sheet.css), and the greeting's own longer list is put away on a phone while they show.
    (function suggestSheet() {
      const chips = $('mobileSuggestChips');
      const card = $('workInputCard');
      if (!card || !card.parentElement || !chips) return;
      // The chip's words, shorter: the question itself is unchanged.
      const brief = (t) => t.replace(/^Arms-industry donors$/, 'Arms donors').replace(/^Museums near me$/, 'Near me')
        .replace(/^Oil and gas money\b/, 'Oil and gas').replace(/^What is happening at /, 'News at ');
      const sheet = document.createElement('div');
      sheet.id = 'gmSuggestSheet';
      sheet.setAttribute('role', 'group');
      sheet.setAttribute('aria-label', 'Suggested questions');
      card.parentElement.insertBefore(sheet, card);
      function paintKinds() {
        const out = [];
        [...chips.children].forEach((c) => {
          const q = c.dataset.query;
          if (!q) return;   // the place's own chip moves the map; it is not a question
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'starter-prompt gss-kind';
          b.dataset.query = q;
          b.textContent = brief(c.textContent.trim());
          out.push(b);
        });
        sheet.replaceChildren(...out);
      }
      paintKinds();
      new MutationObserver(paintKinds).observe(chips, { childList: true });
      // Shown with the chat's greeting, which is taken out of the page when a question lands and made again by New chat.
      const content = $('curatorScrollContent') || document.body;
      const sync = () => {
        const h = $('curatorHeroGreeting');
        root.classList.toggle('gm-suggest-on', !!h && !h.classList.contains('hidden'));
      };
      new MutationObserver(sync).observe(content, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
      sync();
    })();

    syncState();
  });
})();
