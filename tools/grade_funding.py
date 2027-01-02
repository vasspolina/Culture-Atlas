#!/usr/bin/env python3
"""Funding transparency rating: one rating per record, 1 to 5, from what the record proves. The page names 1 to 5 as A, B, C, D, F.

The rating summarizes the disclosed funding and recorded funders. A record without an independently sourced funder roster is unrated.

  1  Amounts published, no flagged funder
                             no flag-category funder and no documented objection, and the record shows figures
                             (amounts or shares in the funding text), or links accounts or a public registry filing
  2  Funders named, no flagged funder
                             the same, but names only
  3  No flagged funder, but a contested sponsor or a protest
                             a funder worth noting outside the flag categories (a Flagged record with no flag), or a
                             tie or objection with no flagged funder: Gulf state body, Epstein-linked, a campaigned
                             name, a protest, a sponsor dropped, censorship
  4  One flagged funder      one funder from a flag category: fossil fuels, tobacco, gambling, arms, opioids,
                             sanctions, forced labour, prisons, a mining disaster
  5  Two or more flagged funders, or one and a protest
                             more than one flagged funder category, or a flagged funder plus a documented objection
  -  unrated                 No independently sourced funder roster is recorded

Rules the grade follows: public money alone is never a flag, so a wholly public museum sits at 1 or 2. A flag counts
only when the record carries it, which the Sponsor Atlas second checks decided. Disclosure only moves a record up,
from 2 to 1; nobody is marked down for it.

tools/clean_data.py calls apply() at the end, so every pipeline run grades the records. Run it alone with
`python3 tools/grade_funding.py` to regrade institutions.json and print the spread. Each graded record gets
`grade` (1 to 5) and `grade_basis` (one sentence saying what decided it); an ungraded record has neither.
"""
import collections
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent

HEAVY = ['Fossil fuels', 'Tobacco', 'Gambling', 'Arms and defence', 'Opioids', 'Sanctions',
         'Forced or exploited labour', 'Prison or detention', 'Mining disaster']
TIES = ['Gulf state body', 'Epstein-linked']
OBJECTIONS = ['Campaigned name', 'Protest or boycott', 'Sponsor dropped under pressure', 'State censorship or punishment']

LABEL = {1: 'Amounts published, no flagged funder',
         2: 'Funders named, no flagged funder',
         3: 'No flagged funder, but a contested sponsor or a protest',
         4: 'One flagged funder',
         5: 'Two or more flagged funders, or one and a protest'}

# Figures in the funding text: an amount with a currency, a figure in millions or billions, or a share.
FIGURE = re.compile(r"(?:[$£€¥]|\bUS\$|\bUSD|\bEUR|\bGBP|\bCHF|\bDKK|\bSEK|\bNOK|\bCAD|\bAUD|\bNZD|\bBRL|\bMXN|\bINR|\bJPY|\bKRW|\bPLN"
                    r"|\bCZK|\bHUF|\bZAR|\bTRY|\bRUB|\bR\$|\bS/|\bFCFA|\bCFA)\s?\d"
                    r"|\b\d[\d,]*\sKM\b|\bKM\s\d"     # Bosnian convertible marks; kilometres are written km
                    r"|\b\d[\d.,]*\s?(?:M|bn|million|billion|mn|m)\b"
                    r"|\b\d{1,3}\s?%")
# The same for currencies written as words or codes after the figure, and for codes missing above. A price a visitor,
# student or exhibitor pays, a prize the space gives and a rent are not its funding: sentences about them are passed over.
WRITTEN = re.compile(r"\b\d[\d.,]*\s(?:thousand\s)?(?:(?:[A-Z][a-z]+\s)?(?:euros?|dollars?|pounds?(?!\s+of\b)|francs?|pesos?|rupees?|kron(?:er|or)|dinars?|dirhams?|shillings?|riyals?)"
                     r"|yen|yuan|won(?=\s(?:a|per|in|from|for|to)\b)|lei|leva|lev|lari|drams?|rupiah|colones|gourdes|guilders?|ouguiyas?|vatu|rufiyaa|hryvnias?|roubles|rubles|zloty|forints?|baht|ringgit|tenge|soles|reais|rand|naira|cedis?"
                     r"|CZK|UAH|RON|BGN|EUR|USD|GBP|CHF|SEK|NOK|DKK|PLN|HUF|RSD|MKD|EGP|GHC|GHS)\b"
                     r"|\b(?:UAH|RON|BGN|RSD|MKD|EGP|GHC|GHS|Rp)\s?\d")
PRICE = re.compile(r"\b(?:tickets?\b[^.]*\b(?:cost|are)|admission is|entry costs|visitors? (?:\w+ )?pay|charges|exhibitors pay|tuition|guided tour|prize|in rent)\b", re.I)


def shows_figure(text):
    """Whether the funding text gives an amount or a share."""
    return bool(FIGURE.search(text)) or any(WRITTEN.search(p) and not PRICE.search(p)
                                            for p in re.split(r'(?<=[.;!?])\s+(?=[A-Z])', text))


# Public registries and published accounts a source may point to.
REGISTRY_HOSTS = ('projects.propublica.org', 'findthatcharity.uk', 'register-of-charities.charitycommission.gov.uk',
                  'charitycommission.gov.uk', 'find-and-update.company-information.service.gov.uk', 'bundesanzeiger.de',
                  'openkvk.nl', 'apps.cra-arc.gc.ca', 'journal-officiel.gouv.fr', 'acnc.gov.au', 'servizi.lavoro.gov.it',
                  'sede.mjusticia.gob.es', 'edi.admin.ch', 'candid.org', 'guidestar.org', 'north-data.de', 'zefix.ch',
                  'oscr.org.uk', 'charitiesregulator.ie', 'cro.ie', 'brreg.no', 'virk.dk', 'allabolag.se', 'prh.fi',
                  'register.gov.au', 'abr.business.gov.au', 'sam.gov', 'opencorporates.com')
ACCOUNTS_PATH = re.compile(r"annual[-_ ]?report|jahresbericht|aarsrapport|arsrapport|årsrapport|årsredovisning|jaarverslag|bilancio|"
                           r"rapport[-_ ]?annuel|rapport[-_ ]?d[-_ ]?activit|memoria[-_ ]?anual|financial[-_ ]?statement|"
                           r"annual[-_ ]?accounts|audited|form[-_ ]?990|\b990\b|relatorio|relatório|informe[-_ ]?anual|"
                           r"tilinpaatos|årsberetning|cuentas[-_ ]?anuales|comptes", re.I)


def host_of(url):
    h = (urlparse(url or '').hostname or '').lower()
    return h[4:] if h.startswith('www.') else h


def disclosure(rec):
    """Where the record shows the money: a clause for the basis sentence, or '' when it shows names only."""
    if shows_figure(rec.get('funding') or ''):
        return 'the amounts are given'
    for key, word in (('statutory_filings_url', 'filings are linked'), ('audit_dossier_url', 'a registry entry is linked')):
        if rec.get(key):
            return word
    for u in rec.get('sources') or []:
        h = host_of(u)
        if any(h == r or h.endswith('.' + r) for r in REGISTRY_HOSTS):
            return 'a registry filing is linked'
        if ACCOUNTS_PATH.search(urlparse(u).path or ''):
            return 'annual accounts are linked'
    return ''


# How each flag reads inside a sentence. The flag names stay as they are everywhere else (filters, layers, map key).
PHRASE = {
    'Fossil fuels': 'fossil fuels', 'Tobacco': 'tobacco', 'Gambling': 'gambling', 'Arms and defence': 'arms',
    'Opioids': 'opioids', 'Sanctions': 'a sanctioned person or company', 'Forced or exploited labour': 'forced labour',
    'Mining disaster': 'a mining disaster', 'Prison or detention': 'prisons or detention',
    'Gulf state body': 'money from a Gulf state body', 'Epstein-linked': 'a tie to Jeffrey Epstein',
    'Campaigned name': 'a campaign to remove a funder\'s name', 'Protest or boycott': 'a public protest',
    'Sponsor dropped under pressure': 'a sponsor dropped under pressure', 'State censorship or punishment': 'state censorship',
}


def phrase_list(flags):
    words = [PHRASE.get(f, f.lower()) for f in flags]
    return words[0] if len(words) == 1 else ', '.join(words[:-1]) + ' and ' + words[-1]


def grade(rec):
    """(grade, basis) for one record, or (None, None) when the record cannot be graded."""
    flags = [f for f in rec.get('flags') or [] if f]
    heavy = [f for f in flags if f in HEAVY]
    ties = [f for f in flags if f in TIES]
    objections = [f for f in flags if f in OBJECTIONS]
    tier = rec.get('tier')
    if tier == 'U' and not flags:
        return None, None
    if heavy and (len(heavy) > 1 or objections):
        what = f"Funders tied to {phrase_list(heavy)}." if len(heavy) > 1 else f"A funder tied to {phrase_list(heavy)}."
        why = f" The record also holds {phrase_list(objections)}." if objections else ''
        return 5, f'{what}{why}'
    if heavy:
        return 4, f'A funder tied to {phrase_list(heavy)}.'
    if ties or objections:
        # The label beside the grade already says no funder is flagged, so the sentence names only what is on record. It used to
        # open "No flagged funder, but on record:" and list the flag names, which the chat read back word for word.
        return 3, f"The record holds {phrase_list(ties + objections)}."
    if tier == 'B':
        return 3, 'A funder worth knowing about, outside the flagged categories.'
    shown = disclosure(rec)
    if shown:
        return 1, f'No flagged funder or funding protest on record, and {shown}.'
    return 2, 'No flagged funder or funding protest on record. Funders are named; amounts are not.'


def apply(records):
    counts = collections.Counter()
    for r in records:
        g, basis = grade(r)
        if g is None:
            r.pop('grade', None)
            r.pop('grade_basis', None)
            counts['unrated'] += 1
        else:
            r['grade'] = g
            r['grade_basis'] = basis
            counts[f'{g} {LABEL[g]}'] += 1
    return counts


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'institutions.json'
    data = json.load(open(path, encoding='utf-8'))
    for k, n in sorted(apply(data).items()):
        print(f'{n:5d}  {k}')
    json.dump(data, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=True)
