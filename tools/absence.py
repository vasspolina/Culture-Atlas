#!/usr/bin/env python3
"""Drop what only says something was not found.

The Details card shows what research found. "No criticism found in art media." or "No reporting found of
accessibility." says nothing about the space, so the card leaves it out. The filter works clause by clause: a
clause goes when its whole point is the absence ("No annual reports found", "Amounts were not verified", "the
page could not be read"); a clause that states something stays ("No annual reports found; accounts are on the
Charity Commission register" keeps the accounts). A sentence with nothing left disappears, and a note or field
with nothing left is removed.

Covers record.details and the plain-text funding line (a sentence that opens with "No ..." loses its absence
clauses; any other sentence goes only when all of it is absence) and the one-line notes (watch, why_flagged,
records_note), where the absence clauses of every mixed sentence go. A last pass reads every text field of the
record for clauses that only say what a source leaves out ("The page does not name them", "amounts not stated
on the pages read", "which does not name the judge") and cuts them the same way.

  python3 tools/absence.py            # dry run: counts, and sentences that lost only part of themselves
  python3 tools/absence.py --apply    # rewrite institutions.json
  python3 tools/absence.py --unsaid   # only the 'does not say' pass
  python3 tools/absence.py --log x.json   # also write each 'does not say' change (before, after) to x.json
"""
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'institutions.json'

SENTENCE = re.compile(r'(?<=[.;])\s+(?=[A-Z0-9"“(])|(?<=[.;]["”])\s+(?=[A-Z0-9"“(])')   # a sentence may end inside a closing quote
LABEL = re.compile(r"^([A-Z][\w'()/& -]{0,40}:\s+)(?=(?:No|None|Nothing|Neither)\b)")   # "Visiting: No reporting found of ..."
LEAD = re.compile(r'^(No|None|Nothing|Neither)\b', re.I)
# "No criticism found in art media." / "None of the funders was named."
ABSENT = re.compile(r'\b(found|located|published|reporting|reported|available|disclosed|named|stated|documented|'
                    r'listed|identified|given|readable|opened|exists?|seen|raised|mentioned|criticism|objection|'
                    r'protest|complaint|controversy|turned up|ties|tied|link|payment|source|page|list)\b', re.I)
# "Amounts were not verified." / "Accessibility details were not found."
PLAIN = re.compile(r"\b(?:(?:was|were|is|are|been)\s+not|could\s+not|cannot|couldn't|wasn't|weren't|isn't|aren't)\s+"
                   r"(?:be\s+)?(?:found|located|published|verified|confirmed|listed|named|stated|disclosed|readable|"
                   r"read|given|checked|opened|available|identified|on the page|on the pages)\b[^.:;]{0,60}$", re.I)
PROCESS = re.compile(r"\b(did not load|too large to open|no longer resolves|could not be (?:opened|read|checked|reached)|"
                     r"returned (?:an? )?(?:HTTP \d+|authorization error)|blocked access|refused (?:automated )?(?:access|requests?|the connection))\b", re.I)
# Why nothing was found, after the absence it explains.
EXCUSE = re.compile(r"\b(could not|couldn't|cannot|did not (?:load|show|open)|not (?:read|opened|readable|available|"
                    r"listed|named|shown|posted|on the)|blocked|refused|returned|unavailable|exceeded|403|404|500|"
                    r"names? (?:no|none)|gives? no|shows? no|lists? no|states? no|no (?:amounts?|names?|funders?|"
                    r"trustees?|figures?|reason|page|reporting|source|report|annual report)|(?:was|were) found|"
                    r"none could be|carries no|(?:un|not )disclosed|is not explained|(?:are|is) not shown|"
                    r"showed none|fails its certificate)\b", re.I)
SUBJECT_NOT_NAMED = re.compile(r"^[A-Z][\w'. -]{0,30} (?:was|were) not named\b")   # "Charleston was not named" in a campaign letter is the finding
CHECKED = re.compile(r'\b(confirmed|verified|read|shown|noted|recorded|released|posted|announced|included|mentions?|says|gives?|appears?|shows?)\b', re.I)
NOINFO = re.compile(r'\b(?:publishes|posts|gives|lists|names|states|shows|showed|has) no\b', re.I)   # "YARAT publishes no funder list"
UNCONFIRMED = re.compile(r'\b(unconfirmed|unverified|not (?:established|confirmed|verified|known|sourced))\b', re.I)
NOT_ABSENCE = re.compile(r'\b(guilty|liable|responsible|culpable|complicit|in breach|to have|to be|to contain)\b', re.I)
# How the research went, not what it found: a blocked site, a paywall, a page nobody read. Never content.
PROC = re.compile(r"paywall|certificate|bot check|cloudflare|automated (?:access|requests)|\bHTTP \d{3}|\b40[34]\b|reading tool|"
                  r"block(?:ed|s)? (?:the |page |direct |checks?|fetch|automated)|(?:sites?|pages?|reads?) (?:was |were |is |are )?blocked|"
                  r"(?:was|were|is|are) (?:not|never) (?:read|opened)|\bnot (?:read|opened)\b|unreadable|unchecked|could not be "
                  r"(?:read|opened|checked|reached|confirmed)|did not load|never opened|for this (?:report|review)|source I opened|"
                  r"searches? (?:found|returned|show)|search (?:results?|listings?|excerpt|extract)|a search[- ]result|"
                  r"returns? an? 40\d|no longer resolves|only (?:the )?(?:headlines?|excerpts?|an excerpt)|refused direct access|"
                  r"answers every request|fetches", re.I)
PROC_ASIDE = re.compile(r"\s*\((?:paywalled|blocked|unreadable|only|not read|returned|HTTP \\d)[^()]*\)", re.I)   # HTTP \\d, so a bracketed https:// link is not an aside
SHORT = 16   # words; a longer "not found" clause usually carries a fact as well
NOTES = ('watch', 'why_flagged', 'records_note')


def absent(c, after_absent):
    """'absent' for a clause that says nothing was found, 'proc' for a note on how the research went, '' for content."""
    c = c.strip().rstrip('.;')
    if not c:
        return 'absent'
    if PROC.search(c) and len(c.split()) <= 20 and not NOT_ABSENCE.search(c):
        return 'proc'
    return 'absent' if absent_found(c, after_absent) else ''


def absent_found(c, after_absent):
    c = c.strip().rstrip('.;')
    if not c:
        return True
    if NOT_ABSENCE.search(c) or SUBJECT_NOT_NAMED.match(c):
        return False
    if LEAD.match(c) and (after_absent or ((ABSENT.search(c) or CHECKED.search(c)) and len(c.split()) <= 30)):
        return True
    n = len(c.split())
    if n <= SHORT and (PLAIN.search(c) or PROCESS.search(c) or NOINFO.search(c)):
        return True
    return after_absent and n <= 14 and bool(EXCUSE.search(c) or UNCONFIRMED.search(c) or NOINFO.search(c))


def clean_sentence(s, kept=None, partial=True, lead_only=False):
    """The sentence without its absence clauses ('' when nothing is left). With partial=False a sentence that
    still states something is returned whole; 'lead' trims only sentences that open with No/None/Neither."""
    s = PROC_ASIDE.sub('', s)
    end = s.rstrip()[-1:] if s.rstrip()[-1:] in '.;' else ''
    m = LABEL.match(s.strip())
    label, body = (m.group(1), s.strip()[m.end():]) if m else ('', s.strip())
    masked = re.sub(r'\([^()]*\)|"[^"]*"|“[^”]*”', lambda m: m.group(0).replace(';', '\x00').replace(',', '\x01'), body.rstrip('.;'))   # a ; or , inside brackets or quotes is not a clause break
    parts = [x.replace('\x00', ';').replace('\x01', ',') for x in re.split(r';\s+|,\s+(?:though|but|while|although|and|so)\s+', masked)]
    if LEAD.match(parts[0]) and re.search(r':\s+', parts[0]):   # "No flagged funder was found: its pages name ..."
        parts[0:1] = re.split(r':\s+', parts[0], maxsplit=1)
    out, prev, kinds = [], False, set()
    for p in parts:
        gone = absent(p, prev)
        if not gone:
            out.append(p)
        else:
            kinds.add(gone)
        prev = bool(gone)
    if len(out) == len(parts):
        return s
    if lead_only and not (LEAD.match(body) or kinds == {'proc'}):   # "The weak point is ..." is the analysis; only a note on the research goes
        return s
    if not out:
        return ''
    if not (partial is True or (partial == 'lead' and LEAD.match(body)) or kinds == {'proc'}):
        return s
    if kept is not None:
        kept.append(s)
    r = '; '.join(out)
    return label + r[:1].upper() + r[1:] + end


def strip_text(text, kept=None, partial=True, lead_only=False):
    if '\n' in text:
        return '\n'.join(x for x in (strip_text(l, kept, partial, lead_only) for l in text.split('\n')) if x)
    r = ' '.join(x for x in (clean_sentence(s, kept, partial, lead_only) for s in SENTENCE.split(text.strip())) if x).strip()
    return re.sub(r';$', '.', r)


def strip_details(d, kept=None):
    """Rewrite one `details` dict in place; returns 1 if anything changed."""
    before = json.dumps(d, ensure_ascii=False)

    def lines(items):
        return [x for x in (strip_text(t, kept, 'lead') for t in items) if x]

    for k in ('overview', 'funding', 'wider_context', 'not_related'):
        d[k] = lines(d.get(k, []))
    if d.get('bottom_line'):
        d['bottom_line'] = strip_text(d['bottom_line'], kept, False, True)   # "The weak point is ..." is the analysis, not a search result
    for f in d.get('red_flags', []):
        f['points'] = lines(f['points'])
    d['red_flags'] = [f for f in d.get('red_flags', []) if f['points']]
    p = d.get('press') or {}
    if p:
        p['overall'] = strip_text(p['overall'], kept, 'lead') if p.get('overall') else ''
        for it in p.get('items', []):
            it['points'] = lines(it.get('points', []))
    return int(json.dumps(d, ensure_ascii=False) != before)


def strip_record(r, kept=None, log=None):
    """details, the funding line and the notes of one record, then the 'does not say' pass over every text
    field; returns how many fields changed."""
    n = strip_details(r['details'], kept) if 'details' in r else 0
    for f in ('funding',) + NOTES:
        if isinstance(r.get(f), str) and r[f].strip():
            before = r[f]
            r[f] = strip_text(before, kept, True if f in NOTES else 'lead')
            n += before.strip() != r[f]
            if not r[f]:
                del r[f]
    return n + strip_unsaid(r, log)


# ---- What a source does not say ----------------------------------------------------------------------------
# "The page does not show figures for 2024", "none with a documented controversy in the pages read", "The review
# does not say which venue", "amounts not stated on the pages read": each says only what a source left out. These
# are cut in every text field of the record, clause by clause; the facts beside them stay. An absence that is the
# finding itself (accounts a museum is required to file and does not) stays.
READ = r"(?:(?:pages?|sources?|reports?|records?|filings?|documents?|accounts|text|lines|statements?|abstract|part|copy) (?:read|opened|checked|seen)|opened pages?)"
SAYVERB = r"(?:say|name|state|mention|give|show|describe|list|report|explain|specify|identify|date)(?!\s+up\b)"
DOESNOT = rf"\b(?:do(?:es)?|did) not {SAYVERB}\b"
UNSAID = re.compile(rf"{DOESNOT}|\bno source (?:says|shows|names|gives|states)\b|"
                    rf"\bcould not be (?:confirmed|verified|opened|read|checked)\b|\brecords do not\b|\b{READ}\b", re.I)
# Who "does not say": a source, never the museum or a person (that a museum did not explain its debts is a finding).
SOURCE = (r"(?:page|pages|article|articles|report|reports|review|reviews|source|sources|filing|filings|accounts|release|"
          r"press release|site|website|document|documents|story|piece|interview|record|records|entry|"
          r"statements?|announcement|text|cables?|book|paper|feature|profile|post|catalogue|listing|summary|obituary|"
          r"minutes|database|plan|lead|column|editorial|abstract|form|press kit|kit|data|lines|annexure|biography|essay|"
          r"coverage|survey|brief|summaries|broadcast|podcast|video|documentary|"
          r"Wikipedia|it|they|this|these|which|ArtReview|Artforum|ARTnews|Artnet|Hyperallergic|Times|Guardian|Post|News|"
          r"Newspaper|Journal|Magazine|Tagesspiegel|Zeitung|Monde|Pa[ií]s|Cherwell|Qui[eé]n|Orda|Kommersant|FOX\d*|Voz|"
          r"Time Out|Naci[oó]n|Artdependence|South First|F[oó]rum Permanente|Rechnungshof|Seneweb)")
SOURCE_SUBJ = re.compile(rf"\b{SOURCE}(?:\s+[A-Z][\w'’.-]*){{0,2}}(?:\s+read)?(?:\s+\([^()]*\))?(?:,[^;]{{0,140}},)?"
                         rf"(?:\s+(?:for|of|from|on|by|in)\s+[^,;]{{1,40}}?)?\s+(?:also\s+)?{DOESNOT}", re.I)
BARE = re.compile(rf"^(?:and\s+|but\s+)?(?:it\s+|they\s+)?{DOESNOT}", re.I)
BARE_SENTENCE = re.compile(rf"^(?:Also\s+)?(?:Does|Do|Did) not {SAYVERB}\b")   # a sentence with no subject is about the source before it   # "Does not name Novartis." (a press point: the article)
REPORTED = re.compile(r"\b(?:said|says|say|argued|argues|complained|complain|criticis\w+|criticiz\w+|accus\w+|objected|alleged|"
                      r"claimed|protested|wrote that|told)\b", re.I)
READ_VERBS = {'do', 'does', 'did', 'gave', 'give', 'gives', 'name', 'names', 'named', 'show', 'shows', 'showed', 'state',
              'states', 'stated', 'list', 'lists', 'listed', 'say', 'says', 'said', 'describe', 'describes', 'described',
              'mention', 'mentions', 'mentioned', 'are', 'were', 'is', 'was', 'confirm', 'confirms', 'confirmed', 'cite',
              'cites', 'cover', 'covers', 'contain', 'contains', 'report', 'reports', 'reported', 'put', 'puts', 'date', 'dates'}
REPORTED_IT = re.compile(r"\b(?:said|says|argued|complained|objected|alleged|claimed|protested)\s+(?:that\s+)?(?:it|they)\b", re.I)
NEG = re.compile(r"\b(?:no|not|none|nothing|neither|nor|without|silent|unclear|unknown)\b|n't\b", re.I)
FINDING = re.compile(r"\b(?:required|requires|obliged|obligation|legally|by law|statutory|must (?:file|publish|disclose)|"
                     r"overdue|late filing|failed to file|in breach|refus\w+ to)\b", re.I)
ASIDE_PAREN = re.compile(r"\s*\(([^()]*)\)")
# ", whose amounts are not published on the pages read" / "Wikipedia, which does not name the judge"
REL = re.compile(rf",?\s+(?:whose|which|whom)\b[^,;.()]*(?:\([^()]*\)[^,;.()]*)?(?=[,;.)]|$)", re.I)
# ", with no flagged funder found on the pages read" / "and none from a flagged industry in the sources read"
WITHNO = re.compile(rf",?\s+(?:with|and|but)\s+(?:no|none|nothing|[\w'’ -]{{0,40}}?\bnot)\b[^,;.()]*?\b(?:in|on|from|among) "
                    rf"(?:the|its|their) {READ}\b[^,;.()]*", re.I)
# "partly paid by private donors the pages read do not name" / "in an exhibition hall it does not name"
REDUCED = re.compile(r"\s+(?:that\s+|which\s+|whom\s+)?(?:it|they|(?:the|its|their)(?:\s+[\w'’-]+){1,3}?)\s+(?:do(?:es)?|did)\s+not\s+"
                     r"(?:name|list|identify|give|state|show|mention)(?=\s*[(,;.]|$)", re.I)
# "... and does not name them" / "... but does not state the year it opened"
ANDNOT = re.compile(rf",?\s+(?:and|but)\s+(?:it |they )?{DOESNOT}[^;.()]*(?:\([^()]*\)[^;.()]*)?", re.I)
# "... is in the filings and is not explained in the pages read"
ANDNOTREAD = re.compile(rf",?\s+(?:and|but)\s+(?:is|are|was|were) not \w+ (?:in|on|from) (?:the|its) {READ}\b", re.I)
# Leftover qualifiers on a statement that stands without them: "money visible in the pages read goes ..."
QUAL = re.compile(rf",?\s+(?:visible |shown |named |listed |found )?(?:in|on|from|among|across) (?:the|its|their|those) {READ}\b,?", re.I)
PRESS_VERB = re.compile(r"(?i)^(?:Links|Names|Reports|Calls|Mentions|Speaks|Mainly|Mostly|Largely|Refers|Notes|Recalls|About|Concerns|"
                        r"Criticises|Criticizes|Describes|Quotes|Covers|Argues|Praises|Says|Lists|Focuses)\b")


def unsaid(c, press=False):
    """True when the clause only says what a source does not say."""
    c = c.strip().rstrip('.;,')
    if not c:
        return True
    if not UNSAID.search(c) or FINDING.search(c) or NOT_ABSENCE.search(c) or len(c.split()) > 30:
        return False
    rd = re.search(rf"\b{READ}\b", c, re.I)
    if rd:   # "the pages read did not state it" goes; "the pages read show a ministry-run museum" is a statement
        after = c[rd.end():].split()
        if after and after[0].lower() in READ_VERBS:
            return bool(re.match(r"(?:(?:do|does|did) not|(?:\w+ ){0,1}(?:no|none|nothing|neither|only)\b|\w+ [^;]*\bbut not\b|(?:are|were|is|was) silent)",
                                 ' '.join(after), re.I)) or bool(re.search(r"\bno (?:\w+ )?(?:page|source)s? (?:read|opened)\b", c, re.I))
        return bool(NEG.search(c))
    if re.search(r"\bno source (?:says|shows|names|gives|states)\b|\bcould not be\b|\brecords do not\b", c, re.I):
        return True
    m = re.search(DOESNOT, c, re.I)
    if REPORTED.search(c[:m.start()]):
        return False
    ss = SOURCE_SUBJ.search(c)
    if ss and (re.search(r"\b(?:a|an|new)\s+(?:[\w'’-]+\s+){0,2}$", c[:ss.start()], re.I)   # "Harvard opened a new review that ..."
               or re.match(r"(?i)(?:it|they|this|these|which)\b", ss.group(0)) and ss.start() > 4):   # "faults the show because it does not explain"
        ss = None
    return bool((ss and ss.start() < 50) or (BARE.match(c) and press) or BARE_SENTENCE.match(c))


def trim_paren(m):
    """A bracketed aside loses its absence parts: '(museum website; the pages read name no address)'."""
    inner = m.group(1)
    if re.match(r'https?://', inner.strip()):
        return m.group(0)
    parts = [p for p in re.split(r';\s+', inner) if not unsaid(p) and not (PROC.search(p) and UNSAID.search(inner))]
    if len(parts) == len(re.split(r';\s+', inner)):
        return m.group(0)
    return ' (' + '; '.join(parts) + ')' if parts else ''


def derefer(r):
    """A statement keeps its facts without the research qualifier: 'named on the pages read' goes, 'the pages read
    show' becomes 'the sources show', 'the statement read' becomes 'the statement'."""
    if not re.search(rf"\b{READ}\b", r, re.I):
        return r
    r = QUAL.sub(lambda q: ',' if q.group(0).startswith(',') and q.group(0).endswith(',') else '', r)
    r = re.sub(r"\b([Tt]he|[Ii]ts|[Tt]heir) (?:pages|sources) read\b", r"\1 sources", r)
    r = re.sub(r"\b(\w+'s|[Tt]he|[Ii]ts|[Tt]heir) (pages?|sources?|reports?|records?|filings?|documents?|accounts|text|lines|statements?|abstract|part|copy) (?:read|opened|checked|seen)\b", r"\1 \2", r)
    r = re.sub(r"\bopened (pages?)\b", r"\1", r)
    return r


def cut_unsaid_sentence(s, press=False):
    if not UNSAID.search(s) or FINDING.search(s):
        return s
    end = s.rstrip()[-1:] if s.rstrip()[-1:] in '.;' else ''
    body = s.strip().rstrip('.;')
    body = ASIDE_PAREN.sub(trim_paren, body)

    def rel(m):
        t = m.group(0)
        if re.search(rf"\b{READ}\b", t, re.I) and NEG.search(t):
            return ''
        before = body[:m.start()]
        if re.search(rf"{DOESNOT}\s*$", t, re.I):
            return ''
        if re.search(DOESNOT, t, re.I) and re.search(rf"\b{SOURCE}(?:\s+\([^()]*\))?$", before.rstrip(), re.I):
            return ''
        return t
    body = REL.sub(rel, body)
    body = WITHNO.sub('', body)
    body = REDUCED.sub('', body)
    body = ANDNOTREAD.sub('', body)

    def andnot(m):
        before = body[:m.start()]
        clause = re.split(r';\s+', before)[-1]
        if FINDING.search(m.group(0)):
            return m.group(0)
        subj = clause.split(',')[0]
        if press and (PRESS_VERB.match(clause) or BARE.match(clause)) or re.search(rf"^(?:[\w'’-]+\s+){{0,3}}{SOURCE}\b", subj) \
                or re.search(rf"^(?:[\w'’-]+\s+){{0,3}}{SOURCE}\b", subj, re.I) and not REPORTED_IT.search(clause):
            return ''
        return m.group(0)
    body = ANDNOT.sub(andnot, body)
    m = re.match(r"^([A-Z][^:;.]{0,60}:\s+)(.*)$", body)   # "Label: ..." or "Okura Museum of Art: ..."
    label, body = (m.group(1), m.group(2)) if m and len(m.group(1).split()) <= 8 else ('', body)
    masked = re.sub(r'\([^()]*\)|"[^"]*"|“[^”]*”', lambda x: x.group(0).replace(';', '\x00').replace(',', '\x01'), body)
    parts = [x.replace('\x00', ';').replace('\x01', ',')
             for x in re.split(r';\s+|,\s+(?=(?:though|but|while|although|and|so|with)\s)', masked)]
    out = []
    for i, p in enumerate(parts):
        if unsaid(p, press):
            if i + 1 < len(parts):   # "Kommersant does not say X; it names Y" -> "Kommersant names Y"
                subj = re.match(rf"^((?:[Tt]he |[Ii]ts |[A-Z])[^,;()]{{0,60}}?)\s+(?:(?:do(?:es)?|did) not|(?:gave|gives?|names?|shows?|states?|says?|describe[sd]?|lists?) (?:no|nothing)\b)", p)
                if subj and not re.match(r"(?:No|None|Has|Have|There)\b", subj.group(1)) and len(subj.group(1).split()) <= 8:
                    parts[i + 1] = re.sub(r"^(?:it|they) (?=(?:names|describes|shows|lists|links|points|says|gives|covers|concerns|mentions|calls|reports|adds|quotes|cites|dates|puts|name|describe|show|list|say|give|cover|mention|call|report|cite)\b)",
                                          lambda m: derefer(subj.group(1)) + ' ', parts[i + 1])
            if i == 0 and len(parts) > 1:   # "The concerns are that no accounts are published ..., and that a mortgage ..."
                lead = re.match(r"^(.*?\b(?:is|are|was|were) that )", p)
                if lead and re.match(r"(?:and|but) that ", parts[1]):
                    parts[1] = lead.group(1) + re.sub(r"^(?:and|but) that ", '', parts[1])
            continue
        out.append(p)
    if not out:
        return ''
    if out[0] is not parts[0]:   # the main clause went: "and no opened page ..." loses its "and"
        out[0] = re.sub(r"^(?:and|but|so|while|though|although|with)\s+(?!that\b)", '', out[0])
    if re.match(r"^(?:and|but) that\b|^that\b", out[0]):
        return ''   # a dependent clause with its main clause gone
    r = out[0]
    for p in out[1:]:
        r += (', ' if re.match(r'(?:though|but|while|although|and|so|with)\s', p) else '; ') + p
    r, label = derefer(r), derefer(label)
    r = re.sub(r'\s+([,;)])', r'\1', r).strip(' ,;')
    if not r:
        return ''
    if label:
        return label + r + end
    return r[:1].upper() + r[1:] + end


def cut_unsaid(text, press=False):
    if not isinstance(text, str) or not UNSAID.search(text):
        return text
    u = re.match(r'(https?://\S+)(.*)$', text, re.S)
    if u:   # a link with a note: only the note's bracketed asides are trimmed
        return u.group(1) + ASIDE_PAREN.sub(trim_paren, u.group(2))
    if '\n' in text:
        return '\n'.join(x for x in (cut_unsaid(l, press) for l in text.split('\n')) if x)
    r = ' '.join(x for x in (cut_unsaid_sentence(s, press) for s in SENTENCE.split(text.strip())) if x).strip()
    r = re.sub(r';$', '.', r)
    if r and r[-1] not in '.!?)"”' and text.rstrip()[-1:] == '.':
        r += '.'
    return r


UNSAID_SKIP = {'url', 'href', 'link', 'source_url', 'id', 'slug'}


def unsaid_walk(o, key='', press=False):
    """Cut the clauses everywhere in a record; returns the new value ('' drops a string from its list)."""
    if isinstance(o, str):
        return o if key in UNSAID_SKIP else cut_unsaid(o, press)
    if isinstance(o, list):
        out = [unsaid_walk(v, key, press) for v in o]
        return [v for v, old in zip(out, o) if not (isinstance(old, str) and old and v == '')]
    if isinstance(o, dict):
        for k in list(o):
            v = unsaid_walk(o[k], k, press or k == 'press')
            if isinstance(o[k], str) and o[k] and v == '':
                del o[k]
            else:
                o[k] = v
        return o
    return o


def strip_unsaid(r, log=None):
    """The 'does not say' pass over one record; returns 1 if it changed."""
    before = json.dumps(r, ensure_ascii=False, sort_keys=True)
    snap = json.loads(before) if log is not None else None
    for k in list(r):
        if k in ('name', 'id', 'lat', 'lng', 'city', 'country', 'website', 'url') or k.endswith('_url'):
            continue
        v = unsaid_walk(r[k], k)
        if isinstance(r[k], str) and r[k] and v == '':
            del r[k]
        else:
            r[k] = v
    if isinstance(r.get('details'), dict) and 'red_flags' in r['details']:
        d = r['details']
        d['red_flags'] = [f for f in d['red_flags'] if not isinstance(f, dict) or f.get('points') or 'points' not in f]
    changed = json.dumps(r, ensure_ascii=False, sort_keys=True) != before
    if changed and log is not None:
        diff_log(snap, r, r.get('name', ''), '', log)
    return int(changed)


def diff_log(a, b, name, path, log):
    if isinstance(a, str):
        if a != b:
            log.append({'name': name, 'path': path, 'before': a, 'after': b})
    elif isinstance(a, dict):
        for k in a:
            diff_log(a[k], (b or {}).get(k, '') if isinstance(b, dict) else '', name, path + '.' + k, log)
    elif isinstance(a, list):
        bl = b if isinstance(b, list) else []
        if all(isinstance(x, str) for x in a):
            if a != bl:
                log.append({'name': name, 'path': path, 'before': ' | '.join(a), 'after': ' | '.join(bl)})
        else:
            for i, x in enumerate(a):
                diff_log(x, bl[i] if i < len(bl) else '', name, f'{path}[{i}]', log)


def main():
    apply = '--apply' in sys.argv
    recs = json.loads(DATA.read_text())
    touched, kept, log = 0, [], []
    for r in recs:   # --unsaid: only the 'does not say' pass (the older passes re-cut lines put back by hand)
        touched += bool(strip_unsaid(r, log) if '--unsaid' in sys.argv else strip_record(r, kept, log))
    if '--log' in sys.argv:
        out = Path(sys.argv[sys.argv.index('--log') + 1])
        out.write_text(json.dumps(log, ensure_ascii=False, indent=1))
        print(f'{len(log)} "does not say" changes logged to {out}')
    print(f'{touched} records changed; {len(kept)} sentences lost only part of themselves:')
    for s in kept:
        print('  -', s[:220])
    if apply:
        DATA.write_text(json.dumps(recs, ensure_ascii=True, indent=2))
        print('institutions.json rewritten')


if __name__ == '__main__':
    main()
