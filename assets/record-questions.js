// Open questions (user, 6 Dec 2026: "How to invite users to work on content, think of Wikipedia", then "Let's do that").
// "Share information" asks for everything at once. A small question that a visitor, a neighbour or a former member of staff
// can answer in a minute gets an answer, as "citation needed" does on Wikipedia. Each record is asked two or three, chosen
// from what that record leaves open:
//
//   open       the atlas last found the space in a past year (year_last_seen) and has no closing year for it
//   remember   the space has closed (year_closed)
//   year       no founding year in the record, in its field or in its prose ("founded" fits a festival and a collective
//              as well as a house with doors)
//   sponsors   the funders the record names rest on no source outside the space (no grade): a name seen on a wall or in a
//              programme is a source of the visitor's own
//   accounts   the record names no accounts, filing or register, in its fields or in its prose
//   worked     every space that is open or closed: what staff know is rarely written down
//   unwritten  every space that has not closed: what happened there that nobody recorded
//
// At most two of the first five are asked, then `worked`, then `unwritten` while there is room, so a record is asked
// three things at most. Nothing is asked that the record already answers, and a place with no record id is asked
// nothing, since a note is filed under an id. The words follow the atlas's text rules: no rule of three and no gerunds (docs/data.md).
//
// Each question has three wordings. `ask` is said on the record itself, where "it" is the open record. `full` names the
// space, for the chat and for the first line of the note that is sent, so the editor reads what was asked. `hint` is the
// one thing that makes an answer usable.
//
// Pure functions, no DOM: index.html draws the record's row and the line under a chat answer from them, assets/chat-share.js
// asks them, and tests/record-questions.test.mjs loads this file in Node.
(function (root) {
  'use strict';

  var MAX = 3;

  var QUESTIONS = {
    open: {
      ask: 'Is it still open?',
      full: function (n) { return 'Is ' + n + ' still open?'; },
      hint: 'Say what you saw and when.'
    },
    remember: {
      ask: 'What do you remember of it?',
      full: function (n) { return 'What do you remember of ' + n + '?'; },
      hint: 'A date or a name helps.'
    },
    year: {
      ask: 'What year was it founded?',
      full: function (n) { return 'What year was ' + n + ' founded?'; },
      hint: 'Say how you know.'
    },
    sponsors: {
      ask: 'Which sponsors or donors does it name on its walls or in its programmes?',
      full: function (n) { return 'Which sponsors or donors does ' + n + ' name on its walls or in its programmes?'; },
      hint: 'Say where you saw the name and when.'
    },
    accounts: {
      ask: 'Where can its accounts be read?',
      full: function (n) { return 'Where can the accounts of ' + n + ' be read?'; },
      hint: 'A link or the name of a register is enough.'
    },
    worked: {
      ask: 'Did you work there? What should people know?',
      full: function (n) { return 'Did you work at ' + n + '? What should people know?'; },
      hint: 'You can write from memory.'
    },
    unwritten: {
      ask: 'What happened there that no one wrote down?',
      full: function (n) { return 'What happened at ' + n + ' that no one wrote down?'; },
      hint: 'Say when it was and how you know.'
    }
  };

  // Everything the record says in sentences, so a year or a set of accounts it states in its prose is not asked for.
  function prose(inst) {
    var d = inst.details || {};
    var parts = [inst.funding, inst.watch, inst.highlight, inst.records_note, inst.affiliations_note, inst.finances_note, inst.closed_note, d.funding_verdict];
    ['overview', 'funding', 'bottom_line', 'wider_context', 'press', 'website'].forEach(function (k) {
      var v = d[k];
      if (typeof v === 'string') parts.push(v);
      else if (Array.isArray(v)) v.forEach(function (x) { parts.push(typeof x === 'string' ? x : JSON.stringify(x)); });
    });
    return parts.filter(Boolean).join(' ');
  }
  // "Founded in 1973", "opened on 6 January 2023", "since April 1972", "a 1908 house": a year beside a word for a start.
  var START = '(?:found(?:ed|ation)|opened|open since|established|inaugurated|set up|created|began|started|launched|since|dates? (?:from|back to)|built)';
  var YEAR = '(?:1[0-9]\\d\\d|20[0-2]\\d)';
  var OPENED = new RegExp('\\b' + START + '\\b[^.]{0,60}\\b' + YEAR + '\\b|\\b' + YEAR + '\\b[^.]{0,40}\\b(?:found(?:ed|ation)|opened|established|inaugurated)\\b', 'i');

  // "Annual report 2023, p. 11", "files with Companies House", "FY2025 income": the record already points at the money.
  var ACCOUNTS = /annual report|annual accounts|\baccounts\b|financial statement|audited|\baudit\b|filing|form 990|\b990\b|companies house|charity commission|register|budget|balance sheet|tax return|jahresbericht|rapport annuel|income of|revenue of|turnover/i;

  function ids(inst) {
    if (!inst || !inst.id || !inst.name) return [];
    if (inst.tier === 'COMMUNITY' || inst.isCommunityLayer) return [];
    var closed = !!inst.year_closed, said = prose(inst), gaps = [];
    if (closed) gaps.push('remember');
    else if (inst.year_last_seen) gaps.push('open');
    if (!inst.year_founded && !OPENED.test(said)) gaps.push('year');
    if (!closed && !inst.grade) gaps.push('sponsors');
    if (!closed && !inst.finance && !inst.finances_note && !inst.records_note && !inst.statutory_filings_url && !inst.audit_dossier_url && !ACCOUNTS.test(said)) gaps.push('accounts');
    var out = gaps.slice(0, MAX - 1).concat(['worked']);
    if (!closed) out.push('unwritten');
    return out.slice(0, MAX);
  }

  function make(id, inst) {
    var q = QUESTIONS[id];
    return q ? { id: id, ask: q.ask, full: q.full(inst.name), hint: q.hint } : null;
  }

  // The questions of one record, the most specific first.
  function questions(inst) {
    return ids(inst).map(function (id) { return make(id, inst); });
  }
  // One of a record's questions by its id, or null when the record is not asked it.
  function one(inst, id) {
    return ids(inst).indexOf(id) >= 0 ? make(id, inst) : null;
  }
  // The note that is sent: the question as its first line, then the visitor's words as they wrote them.
  function note(question, answer) {
    return String(question && question.full || '').trim() + '\n' + String(answer || '').trim();
  }

  var api = { questions: questions, one: one, note: note, MAX: MAX };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.AtlasRecordQuestions = api;
})(typeof window !== 'undefined' ? window : globalThis);
