#!/usr/bin/env python3
"""Checker notes as sentences a reader can follow: checked_missing in data/influence_review.json (and the parked file).

The user, 7 Dec 2026, on a tie that read "in use since December 2003 ... Not known: the date it came into use." and
another that read "Not known: a page beside Wikipedia": "looks like slop or undeveloped feature". The note was written
by the checker as the tail of "the page checked does not give ...", and the page printed it after "Not known:", so a date
the entry states looked unknown. Each note is now a whole sentence that says what was and was not found, and the page
prints it as written (assets/influence-mode.js, grantMeta).

Run once, on 7 Dec 2026; a second run changes nothing. New notes are written as sentences from the start
(tests/influence.test.mjs).

    python3 -I tools/reword_checker_notes.py          # then python3 -I tools/build_influence.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ['data/influence_review.json', 'data/influence_review_unmatched.json']

# Notes the rules below would leave awkward, reworded one by one. cid -> sentence.
BY_HAND = {
    'f5bc19f575': "The page checked does not mention the 2023 open letter signed by 80; it mentions only a 2022 letter from more than 300 heritage professionals.",
    '7b04e0353d': "The page checked does not call BP a standing corporate partner or show a logo linking to bpgeorgia.ge; the cached text shows only a bare 'BP' in the footer.",
    'e60e024452': "The submission itself was not read, only Culture Unstained’s account of it.",
    '3d1ff1e7e6': "No page found gives a 2023 renaming; Wikipedia says only that both AMNH Sackler names 'have since removed the Sackler name'.",
    '167cc0ef73': "Only Wikipedia’s list of things named after the Sacklers says this.",
    '9bf901b8f6': "The page checked does not give the 1982 gift agreement or say that it is not public.",
    '3e5670659b': "The page checked does not say 'under pressure' or link the parent foundation to the Peggy Guggenheim Collection: it covers the New York museum and names neither the foundation nor the Venice collection.",
    'fc8efa65f7': "The page checked does not give the R$50.5 million amount or the 31 December 2024 date, or say that it is the largest private sum.",
    '24e2ed8f4f': "The page checked does not give 'since its second edition in 2018'.",
    '0997fb36cd': "The accounts checked are for the whole Fondazione Musei Civici di Venezia and do not tie Chanel's Art Bonus gift to Palazzo Ducale.",
    '142b35475a': "The page checked names RBC Royal Bank (and RBC Dominion Securities) as donors to the Turn On campaign, in the $50,000 to $74,999 band, not the RBC Foundation as a corporate supporter.",
    '78f171c9cf': "Only Wikipedia says this, citing The New York Times of 6 July 2005.",
    '80b9e2933f': "The page checked says 'private meeting', not 'breakfast'; only the file name of the linked email image says 'invite-to-breakfast-with-bp'. The page also does not say that what was discussed is unknown.",
    '5e1c9384ba': "The page checked confirms only the sponsorship, not the core claim that Stephanie French had the Met call Speaker Vallone and the Mayor's office against the bill.",
    '628cba9d32': "The page checked is a CSTS compilation quoting The New York Times of 26 September 1994, not the Times article; it does not say that Philip Morris told BAM how it felt about the bill first.",
    'e0ef0ddab6': "The page checked does not give the date it ended or say that its leaders had asked the US not to sanction him.",
    '0502189892': "The museum has not confirmed this, and what the partnership paid for is not stated.",
    '8c6e735ddd': "The home page does not print the show’s dates (the image file is dated 20260926).",
    'f0fc8240e1': "The page checked gives no amount and does not say that none is published.",
    '1d82106ec0': "The page checked does not name One Bangkok's owner; One Bangkok's own release names TCC Assets and Frasers Property as developers, not ThaiBev.",
    '7213cf2c24': "Only Wikipedia supports this, and its page carries a promotional-content banner; USA Art News (2022) confirms he gave the bulk of the 60,000 works.",
    '765b2430ba': "The tier heading could not be read on the page, so the $100,000+ band was not seen beside the name.",
    '9caa67a1ed': "The 2023-24 annual report this entry cites was not read; the 2022-23 report gives the tie.",
    '457c38cc99': "The page checked does not say that Nancy Nasher chairs the Board of Advisors (the board page could not be read).",
    '3c624c7d6f': "Only Wikipedia supports this (menil.org could not be read).",
    '22ae35cd57': "The page checked does not give the 13 years, which are in the annual report this entry cites.",
    '07c6eb6e4c': "The page checked does not tie Elle Moody to the Moody Foundation; the $100,000 gift is in the impact report this entry cites.",
    '24abc17bc6': "The split between the two names is not known. Ford's database shows one grant for the Blanton since 2006, $10,000 in 2022 to the University of Texas Foundation for curators' travel.",
    '2479fa4c65': "Ford funded Triangle Arts Trust's South Asian artists' network (2006 to 2008), of which Britto is a member; no grant to Britto and no onward payment is documented.",
    'd753fd9ac5': "Ford's database shows $50,000 approved in August 2022 for youth programmes on art and mental wellbeing, likely the same grant as the £40,430 in the accounts; it is counted once.",
    'b8bc19c18c': "The Ford Foundation's own share of the pooled grant is not known. The grant is unrestricted, so no exhibition is tied to it.",
    'abbf9fa707': "What Ford's money pays for at FOKAL is not known. The one grant found in Ford's database ($1M) is for rural humanitarian work, not the cultural centre.",
    '0b68e74288': "Not known: whether this is the America's Cultural Treasures grant Wikipedia names, and the grant's purpose.",
    'd3c8f81283': "Not known: whether the ICA's own Leadership in Art Museums grant came from Ford. Each funder paid its own grantees.",
    '28afd4b575': "The page checked does not give the year of the gift, and no primary source (Ford annual reports or the Rockefeller Archive Center) was read.",
    '9e5a9fe745': "Years and amounts are not known. A 2004 article is the only source, and no grant appears in Ford's database since 2006.",
    'cccddf763c': "The 2023 report gives no amount. Ford's database shows $50,000 approved in December 2022 for the Faith Ringgold exhibition, likely the same gift.",
    'e9075c248e': "The size and terms of the guarantee are not known. Ford's database lists programme grants to the Fundación Museo de la Palabra y la Imagen from 2014.",
    'e160dd6836': "What the Ford gift paid for, and when, is not known.",
    '760ce780cc': "No Ford Foundation grant to PICA appears in the foundation's database. IRS-based listings show the unrelated Ford Family Foundation of Oregon as a large PICA funder.",
    '1ad33e2ae0': "The years are not stated. Ford's database shows $250,000 general support (2009 to 2011) and $210,000 for a residency and the 2012 Riwaq Biennale (2012 to 2013).",
    '19f0ac4d21': "The amount and date of the endowment gift are not known.",
    'ae763a212a': "No grant to Vasl appears in Ford's database since 2006. Ford funded Triangle Arts Trust's South Asian network, of which Vasl is a member, and no onward payment is documented.",
    'e8601dad5a': "The amount is not known. Ford's database shows earlier grants to the Biennale: $250,000 in 2015 and $200,000 in 2021.",
    'fccafc6273': "The page checked does not give the $149,000 figure.",
    '846e014ac4': "The amounts and years could not be read: the database page loads them by script.",
    '9e322bbefb': "The pages checked do not give the 2011 purchase of The Clock.",
    'dd3d05e6e6': "Only Wikipedia supports this. The foundation's sponsoring page did not load.",
    'ddd1e4e71a': "IMMA itself has not confirmed this: the claims are the petition's.",
    '87fad18701': "Only Wikipedia supports this. Who paid for the renovation is not stated.",
    'd07639cb2b': "The page checked does not say who pays for the museum (this entry says François Pinault endows it privately).",
    '3d7d716887': "The page checked does not give the count of 435 items, which is on the museum's Google Arts & Culture page.",
    'd889d919e9': "Only Wikipedia gives the amount. The museum's own page names the Boeing Milestones of Flight Hall; the Smithsonian release could not be read.",
    '0056b61bab': "Only Wikipedia gives the endowment; the museum's support page does not name Occidental.",
    'f178145c1d': "The page checked does not give the $3 million training grant, which this entry takes from The Art Newspaper.",
    'bd92e23317': "Only Wikipedia supports this (the ARTnews report it cites was not read).",
    '80a1bf6d0d': "The page checked does not name CaixaBank or give the patron levels.",
    '51ed5d614c': "The annual report checked gives the start of a multi-year partnership; it does not give the December 2024 free-entry day or say that Porsche Holding Salzburg is owned by Volkswagen AG.",
    '0c71857f55': "Only Wikipedia supports this; the foundation's own sponsoring page is gone (404).",
    '8def1816a7': "The sponsor panel is an image; the page text does not name Bosch.",
    'a23db40a0d': "The pages read do not name the foundation; the 2023 annual report PDF has no text that can be read.",
    'e943609cb7': "The cited pages do not show the 2024 acquisition credits; the Louisiana annual report was not among the sources read.",
    '1b21781f23': "The smk.dk pages returned no text to check.",
    'b0e12e4a96': "The SFL press release is not among the cited pages, and the pages read do not give the lease.",
    '52528cd25e': "The logos on the page could not be read as names.",
    '2148098754': "The Art Newspaper article of 11 October 2024 is not among the cited pages and was not found.",
    'b7a4bb3d5d': "The Art Newspaper article of 11 October 2024 is not among the cited pages and was not found.",
    '33818c03b2': "The 2025 activity report is not among the pages read; the cited pages do not name it.",
    '03e5433bc9': "The cited e-flux directory page does not name Generali.",
    'f3d8bb2eea': "The MUVE accounts are not among the cited pages.",
    '015573010b': "The MUVE accounts are not among the cited pages.",
    'bc14c45892': "The page checked names ING Bank N.V. beside the education programme Family of Objects; its Business Club membership was not found in the text.",
    '5bbcb3997d': "The page checked does not tie the €23,000 and €5,000 figures to Intesa: the 2023 accounts table shows 23,000 beside Lunch Talks, but its columns do not name Intesa in the text read.",
    '6c6875c884': "The Guggenheim's About page does not name Lavazza; the other sources could not be read or are cables.",
    '65d5ec105d': "The Triennale partner page could not be read (403, then 404); this entry took it from search excerpts.",
    '79964da070': "The Fundació Joan Miró pages could not be read (403).",
    '29cb1c7c63': "The cited pages read do not name the Fondation Louis Vuitton.",
    '5f80dc12fa': "The Tate annual report is not among the cited pages.",
    'f4a560db52': "The text read does not show Givenchy next to the band.",
    '26d9236378': "The excerpt read does not give the 2028 and 2030 editions.",
    '9f16e4342a': "The foundation's page does not show the logos, and The Art Newspaper's figures do not name Société Générale.",
    'fbc0b93045': "The MACBA pages read do not show the benefactors.",
    'a638df2c6d': "The MALI pages read do not name Fundación Telefónica.",
    '30cd04776f': "The Lentos sponsoring page read carries no names.",
    '266588d764': "The page checked does not say that the Ian Potter Foundation paid for it: Monash’s own pages could not be read, and Wikipedia gives only the name.",
    'f388e8fb41': "The annual review checked does not give the 1888 gifts or the bequest; those, and his death in 1885, rest on Wikipedia.",
    'd79141f35f': "Only Wikipedia supports this; no page of the museum's own was found.",
    '8f458d531f': "Only Wikipedia supports this; the venue's own supporters page could not be read.",
    'd7ecfa4d20': "The page checked does not say that the foundation is the giving arm of TD Bank N.A.; vermontbiz.com, which this entry cites, was not read.",
    '33b41479eb': "The announcement date and the amount were not confirmed: the Marcas Mais and Abramark pages could not be read.",
    '80d27a3f2e': "The logo wall does not say which level Naturgy gives at.",
    '01cde53a92': "The passage read does not give the opening date or Porto Maravilha.",
    '3257d2afe7': "The page does not say which edition it covers.",
    'f91ff2f97f': "The grant's date and terms are not known; the New York Times report of 14 June 1990 is the source.",
    'd22f2456e3': "The amount and purpose are not known.",
    '0de001cd7a': "The Ford Foundation Annual Report 1963 (p. 49), which Wikipedia cites, was not read.",
    '9b2f787f49': "The exact sum is not known. Ford's database shows $50,000 general support approved in October 2024, likely the same gift.",
    'd47bafaa57': "The amount and dates are not known; no grant to LUM was found in Ford's database.",
}

WIKI = re.compile(r"^(?:a source|confirmation|a page|any page) (?:beyond|beside) Wikipedia(?: for (?P<what>[^;:(]+?))?\s*(?:[;:]\s*(?P<rest>.+))?$")


def cap(s):
    return s[:1].upper() + s[1:]


def plain(s):
    """The checker's own shorthand, in a reader's words."""
    s = s.replace('the record’s', 'this entry’s').replace("the record's", "this entry's")
    s = re.sub(r'\bthe record\b', 'this entry', s)
    s = re.sub(r'refused (the|an automated|a plain) reader', 'could not be read', s)
    return s


def reword(note):
    n = plain(note.strip().rstrip('.'))
    m = WIKI.match(n)
    if m:
        out = f"Only Wikipedia gives {m.group('what').strip()}." if m.group('what') else 'Only Wikipedia supports this.'
        if m.group('rest'):
            out += ' ' + cap(m.group('rest').strip()) + '.'
        return out
    if re.match(r'^(The|That) ', n):
        n = n[0].lower() + n[1:]
    verb = 'say' if re.match(r'^(that|who|which|what|whether)\b', n) else 'give'
    return f'The page checked does not {verb} {n}.'


def main():
    done = {}
    for name in FILES:
        path = ROOT / name
        data = json.loads(path.read_text())
        for cid, v in data.items():
            if not isinstance(v, dict) or not v.get('checked_missing'):
                continue
            old = v['checked_missing']
            if old == BY_HAND.get(cid) or old.startswith(('The page checked does not', 'Only Wikipedia ')):
                continue  # already reworded
            new = BY_HAND.get(cid) or reword(old)
            v['checked_missing'] = new
            done[cid] = (old, new)
        # Written back key by key in the file's own layout: only the checked_missing values change.
        out = path.read_text()
        for cid, (old, new) in done.items():
            if cid not in data:
                continue
            pat = re.compile(r'("' + re.escape(cid) + r'": \{.*?"checked_missing": )' + re.escape(json.dumps(old, ensure_ascii=False)), re.S)
            out, k = pat.subn(lambda m: m.group(1) + json.dumps(new, ensure_ascii=False), out, count=1)
            assert k == 1, (name, cid)
        assert json.loads(out) == data, name
        path.write_text(out)
    # tools/ford_audit.py sets some of these notes: keep its words the same, so a rerun does not bring the old ones back.
    fa = ROOT / 'tools/ford_audit.py'
    src = fa.read_text()
    for cid, (old, new) in done.items():
        for q in ('"', "'"):
            lit = f"'checked_missing': {q}{old}{q}"
            if lit in src:
                src = src.replace(lit, "'checked_missing': " + json.dumps(new, ensure_ascii=False))
    fa.write_text(src)
    for cid, (old, new) in done.items():
        print(cid, '|', new)
    print(len(done), 'notes reworded')


if __name__ == '__main__':
    main()
