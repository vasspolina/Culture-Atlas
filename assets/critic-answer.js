// What critics say about one museum, from its record. A question about critics used to go to the chat model, which answered
// with commentary of its own ("Critics have viewed the museum as a symbol of…", "its reception remains mixed") and named no
// critic, whatever the prompt said. The record already holds the answer: the pieces in details.press (outlet, title, link
// and what each piece says) and the critics in critique_note. The page prints those, the way it prints a grade and its
// reason, so every line names who wrote it and where.
//
// - has(inst): the record holds a piece or a critic to print.
// - parts(inst, max): { overall, items: [{ outlet, url, title, points }], more, note } for index.html to set as a chat turn.
// - asksOnly(q): the question is about critics and nothing else; one that also asks about money goes to the model.
//
// Pure functions; tests/critic-answer.test.mjs loads the file in Node.
(function (root) {
  var CRITIC = /\b(critics?|critiques?|criticisms?|criticised|criticized|reviews?|reviewers?|art press)\b/i;
  var OTHER = /\b(who funds|funding|funded|funders?|donors?|sponsors?|money|finance[ds]?|backers?|governance|governed|who runs|run by|board|trustees?|grade[sd]?|rating|rated|flag(?:s|ged)?|gossip|employees?|staff|workers|theor(?:y|ies|ists?)|critical frames?)\b/i;
  function clean(t) { return String(t == null ? '' : t).replace(/\s+/g, ' ').trim(); }
  function pieces(inst) {
    var press = ((inst || {}).details || {}).press || {};
    return (press.items || []).map(function (it) {
      if (!it || typeof it !== 'object') return null;
      var points = (it.points || []).map(clean).filter(Boolean);
      if (!points.length && clean(it.note)) points = [clean(it.note)];
      var title = clean(it.title), outlet = clean(it.outlet);
      if (!points.length && !title) return null;
      return { outlet: outlet, url: /^https?:\/\//.test(it.url || '') ? it.url : '', title: title, date: !title && it.date ? clean(it.date) : '', points: points };
    }).filter(Boolean);
  }
  var api = {
    has: function (inst) { return pieces(inst).length > 0 || !!clean((inst || {}).critique_note); },
    parts: function (inst, max) {
      var all = pieces(inst), n = max || 6;
      return {
        overall: clean((((inst || {}).details || {}).press || {}).overall),
        items: all.slice(0, n),
        more: Math.max(0, all.length - n),
        note: clean((inst || {}).critique_note)
      };
    },
    asksOnly: function (q) { return CRITIC.test(q || '') && !OTHER.test(q || ''); }
  };
  root.AtlasCritics = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
