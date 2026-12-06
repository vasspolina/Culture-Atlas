// Plain words in a chat answer. The prompt tells the model to leave out stock phrases, and a small model writes them anyway:
// "critics have highlighted the museum's role", "notably trustee Leon Black", "Overall, …", "I hope this helps". This file
// takes them out of the model's answer before it is rendered, the way dropAbsenceLines and assets/repeats.js take out their
// own kinds of sentence. The list follows the Humanizer patterns (staged openers, chat leftovers, stock verbs, inflated
// adjectives, "not only X but also Y"); tools/lint_text.py holds the same words for the records.
//
// - plainText(text): the answer with those phrases removed or put in plain words.
// - found(text): what plainText would change, for the tests.
//
// Only swaps that keep the sentence's grammar and its facts are made. A name, a figure and a date are never touched, and
// neither is anything inside quotation marks: a quoted source keeps its own words.
//
// Pure functions; index.html calls plainText on every model answer, tests/plain-words.test.mjs loads the file in Node.
(function (root) {
  // Quoted spans: “…”, ‘…’ (an apostrophe inside a word does not close it) and "…" on one line.
  var QUOTED = /“[^”]*”|‘(?:[^’]|’(?=[A-Za-zÀ-ÿ]))*’|"[^"\n]*"/g;
  function quotedSpans(text) {
    var spans = [], m;
    QUOTED.lastIndex = 0;
    while ((m = QUOTED.exec(text))) spans.push([m.index, m.index + m[0].length]);
    return spans;
  }
  // Replace outside quotation marks only.
  function swap(text, re, to, log) {
    var spans = quotedSpans(text);
    return text.replace(re, function (hit) {
      var at = arguments[arguments.length - 2];
      for (var i = 0; i < spans.length; i++) if (at >= spans[i][0] && at < spans[i][1]) return hit;
      var out = typeof to === 'function' ? to.apply(null, arguments) : to;
      if (log && out !== hit) log.push(hit.trim());
      return out;
    });
  }

  // The start of a sentence: the start of the text or of a line (after a list mark), or after a sentence end.
  var START = '(^[ \\t]*(?:[-*]\\s+|\\d+\\.\\s+)?|[.!?]["\'’”)\\]]*\\s+|\\n[ \\t]*(?:[-*]\\s+|\\d+\\.\\s+)?)';

  // A whole sentence that is the chatbot talking, not the answer.
  var RESIDUE = new RegExp(START + '(?:(?:(?:I |We )?hope (?:this|that) (?:helps|was helpful|is helpful)|(?:Please )?(?:let me know|feel free to)\\b|Is there anything else\\b|(?:I(?:\'|’)m |I am )?happy to help\\b|(?:Great|Good|Excellent|Interesting) question|You(?:\'|’)re (?:absolutely )?right)[^.!?\\n]*[.!?]+|(?:Certainly|Of course|Absolutely|Sure)[!.]+)["\'’”)\\]]*[ \\t]*', 'gi');

  // A word or phrase that opens a sentence and adds nothing: it goes, and the sentence starts at its next word.
  var OPENER = new RegExp(START + '(?:(?:Additionally|Moreover|Furthermore|Notably|Importantly|Interestingly|Significantly|Overall|Ultimately|Essentially|Basically|Fundamentally|In summary|In conclusion|In essence|In short|To summari[sz]e|To conclude|Simply put|At its core|To be clear|Honestly|In reality),\\s+|(?:It is|It(?:\'|’)s) (?:worth noting|important to note|worth mentioning|notable) that\\s+|It should be noted that\\s+)([a-zA-Z])', 'g');

  var ADJ = '(?:vibrant|renowned|prestigious|iconic|world-class|esteemed|world-renowned|celebrated|stunning|breathtaking)';
  var AFTER = '(?=\\s+(?:the|its|a|an|how|his|her|their|this|these|those|that)\\b)';
  var VOWEL = /^[aeiouAEIOU]/;

  var RULES = [
    // "not only X but also Y" is "X and Y".
    [/\bnot only ([^,.;:\n]{1,70}?),? but also\s+/gi, function (hit, x) { return x + ' and '; }],
    // Stock verbs, where a plain one says the same.
    [new RegExp('\\b(?:have|has|had) highlighted' + AFTER, 'g'), function (hit) { return hit.replace('highlighted', 'pointed to'); }],
    [new RegExp('\\bhighlights that\\b', 'g'), 'says that'],
    [new RegExp('\\bhighlighted that\\b', 'g'), 'said that'],
    [new RegExp('\\bhighlighting that\\b', 'g'), 'saying that'],
    [new RegExp('\\bhighlights' + AFTER, 'g'), 'points to'],
    [new RegExp('\\bhighlighted' + AFTER, 'g'), 'pointed to'],
    [new RegExp('\\bhighlighting' + AFTER, 'g'), 'pointing to'],
    [new RegExp('\\bhighlight' + AFTER, 'g'), 'point to'],
    [new RegExp('\\bunderscores' + AFTER, 'g'), 'shows'],
    [new RegExp('\\bunderscored' + AFTER, 'g'), 'showed'],
    [new RegExp('\\bunderscoring' + AFTER, 'g'), 'showing'],
    [new RegExp('\\bshowcases' + AFTER, 'g'), 'shows'],
    [new RegExp('\\bshowcased' + AFTER, 'g'), 'showed'],
    [new RegExp('\\bshowcasing' + AFTER, 'g'), 'showing'],
    [/\b(?:serves|stands|functions) as\b/g, 'is'],
    [/\bboasts\b/g, 'has'],
    [/\bboast\b/g, 'have'],
    [/\bdelves into\b/g, 'looks at'],
    [/\bdelve into\b/g, 'look at'],
    [/\b(play|plays|played) an? (?:key|crucial|vital|pivotal|central|significant|major|important|critical) role in\b/g, function (hit, v) { return (v === 'plays' ? 'has' : v === 'played' ? 'had' : 'have') + ' a role in'; }],
    // Stock words.
    [/,\s+notably\s+/g, ', in particular '],
    [/\b(?:primarily|predominantly)\b/g, 'mainly'],
    [/\b(?:crucial|pivotal)\b/g, 'important'],
    [/\bkey (?=(?:funders?|donors?|sponsors?|supporters?|backers?|sources?|partners?|figures?|shareholders?)\b)/g, 'main '],
    [/\ba (?:wide|diverse|broad) range of\b/g, 'many'],
    // An adjective of praise before a noun goes, and "a" or "an" follows the word that is left.
    [new RegExp('\\b(a|an|A|An) ' + ADJ + ' ([A-Za-z])', 'g'), function (hit, art, next) { var up = art[0] === 'A'; return (VOWEL.test(next) ? (up ? 'An' : 'an') : (up ? 'A' : 'a')) + ' ' + next; }],
    [new RegExp('\\b' + ADJ + ' (?=[a-z])', 'g'), function (hit) {
      var at = arguments[arguments.length - 2], before = arguments[arguments.length - 1].slice(Math.max(0, at - 16), at);
      return /\b(?:most|more|less|least|very|so|as|highly|internationally|an?)\s$/i.test(before) ? hit : '';   // "the most prestigious prize" keeps its sense
    }]
  ];

  function run(text, log) {
    if (!text || typeof text !== 'string') return text;
    // Twice over: a match takes the space that starts the next sentence, so two in a row need a second pass.
    var out = text, prev;
    for (var pass = 0; pass < 4 && out !== prev; pass++) {
      prev = out;
      out = swap(out, RESIDUE, function (hit, lead) { return lead; }, log);
      out = swap(out, OPENER, function (hit, lead, first) { return lead + first.toUpperCase(); }, log);
    }
    for (var i = 0; i < RULES.length; i++) out = swap(out, RULES[i][0], RULES[i][1], log);
    // A list item or a paragraph that held only a dropped sentence leaves no empty line behind.
    return out.replace(/^[ \t]*(?:[-*]|\d+\.)[ \t]*$/gm, '').replace(/[ \t]+$/gm, '').replace(/\n{3,}/g, '\n\n').replace(/ {2,}/g, ' ').trim();
  }

  var api = {
    plainText: function (text) { return run(text, null); },
    found: function (text) { var log = []; run(text, log); return log; }
  };
  root.AtlasPlainWords = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
