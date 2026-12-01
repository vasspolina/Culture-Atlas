// The screen the atlas shows while it loads: the opening notice "Welcome to #LeavingItOnTheTable / Who funds the museum?"
// set as a woven label (user, 1 Dec 2026: "this can be on loading of whole web state", then, with a picture of an old
// trademark label woven into a blanket: "make it like this but do not invert text"). It replaced the random artist's
// picture that stood here since 13 Nov 2026 (the picture list is still written to assets/load-image-data.js by
// tools/build_critique_gallery.py, so it can come back).
//
// The label: a double frame with fans in the corners and scrolls along the bars, "WELC0ME T0" across the head, the
// title in tall condensed capitals on both sides of an oval (#LEAVING | IT 0N, then THE | TABLE, read across), a globe
// on a stand with three stars in the oval, and "WH0 FUNDS THE MUSEUM?" across the foot. The O's are zeros, as on the
// notice. Every line of ink goes through a small displacement filter so the edges look woven, not printed. All of it is
// drawn here as one SVG; the page around it is the #loadImage rules at the end of assets/sheet.css.
//
// It stays until the whole page has loaded (window "load"), and at least MIN_MS so it can be read; it never holds the page
// longer than MAX_MS. A click, a tap or any key takes it away sooner.
(function () {
  // Only on the first visit (user, 1 Dec 2026: "show art image on load only when user uses web for first time, only ones").
  // Marked seen as soon as it is put up, so a reload, a click away or a closed tab does not bring it back.
  const SEEN_KEY = 'atlasLoadImageSeen';
  try { if (localStorage.getItem(SEEN_KEY)) return; localStorage.setItem(SEEN_KEY, '1'); } catch (e) {}
  const MIN_MS = 2500;
  const MAX_MS = 8000;
  const t0 = Date.now();

  const INK = '#27221e';
  const WOOL = '#d8c3ae';
  // The type (tall serif capitals for the title, a heavy sans for the two lines) is set in assets/sheet.css, where it
  // wins over the sheet's own rules for text.

  function star(cx, cy, r) {
    const p = [];
    for (let i = 0; i < 10; i++) {
      const a = -Math.PI / 2 + i * Math.PI / 5;
      const rr = i % 2 ? r * 0.42 : r;
      p.push((cx + rr * Math.cos(a)).toFixed(1) + ',' + (cy + rr * Math.sin(a)).toFixed(1));
    }
    return '<polygon points="' + p.join(' ') + '" fill="' + INK + '"/>';
  }

  // A fan in a corner, drawn at the origin opening towards +x,+y.
  let fan = '<path d="M50,0 A50,50 0 0 1 0,50 M18,0 A18,18 0 0 1 0,18" fill="none"/>';
  for (let a = 0; a <= 90; a += 15) {
    const r = a * Math.PI / 180;
    fan += '<line x1="0" y1="0" x2="' + (50 * Math.cos(r)).toFixed(1) + '" y2="' + (50 * Math.sin(r)).toFixed(1) + '"/>';
  }
  // A scroll beside each corner, at the origin, curling inwards.
  const curl = '<path d="M64,0 C64,28 34,40 34,66 C34,90 58,96 64,82 C70,70 54,62 48,72 M0,64 C28,64 40,34 66,34 C90,34 96,58 82,64 C70,70 62,54 72,48" fill="none"/>';
  // Half of the flourish at the middle of a bar (the right half; the left is the same mirrored).
  const half = '<path d="M0,-2 C6,-26 36,-30 44,-12 C50,2 32,10 26,0 C22,-8 32,-14 36,-8 M2,6 C34,10 72,6 98,-6 C112,-12 122,-2 114,6 C108,11 102,4 106,0" fill="none"/>';
  const flourish = half + '<g transform="scale(-1,1)">' + half + '</g><path d="M-9,4 C-12,-22 12,-22 9,4" fill="none"/>';

  // One side of the middle: a long pennant pointing at the oval, with three marks in its wide end, and a rule with a small
  // fan under the second row. Drawn for the left; the right is the same mirrored (the words are not in it).
  const side =
    '<polygon points="66,362 240,392 66,420" fill="none" stroke-width="3.5"/>' +
    '<path d="M92,376 q7,15 0,32 M104,379 q6,13 0,26 M116,382 q5,10 0,20" fill="none" stroke-width="3"/>' +
    '<line x1="70" y1="542" x2="236" y2="542" stroke-width="3.5"/>' +
    '<g transform="translate(72,540) scale(.6,-.6)" stroke-width="5">' + fan + '</g>';

  // The globe on its stand.
  const globe =
    '<circle cx="350" cy="405" r="58" fill="none" stroke-width="5"/>' +
    '<ellipse cx="350" cy="405" rx="23" ry="58" fill="none" stroke-width="3"/>' +
    '<ellipse cx="350" cy="405" rx="44" ry="58" fill="none" stroke-width="2.5"/>' +
    '<line x1="350" y1="347" x2="350" y2="463" stroke-width="3"/>' +
    '<line x1="292" y1="405" x2="408" y2="405" stroke-width="3"/>' +
    '<path d="M299,377 Q350,388 401,377 M299,433 Q350,444 401,433" fill="none" stroke-width="2.5"/>' +
    '<path d="M282,412 A68,68 0 0 0 418,412" fill="none" stroke-width="5"/>' +
    '<line x1="350" y1="473" x2="350" y2="490" stroke-width="6"/>' +
    '<rect x="318" y="489" width="64" height="9" fill="' + INK + '" stroke="none"/>';

  // A word in tall condensed capitals: the width is set per word so the letters keep one narrow shape.
  function big(text, x, anchor, y) {
    const w = Math.min(176, text.replace(/ /g, '').length * 22 + (text.split(' ').length - 1) * 10);
    return '<text x="' + x + '" y="' + y + '" text-anchor="' + anchor + '" textLength="' + w + '" lengthAdjust="spacingAndGlyphs" ' +
      'class="lb-big" fill="' + INK + '" stroke="none">' + text + '</text>';
  }
  function line(text, y, size, w) {
    return '<text x="350" y="' + y + '" text-anchor="middle" textLength="' + w + '" lengthAdjust="spacing" ' +
      'class="lb-line" fill="' + INK + '" stroke="none">' + text + '</text>';
  }

  const svg =
    '<svg class="lb" viewBox="0 0 700 880" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">' +
    '<defs>' +
    '<filter id="lbWool" x="-2%" y="-2%" width="104%" height="104%">' +
    '<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n"/>' +
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="4.4" xChannelSelector="R" yChannelSelector="G" result="d"/>' +
    '<feGaussianBlur in="d" stdDeviation="0.6"/>' +
    '</filter>' +
    '<filter id="lbFiber" x="0" y="0" width="100%" height="100%">' +
    '<feTurbulence type="fractalNoise" baseFrequency="0.8 0.05" numOctaves="3" seed="3"/>' +
    '<feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.27  0 0 0 0 0.2  0 0 0 0.55 -0.12"/>' +
    '</filter>' +
    '</defs>' +
    '<rect x="6" y="6" width="688" height="868" rx="14" fill="' + WOOL + '"/>' +
    '<rect x="6" y="6" width="688" height="868" rx="14" filter="url(#lbFiber)"/>' +
    '<g filter="url(#lbWool)" stroke="' + INK + '" stroke-linecap="round" stroke-linejoin="round">' +
      // The frame: a heavy outer rule, a light inner one.
      '<rect x="24" y="24" width="652" height="832" fill="none" stroke-width="7"/>' +
      '<rect x="40" y="40" width="620" height="800" fill="none" stroke-width="3"/>' +
      // Fans and scrolls in the four corners.
      '<g stroke-width="3"><g transform="translate(46,46)">' + fan + '</g><g transform="translate(654,46) scale(-1,1)">' + fan + '</g>' +
      '<g transform="translate(46,834) scale(1,-1)">' + fan + '</g><g transform="translate(654,834) scale(-1,-1)">' + fan + '</g></g>' +
      '<g stroke-width="4"><g transform="translate(70,126)">' + curl + '</g><g transform="translate(630,126) scale(-1,1)">' + curl + '</g>' +
      '<g transform="translate(70,754) scale(1,-1)">' + curl + '</g><g transform="translate(630,754) scale(-1,-1)">' + curl + '</g></g>' +
      // The bars at head and foot, a flourish on each.
      '<line x1="110" y1="114" x2="590" y2="114" stroke-width="6"/>' +
      '<line x1="110" y1="766" x2="590" y2="766" stroke-width="6"/>' +
      '<g stroke-width="4"><g transform="translate(350,98)">' + flourish + '</g><g transform="translate(350,782) scale(1,-1)">' + flourish + '</g></g>' +
      // The oval, a heavy rule and a light one inside it.
      '<ellipse cx="350" cy="440" rx="106" ry="150" fill="none" stroke-width="7"/>' +
      '<ellipse cx="350" cy="440" rx="95" ry="139" fill="none" stroke-width="2.5"/>' +
      globe + star(350, 545, 24) + star(304, 552, 11) + star(396, 552, 11) +
      side + '<g transform="translate(700,0) scale(-1,1)">' + side + '</g>' +
      // The words: read across, left then right, row by row.
      line('WELC0ME T0', 214, 34, 330) +
      big('#LEAVING', 236, 'end', 346) + big('IT 0N', 464, 'start', 346) +
      big('THE', 236, 'end', 512) + big('TABLE', 464, 'start', 512) +
      line('WH0 FUNDS THE MUSEUM?', 640, 30, 470) +
    '</g></svg>';

  const el = document.createElement('div');
  el.id = 'loadImage';
  el.setAttribute('role', 'status');
  el.setAttribute('aria-label', 'Welcome to Leaving it on the table. Who funds the museum? Loading the atlas.');
  el.innerHTML = svg;
  document.body.prepend(el);

  let gone = false;
  function hide() {
    if (gone) return;
    gone = true;
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) { el.remove(); return; }
    el.classList.add('is-leaving');
    setTimeout(function () { el.remove(); }, 600);
  }
  function loaded() { setTimeout(hide, Math.max(0, MIN_MS - (Date.now() - t0))); }
  if (document.readyState === 'complete') loaded();
  else window.addEventListener('load', loaded, { once: true });
  setTimeout(hide, MAX_MS);
  el.addEventListener('click', hide);
  window.addEventListener('keydown', function kd() { hide(); window.removeEventListener('keydown', kd); });
})();
