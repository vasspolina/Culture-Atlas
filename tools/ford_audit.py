"""Ford Foundation audit (user, 6 Dec 2026: "Audit and improve all Ford Foundation records ... make every connection
historically, financially and institutionally precise").

Holds the evidence gathered for the audit and applies it. Run from the repository root:

    python3 -I tools/ford_audit.py            # write data/ford_audit/* and apply the corrections
    python3 -I tools/ford_audit.py --layer    # then rebuild assets/influence.json (Ford and edited lines only)
    python3 -I tools/ford_audit.py --links    # the Ford funder-link counts, from the rebuilt layer
    python3 -I tools/build_money_maps.py      # and the money maps
    python3 -I tools/embed_data.py            # and the page data

What it writes (data/ford_audit/):
  entities.json          the Ford-named bodies kept apart: the foundation, the company, its fund and PAC, the family, the
                         unrelated Ford Family Foundation (Oregon), the offices, the intermediaries
  grants.json, grants.csv one row per grant found, with amount, dates, purpose class, channel, source and what is unknown
  relationships.json     the directed, dated, typed network: wealth, governance, administration, programme, money, intermediary
  evidence_register.csv  one row per source read, with what it supports and how it was read
  stats.json             counts and totals computed from grants.json (unknown amounts kept apart from zero)
  record_changes.json    every change made to institutions.json, before and after

What it changes:
  data/influence_review.json        corrected verdicts for the Ford ties and verdicts for the 13 candidates never reviewed
  data/influence_review_unmatched.json  the three parked Ford verdicts, settled
  data/influence_found.json         grant-level entries from the Ford Foundation grants database, one per grant
  data/influence_senders.json       the Ford Motor PAC figures taken off the foundation; where the money comes from now
  data/funder_profiles.json         the share sale dated 1956 (the public offering), not 1955
  institutions.json                 bare "Ford" in nine funding lines named as the foundation, and three why_flagged lines
                                    that repeated the funding list (and so set the foundation under a flag) replaced by the
                                    flag's reason, taken from the record's own watch line

The original Ford entries are kept as they were in data/ford_audit/original/.

How the grants database was read: the database page asks for a human check before it loads, so the grants were read from
the grant pages as the search index holds them (each URL is the grant's own page; the grant number is the URL's last part).
Where the index shows an amount and dates they are copied; where it does not, the field is null and the gap is listed.
Every grant row is marked `read_via: "search index of the grant page"` until someone with the database open re-checks it.
"""
import csv, json, os, re, statistics, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'ford_audit')
VERIFIED = '2026-12-06'
DB = 'https://www.fordfoundation.org/work/our-grants/awarded-grants/grants-database/'

# ---- The bodies that carry the Ford name, kept apart ----
ENTITIES = [
    {'id': 'ford-foundation', 'type': 'foundation', 'legal_name': 'Ford Foundation', 'ein': '13-1684331',
     'hq': {'address': '320 East 43rd Street, New York, NY 10017', 'city': 'New York', 'country': 'USA'},
     'note': 'Private foundation chartered in Michigan on 15 January 1936 by Edsel Ford and Henry Ford; in New York since 1953. Every tie in the atlas is this body\'s.',
     'sources': ['https://en.wikipedia.org/wiki/Ford_Foundation', 'https://projects.propublica.org/nonprofits/api/v2/organizations/131684331.json']},
    {'id': 'ford-motor-company', 'type': 'historical_wealth', 'legal_name': 'Ford Motor Company',
     'note': 'Source of the endowment: the foundation held Ford Motor shares, sold from the 1956 public offering to 1974. The company is independent of the foundation and funds no tie in the atlas.',
     'sources': ['https://en.wikipedia.org/wiki/Ford_Foundation']},
    {'id': 'ford-motor-company-fund', 'type': 'corporate_foundation', 'legal_name': 'Ford Motor Company Fund',
     'note': 'The company\'s own giving arm. Not the Ford Foundation. No atlas record names it.', 'sources': []},
    {'id': 'ford-motor-civic-action-fund', 'type': 'political_committee', 'legal_name': 'Ford Motor Company Civic Action Fund',
     'note': 'The company\'s PAC (FEC C00046474). Its 2023-24 giving was shown on the foundation\'s ledger until this audit; a private foundation cannot make such gifts.',
     'sources': ['https://www.fec.gov/data/committee/C00046474/?cycle=2024']},
    {'id': 'ford-family', 'type': 'family', 'legal_name': None,
     'note': 'Henry Ford and Edsel Ford set the foundation up; the family no longer governs it. No atlas record ties a Ford family member to a space.', 'sources': []},
    {'id': 'ford-family-foundation-oregon', 'type': 'unrelated_foundation', 'legal_name': 'The Ford Family Foundation',
     'note': 'Roseburg, Oregon (founded by Kenneth W. Ford). Unrelated to the Ford Foundation. PICA lists both; IRS-based aggregators show this one as a large PICA funder.',
     'sources': ['https://grantable.co/nonprofits/portland-institute-for-contemporary-art-morg_c716672969c5402083effca726c74a16']},
]
# Regional offices the foundation names (Our work around the world). The city is given only where a Ford page in this audit
# says it; an awarding office is never assumed (every grant below has office: null).
OFFICES = [('Andean Region', None), ('Brazil', None), ('China', None), ('East Africa', None),
           ('India, Nepal and Sri Lanka', None), ('Indonesia', None), ('Mexico and Central America', None),
           ('Middle East and North Africa', 'Cairo'), ('Southern Africa', None), ('West Africa', 'Lagos')]
INTERMEDIARIES = {
    'triangle-arts-trust': ('Triangle Arts Trust', 'London', 'UK'),
    'foundation-for-detroits-future': ("Foundation for Detroit's Future", 'Detroit', 'USA'),
    'finca-vigia-foundation': ('Finca Vigía Foundation', None, 'USA'),
    'case-sweden-egypt': ('Cultural Association Sweden-Egypt (CASE)', None, None),
    'center-for-curatorial-leadership': ('Center for Curatorial Leadership Inc.', 'New York', 'USA'),
    'hivos': ('Hivos', 'The Hague', 'Netherlands'),
}
PROGRAMMES = {
    'act': ("America's Cultural Treasures", 'Pooled initiative seeded by the Ford Foundation with other funders (Sept 2020): 20 national grants of $1M to $6M, unrestricted, over four years, plus up to $100,000 each for capacity.',
            ['https://fordfoundation.org/the-latest/news-additional-pages/faqs-america-s-cultural-treasures', 'https://www.insidephilanthropy.com/home/2020-9-30-behind-fords-bold-effort-to-back-arts-groups-serving-communities-of-color']),
    'lam': ('Leadership in Art Museums', 'Alice L. Walton, Ford, Mellon and Pilot House (May 2023): over $11M to 19 museums for new leadership posts; each funder paid for its own grantees.',
            ['https://www.fordfoundation.org/news-and-stories/news-and-press/news/alice-l-walton-foundation-ford-foundation-mellon-foundation-and-pilot-house-philanthropy-announce-investments-for-more-diverse-leadership-in-art-museums']),
    'build': ('BUILD', 'Ford grant type: multi-year general support with money for institutional strengthening.', []),
    'cfe': ('Creativity and Free Expression', 'Ford programme (current structure since 2018).', []),
}

# ---- The grants ----
# (space, grant no., grantee legal name, amount USD or None, approved YYYY-MM, start, end, class, restriction, purpose in our
#  words, programme keys, unknowns). class: general | exhibition | acquisition | capital | education | institutional |
#  research | programme | festival | humanitarian. restriction: unrestricted | restricted | unknown.
G = [
    ('african-artists-foundation-lagos', 127387, "African Artists' Foundation", 200000, '2017-09', '2017-08', '2018-12', 'institutional', 'unrestricted', 'BUILD support for the foundation and its institutional strengthening', ['build'], []),
    ('african-artists-foundation-lagos', 133477, "African Artists' Foundation", 100000, None, None, None, 'festival', 'restricted', 'The 2019 LagosPhoto Festival', [], ['approval and end dates']),
    ('african-artists-foundation-lagos', 128932, "African Artists' Foundation", None, None, None, None, 'festival', 'restricted', 'The 2017 LagosPhoto Festival', [], ['amount', 'dates']),
    ('african-artists-foundation-lagos', 126059, "African Artists' Foundation", None, None, None, None, 'capital', 'restricted', 'Its move to a new space for making and showing work', [], ['amount', 'dates']),
    ('african-artists-foundation-lagos', 120417, "African Artists' Foundation", None, None, None, None, 'education', 'restricted', 'A pilot of arts livelihood and vocational training for young people, with exhibitions and mentoring', [], ['amount', 'dates']),
    ('african-artists-foundation-lagos', 130415, "African Artists' Foundation", None, None, None, None, 'general', 'unrestricted', 'General support, with core support for institutional strengthening', [], ['amount', 'dates']),
    ('al-mamal-foundation-jerusalem', 102159, 'Al-Mamal Foundation for Contemporary Art', 130000, None, None, None, 'programme', 'restricted', 'A residency and exhibition programme in East Jerusalem and the launch of the Contemporary Art Museum-Palestine', [], ['dates']),
    ('beirut-art-center-bac', 113971, 'Beirut Art Center Association', 60000, None, None, None, 'education', 'restricted', 'The launch of its outreach and learning programme', [], ['dates']),
    ('beirut-art-center-bac', 119036, 'Beirut Art Center Association', 36000, None, None, None, 'programme', 'restricted', 'Exhibitions, outreach and capacity, with Lebanese and other Arab artists', [], ['dates']),
    ('beirut-art-center-bac', 123401, 'Beirut Art Center Association', 100000, '2015-02', None, None, 'education', 'restricted', 'More outreach, a new website and regional partnerships', [], ['start and end dates']),
    ('blanton-museum-of-art-austin', 142847, 'University of Texas Foundation', 10000, '2022-03', None, None, 'research', 'restricted', 'Travel for Blanton curators', [], ['start and end dates']),
    ('bronx-museum-of-the-arts-bronx', 118833, 'The Bronx Museum of the Arts', 500000, '2012-10', '2012-10', '2013-09', 'exhibition', 'restricted', "Sarah Sze's Triple Point for the US Pavilion, Venice 2013, with a publication and programmes", [], []),
    ('bronx-museum-of-the-arts-bronx', 117513, 'The Bronx Museum of the Arts', None, None, None, None, 'acquisition', 'restricted', 'Works for the collection for its 40th anniversary (40 Years, 40 Gifts)', [], ['amount', 'dates']),
    ('bronx-museum-of-the-arts-bronx', 130441, 'The Bronx Museum of the Arts', 200000, '2018-05', '2018-06', '2019-05', 'general', 'unknown', 'Purpose not shown in the index', [], ['purpose']),
    ('bronx-museum-of-the-arts-bronx', 131908, 'The Bronx Museum of the Arts', None, None, None, None, 'general', 'unrestricted', 'General support for its collection, exhibitions and education', [], ['amount', 'dates']),
    ('bam-new-york', 138918, 'The Brooklyn Academy of Music, Inc.', 1000000, None, None, None, 'general', 'unrestricted', 'General support', [], ['dates']),
    ('bam-new-york', 136190, 'The Brooklyn Academy of Music, Inc.', 200000, '2020-03', '2020-06', '2022-05', 'programme', 'restricted', 'Film and theatre programmes', [], []),
    ('bam-new-york', 128870, 'The Brooklyn Academy of Music, Inc.', None, None, None, None, 'programme', 'restricted', 'Diverse Voices, a series in the 2017 NEXT WAVE Festival', [], ['amount', 'dates']),
    ('bam-new-york', 115407, 'The Brooklyn Academy of Music, Inc.', 150000, None, None, None, 'festival', 'restricted', 'The ¡Sí Cuba! Festival', [], ['dates']),
    ('bam-new-york', 114543, 'The Brooklyn Academy of Music, Inc.', None, None, None, None, 'programme', 'restricted', 'Planning programmes for the new Richard B. Fisher Building (opened 2012)', [], ['amount', 'dates']),
    ('chisenhale-gallery', 143980, 'Chisenhale Gallery', 50000, '2022-08', None, None, 'education', 'restricted', 'Youth programmes on art and mental wellbeing', [], ['start and end dates']),
    ('chisenhale-gallery', 152645, 'Chisenhale Gallery', 50000, '2025-02', '2025-02', '2026-01', 'programme', 'restricted', 'Communities of Practice, artist-led peer groups', [], []),
    ('contemporary-image-collective-cairo', 106627, 'Cultural Association Sweden-Egypt (CASE)', None, None, None, None, 'programme', 'restricted', 'Education and art projects of the Contemporary Image Collective', [], ['amount', 'dates', 'whether CASE passed the money on in full'], 'case-sweden-egypt'),
    ('contemporary-image-collective-cairo', 109441, 'Contemporary Image Collective (CIC)', 120000, '2009-08', None, None, 'programme', 'restricted', 'An emerging Cairo space for training and exhibitions in film and photography', [], ['start and end dates']),
    ('contemporary-image-collective-cairo', 113961, 'Stiftelsen Contemporary Image Collective', 215000, '2011-11', '2011-11', '2013-10', 'programme', 'restricted', 'Programmes, exhibitions and training', [], []),
    ('contemporary-image-collective-cairo', 119050, 'Stiftelsen Contemporary Image Collective', 240000, '2013-11', '2013-11', '2015-10', 'programme', 'restricted', 'Programmes and training on photography and visual culture', [], []),
    ('contemporary-image-collective-cairo', 125467, 'Stiftelsen Contemporary Image Collective', 200000, '2015-12', None, '2017', 'institutional', 'restricted', 'Programmes, audience growth and organisational development', [], ['start date']),
    ('el-museo-del-barrio-new-york', 131906, 'Amigos del Museo del Barrio', 250000, '2019-07', None, None, 'general', 'unrestricted', 'General support ($200,000 in July 2019, $50,000 more in March 2020)', [], ['start and end dates']),
    ('el-museo-del-barrio-new-york', 139015, 'Amigos del Museo del Barrio', None, None, None, None, 'general', 'unrestricted', 'General support with core support for technical assistance', ['act'], ['amount', 'dates', "whether this is the America's Cultural Treasures grant"]),
    ('el-museo-del-barrio-new-york', 142993, 'Amigos del Museo del Barrio', 200000, '2025-02', None, None, 'exhibition', 'restricted', 'The Coco Fusco retrospective at MACBA, Barcelona, and El Museo', [], ['start and end dates']),
    ('el-museo-del-barrio-new-york', 121026, 'Amigos del Museo del Barrio', 550000, None, None, None, 'institutional', 'restricted', 'Transition under new leadership and a strategic plan with the DeVos Institute', [], ['dates']),
    ('el-museo-del-barrio-new-york', 120270, 'Amigos del Museo del Barrio', None, None, None, None, 'institutional', 'restricted', 'A strategic plan with the DeVos Institute, a press strategy and two exhibitions', [], ['amount', 'dates']),
    ('el-museo-del-barrio-new-york', 118886, 'Amigos del Museo del Barrio', None, None, None, None, 'exhibition', 'restricted', 'Its biennial The (S) Files 2013', [], ['amount', 'dates']),
    ('el-museo-del-barrio-new-york', 108523, 'Amigos del Museo del Barrio', None, None, None, None, 'institutional', 'restricted', 'More staff before the reopening after its renovation', [], ['amount', 'dates']),
    ('eyebeam-new-york', 137530, 'Eyebeam Atelier, Inc.', 150000, None, None, None, 'programme', 'restricted', 'Rapid Response for a Better Digital Future, support for artists', [], ['dates']),
    ('eyebeam-new-york', 139325, 'Eyebeam Atelier, Inc.', None, None, None, None, 'programme', 'restricted', 'Core support for the Rapid Response artist fellowship', [], ['amount', 'dates']),
    ('fokal-port-au-prince', 150430, 'Fondation Connaissance et Liberté – FOKAL', 1000000, None, None, None, 'humanitarian', 'restricted', 'Its humanitarian programme for rural communities and farmers; not a culture grant', [], ['dates']),
    ('iaia-museum-of-contemporary-native-arts-santa-fe', 139016, 'Institute of American Indian Arts', 1605000, '2021-02', '2021-01', '2024-12', 'general', 'unknown', 'Social Bond grant to the college that runs the museum; purpose not shown in the index', [], ['purpose', "whether it is the America's Cultural Treasures grant"]),
    ('iaia-museum-of-contemporary-native-arts-santa-fe', 133124, 'Institute of American Indian Arts', 160000, None, None, None, 'exhibition', 'restricted', 'The Indigenous Futurism Initiative, four exhibitions at the Museum of Contemporary Native Arts', [], ['dates']),
    ('iaia-museum-of-contemporary-native-arts-santa-fe', 145633, 'Institute of American Indian Arts', 175000, None, None, None, 'programme', 'restricted', "A residency at the 2024 Venice Biennale beside Jeffrey Gibson's US Pavilion", [], ['dates']),
    ('iaia-museum-of-contemporary-native-arts-santa-fe', 143277, 'Institute of American Indian Arts', 90000, '2022-08', '2022-07', '2023-06', 'programme', 'restricted', 'Its artist-in-residence programme', [], []),
    ('iaia-museum-of-contemporary-native-arts-santa-fe', 138843, 'Institute of American Indian Arts', 95000, '2020-11', '2020-12', None, 'programme', 'restricted', 'More places in its artist-in-residence programme', [], ['end date']),
    ('institute-of-contemporary-art-boston', 139283, 'The Institute of Contemporary Art', None, None, None, None, 'exhibition', 'restricted', "Simone Leigh at the US Pavilion, Venice 2022, the survey after it and Loophole of Retreat", [], ['amount', 'dates']),
    ('khoj-new-delhi', 112574, 'Khoj International Artists Association (Khoj)', 152000, None, None, None, 'programme', 'restricted', 'New media platforms for public dialogue on urban redevelopment', [], ['dates']),
    ('khoj-new-delhi', 148102, 'Khoj International Artists Association (Khoj)', 200000, '2025-07', '2025-08', '2026-07', 'institutional', 'unrestricted', 'BUILD support', ['build'], []),
    ('khoj-new-delhi', 103380, 'Triangle Arts Trust', 315000, '2006-11', '2006-12', '2008-11', 'programme', 'restricted', 'A digital network for artists in South Asia, run by Triangle, of which Khoj is a member', [], ['what share reached Khoj'], 'triangle-arts-trust'),
    ('mcnay-art-museum-san-antonio', 145284, 'McNay Art Museum', 650000, '2023-03', None, None, 'institutional', 'restricted', 'A new Curator of Latinx Art post ($400,000 in March 2023, $250,000 more in May 2024)', ['lam', 'cfe'], ['start and end dates']),
    ('museum-of-contemporary-art-chicago-mca', 145285, 'Museum of Contemporary Art Chicago', 650000, None, None, None, 'institutional', 'restricted', 'A new Director of Community Partnerships and Engagement post', ['lam'], ['dates']),
    ('museo-de-la-palabra-y-la-imagen-mupi', 122172, 'Fundación Museo de la Palabra y la Imagen', 100000, '2014-06', '2014-07', '2016-06', 'programme', 'restricted', "El Salvador's historical archives and new cultural spaces for young people", [], []),
    ('museo-de-la-palabra-y-la-imagen-mupi', 127504, 'Fundación Museo de la Palabra y la Imagen', 110000, '2017-02', '2017-01', '2018-03', 'research', 'restricted', 'Truth and justice for victims of grave rights violations, through legal action, forums and research', [], []),
    ('museo-de-la-palabra-y-la-imagen-mupi', 129132, 'Fundación Museo de la Palabra y la Imagen', 210000, None, None, None, 'programme', 'restricted', 'Justice for victims, youth leadership and historical memory through the arts', [], ['dates']),
    ('museo-de-la-palabra-y-la-imagen-mupi', 135521, 'Fundación Museo de la Palabra y la Imagen', 400000, '2020-03', '2020-04', '2023-03', 'programme', 'unknown', 'Purpose not shown in the index ($200,000 in March 2020, $200,000 more in February 2022)', [], ['purpose']),
    ('museo-de-la-palabra-y-la-imagen-mupi', 146445, 'Fundación Museo de la Palabra y la Imagen', 200000, '2023-04', '2023-04', '2025-03', 'programme', 'unknown', 'Purpose not shown in the index', [], ['purpose']),
    ('museo-de-la-palabra-y-la-imagen-mupi', 120640, 'Fundación Museo de la Palabra y la Imagen', None, None, None, None, 'education', 'restricted', 'School workshops, screenings and publications on the risks of undocumented migration', [], ['amount', 'dates']),
    ('museum-of-west-african-art-mowaa', 152284, 'Museum of West African Art Ltd/Gte', None, None, None, None, 'general', 'unknown', 'Purpose not shown in the index', [], ['amount', 'dates', 'purpose']),
    ('musee-national-picasso-paris', 144588, 'Musée National Picasso-Paris', 50000, '2022-12', None, None, 'exhibition', 'restricted', "The first French showing of the touring Faith Ringgold exhibition", [], ['start and end dates']),
    ('recess-brooklyn-new-york', 142410, 'Recess Activities, Inc.', 300000, '2022-01', None, None, 'general', 'unrestricted', 'General support ($200,000 in January 2022, then an increase)', [], ['start and end dates', 'date of the increase']),
    ('riwaq-biennale-ramallah', 111888, 'Riwaq: Centre for Architectural Conservation', 250000, '2009-11', '2009-10', '2011-09', 'general', 'unrestricted', 'General support for its work on architectural heritage', [], []),
    ('riwaq-biennale-ramallah', 116441, 'Riwaq: Centre for Architectural Conservation', 210000, '2012-03', '2012-01', '2013-09', 'festival', 'restricted', 'A residency, promotion of the 2012 Riwaq Biennale and organisational development', [], []),
    ('the-freedom-theatre', 113221, 'The Freedom Theatre', 90000, None, None, None, 'general', 'restricted', 'Operating and core costs, fundraising and training in acting and film', [], ['dates']),
    ('the-studio-museum-in-harlem', 151943, 'The Studio Museum in Harlem', 2000000, None, None, None, 'programme', 'restricted', 'A professional development programme for arts workers', [], ['dates']),
    ('the-studio-museum-in-harlem', 146167, 'The Studio Museum in Harlem', 1060000, '2023-07', '2023-05', None, 'education', 'restricted', 'Arts Leadership Praxis, training for mid-career curators and educators', [], ['end date']),
    ('the-studio-museum-in-harlem', 127402, 'The Studio Museum in Harlem', None, None, None, None, 'capital', 'unknown', 'General support and the renovation of its building', [], ['amount', 'dates', 'split between general support and building']),
    ('the-studio-museum-in-harlem', 126722, 'The Studio Museum in Harlem', None, None, None, None, 'general', 'unrestricted', 'General support with core support for institutional strengthening', [], ['amount', 'dates']),
    ('the-studio-museum-in-harlem', 125392, 'The Studio Museum in Harlem', 100000, '2015-09', '2015-09', '2016-08', 'general', 'unknown', 'Purpose not shown in the index', [], ['purpose']),
    ('the-studio-museum-in-harlem', 114195, 'The Studio Museum in Harlem', None, None, None, None, 'capital', 'restricted', 'A condition survey, appraisal and master plan for its expansion', [], ['amount', 'dates']),
    ('venice-biennale', 140725, 'Fondazione la Biennale di Venezia', 200000, '2021-08', '2021-09', '2022-12', 'exhibition', 'restricted', 'Artists from the Global South in the 59th International Art Exhibition', ['cfe'], []),
    ('venice-biennale', 124931, 'Fondazione la Biennale di Venezia', 250000, '2015-03', '2015-03', '2016-02', 'exhibition', 'restricted', "Works by African artists in All the World's Futures, the 56th Biennale", [], []),
    ('townhouse-gallery-cairo', 106626, 'Stiftelsen The Townhouse Foundation', 260000, '2008-02', '2008-01', None, 'general', 'unrestricted', 'General support for exhibitions, partnerships and outreach', [], ['end date']),
    ('townhouse-gallery-cairo', 108328, 'Stiftelsen The Townhouse Foundation', None, None, None, None, 'capital', 'restricted', 'A long lease on The Factory and the renovation of its spaces', [], ['amount', 'dates']),
    ('townhouse-gallery-cairo', 109444, 'Stiftelsen The Townhouse Foundation', None, None, None, None, 'capital', 'restricted', 'The purchase of The Factory, with general support', [], ['amount', 'dates', 'split between purchase and support']),
    ('townhouse-gallery-cairo', 116397, 'Stiftelsen The Townhouse Foundation', 240000, None, None, None, 'general', 'unrestricted', 'General support', [], ['dates']),
    ('townhouse-gallery-cairo', 119040, 'Stiftelsen The Townhouse Foundation', 124000, None, None, None, 'institutional', 'restricted', 'A new mission statement, management, board and programmes', [], ['dates']),
    ('townhouse-gallery-cairo', 122122, 'Stiftelsen The Townhouse Foundation', 170000, None, None, None, 'institutional', 'restricted', 'Its structure, funding sources, residency and the Rawabet theatre', [], ['dates']),
    ('townhouse-gallery-cairo', 123406, 'Stiftelsen The Townhouse Foundation', 250000, None, None, None, 'institutional', 'restricted', 'A history of the Townhouse, corporate partners, structure and staff', [], ['dates']),
    ('lagos-biennial-lagos', 152505, 'Akete Art Foundation', None, None, None, None, 'festival', 'restricted', 'Core support for the 5th Lagos Biennial', [], ['amount', 'dates']),
    ('museo-de-arte-contemporáneo-de-puerto-rico-san-juan', 142449, 'Museo De Arte Contemporaneo De Puerto Rico, Inc.', 208334, None, None, None, 'exhibition', 'restricted', 'The exhibition Puerto Rico Negrx, on Afro-Puerto Rican art', [], ['dates']),
    ('museo-de-arte-contemporáneo-de-puerto-rico-san-juan', 135915, 'Museo De Arte Contemporaneo De Puerto Rico, Inc.', None, None, None, None, 'general', 'unrestricted', 'General support', [], ['amount', 'dates']),
    ('rothko-chapel', 152320, 'Rothko Chapel', 50000, '2024-10', '2024-11', '2025-10', 'general', 'unrestricted', 'General support', [], []),
    ('rothko-chapel', 142357, 'Rothko Chapel', 50000, '2021-12', '2021-12', '2022-11', 'programme', 'restricted', 'Its 2021 symposium on civil rights', [], []),
    ('rothko-chapel', 138143, 'Rothko Chapel', 15000, '2020-09', '2020-09', '2021-08', 'programme', 'restricted', 'Its 2020 endowed lecture, with Charles Blow', [], []),
    ('sfmoma-san-francisco', 133475, 'San Francisco Museum of Modern Art', 200000, None, None, None, 'exhibition', 'restricted', 'Soft Power, an international exhibition with new commissions', [], ['dates']),
    ('detroit-institute-of-arts', 123128, "Foundation for Detroit's Future", 125000000, '2014', None, None, 'programme', 'restricted', "The Grand Bargain: paid to Detroit's pension systems, so that the museum's collection was not sold and passed to a charitable trust", [], ['payment schedule'], 'foundation-for-detroits-future'),
]
# Secondary evidence: grants or gifts outside the database (before 2006, or not found in it), kept apart.
SECONDARY = [
    ('john-f-kennedy-center-for-the-performing-arts', None, 'Kennedy Center', 5000000, '1960s', 'capital', 'Original construction', 'https://en.wikipedia.org/wiki/John_F._Kennedy_Center_for_the_Performing_Arts', ['year', 'whether committed or paid', 'primary source (Ford annual reports, Rockefeller Archive Center)']),
    ('daadgalerie-berlin', None, 'Ford Foundation programme (run by the foundation)', 3000000, '1963', 'programme', "A three-year programme for West Berlin's culture and education; $590,000 of it paid for artists and scholars to live in Berlin. The DAAD took the residencies over in 1965", 'https://en.wikipedia.org/wiki/DAAD_Artists-in-Berlin_Program', ['primary source (Ford Foundation Annual Report 1963, p. 49, as cited)']),
    ('alvin-ailey-american-dance-theater-new-york', None, 'Alvin Ailey American Dance Theater', 300000, '1990', 'capital', 'A grant at the opening of its new headquarters, matched in part by Philip Morris', 'https://www.nytimes.com/1990/06/14/arts/ailey-dance-company-receives-grant.html', ['grant date', 'purpose beyond the headquarters context']),
    ('el-museo-del-barrio-new-york', None, 'El Museo del Barrio', 4000000, '2020-10', 'general', "America's Cultural Treasures grant, over four years, announced 22 October 2020 as from the Ford Foundation and partners", 'https://www.artealdia.com/News/EL-MUSEO-DEL-BARRIO-RECEIVES-4-MILLION-AMERICA-S-CULTURAL-TREASURES-INITIATIVE-GRANT-FROM-THE-FORD-FOUNDATION-AND-PARTNERS', ["Ford's share of the pooled grant"]),
    ('bam-new-york', None, 'BAM', 5400000, None, 'aggregate', 'Total of IRS-reported Ford grants as compiled by Impala; years not given', 'https://impala.digital/public/profiles/11-2201344', ['years covered', 'which grants the total holds']),
]

# ---- Corrections to the published ties (verdicts in data/influence_review.json) ----
# cid -> fields to set. A summary says what is documented; checked_missing says what is not.
FIX = {
    '2479fa4c65': {'summary': "Britto's website names the Ford Foundation among its partners. No Ford grant to Britto appears in the foundation's database since 2006.",
                   'checked_missing': "Ford funded Triangle Arts Trust's South Asian artists' network (2006 to 2008), of which Britto is a member; no grant to Britto and no onward payment is documented.",
                   'kinds': ['money']},
    'ae763a212a': {'checked_missing': "No grant to Vasl appears in Ford's database since 2006. Ford funded Triangle Arts Trust's South Asian network, of which Vasl is a member, and no onward payment is documented."},
    '24abc17bc6': {'summary': "The 2025 impact report lists \"the Ford Foundation with the Austin City Art Fund\" in the $25,000 to $99,999 band.",
                   'checked_missing': "The split between the two names is not known. Ford's database shows one grant for the Blanton since 2006, $10,000 in 2022 to the University of Texas Foundation for curators' travel."},
    'b8bc19c18c': {'summary': "Received $4 million over four years from America's Cultural Treasures, announced 22 October 2020 as a grant of the Ford Foundation and its partners.",
                   'checked_missing': "The Ford Foundation's own share of the pooled grant is not known. The grant is unrestricted, so no exhibition is tied to it."},
    '0b68e74288': {'summary': "Ford's database lists a $1,605,000 grant to the Institute of American Indian Arts, the college that runs the museum, for 2021 to 2024.",
                   'date': '2021-02', 'check': 'source', 'checked_source': DB + 'institute-of-american-indian-arts-139016',
                   'checked_missing': "Not known: whether this is the America's Cultural Treasures grant Wikipedia names, and the grant's purpose."},
    'd3c8f81283': {'summary': "The ICA lists the Ford Foundation as a supporter of the Leadership in Art Museums programme, which four foundations fund.",
                   'checked_missing': "Not known: whether the ICA's own Leadership in Art Museums grant came from Ford. Each funder paid its own grantees."},
    '61d148c518': {'summary': "Gave $650,000 for a new Curator of Latinx Art post through the Leadership in Art Museums initiative: $400,000 in March 2023, $250,000 more in May 2024.",
                   'kinds': ['programme'], 'date': '2023-03', 'check': 'source', 'checked_source': DB + 'mcnay-art-museum-145284'},
    'e160dd6836': {'summary': "Listed among the supporters of the US Finca Vigía Foundation, which works on the house's preservation. No payment from that foundation to the museum is tied to Ford's gift.",
                   'via': 'Finca Vigía Foundation', 'checked_missing': "What the Ford gift paid for, and when, is not known."},
    '19f0ac4d21': {'summary': "The director's post is endowed by the Ford Foundation: Thelma Golden is the Ford Foundation Director and Chief Curator.",
                   'extra_sources': ['https://www.studiomuseum.org/press/ford-foundation-endows-position-of-director-and-chief-curator'],
                   'checked_missing': "The amount and date of the endowment gift are not known."},
    'cccddf763c': {'checked_missing': "The 2023 report gives no amount. Ford's database shows $50,000 approved in December 2022 for the Faith Ringgold exhibition, likely the same gift."},
    'd753fd9ac5': {'checked_missing': "Ford's database shows $50,000 approved in August 2022 for youth programmes on art and mental wellbeing, likely the same grant as the £40,430 in the accounts; it is counted once."},
    '760ce780cc': {'checked_missing': "No Ford Foundation grant to PICA appears in the foundation's database. IRS-based listings show the unrelated Ford Family Foundation of Oregon as a large PICA funder."},
    'e8601dad5a': {'checked_missing': "The amount is not known. Ford's database shows earlier grants to the Biennale: $250,000 in 2015 and $200,000 in 2021."},
    '1ad33e2ae0': {'checked_missing': "The years are not stated. Ford's database shows $250,000 general support (2009 to 2011) and $210,000 for a residency and the 2012 Riwaq Biennale (2012 to 2013)."},
    '28afd4b575': {'checked_missing': "The page checked does not give the year of the gift, and no primary source (Ford annual reports or the Rockefeller Archive Center) was read."},
    '9e5a9fe745': {'checked_missing': "Years and amounts are not known. A 2004 article is the only source, and no grant appears in Ford's database since 2006."},
    'abbf9fa707': {'checked_missing': "What Ford's money pays for at FOKAL is not known. The one grant found in Ford's database ($1M) is for rural humanitarian work, not the cultural centre."},
    'e9075c248e': {'checked_missing': "The size and terms of the guarantee are not known. Ford's database lists programme grants to the Fundación Museo de la Palabra y la Imagen from 2014."},
    '42029631e5': {'checked_missing': "The page checked does not give Ford's share of the $20 million; the database lists a grant to Museum of West African Art Ltd/Gte with no amount shown."},
}
# Candidates never reviewed: a verdict each.
NEW = {
    '3257d2afe7': {'kinds': ['programme'], 'summary': "LagosPhoto, the festival AAF runs, names the Ford Foundation among its principal sponsors on its \"Festival 2025\" page.", 'date': '2025', 'check': 'record',
                   'checked_missing': "The page does not say which edition it covers."},
    '09bcad925b': {'drop': 'the same tie as 3257d2afe7'},
    'cd7e4fee5d': {'drop': 'the same tie as another kept entry for this space (371970781e)'},
    'f91ff2f97f': {'kinds': ['building'], 'summary': "Gave $300,000, which a Philip Morris gift helped match, when Ailey's new headquarters opened in June 1990.", 'date': '1990-06', 'check': 'record',
                   'checked_missing': "The grant's date and terms are not known; the New York Times report of 14 June 1990 is the source."},
    'd22f2456e3': {'kinds': ['money'], 'summary': "Named among donors in the library's 2009-10 annual report overview.", 'date': '2009', 'check': 'record', 'checked_missing': "The amount and purpose are not known."},
    'b51699c632': {'drop': "the grants are entered one by one from Ford's database (data/ford_audit/grants.json)"},
    '7083af85f5': {'drop': 'the same grants, entered from the database'},
    '0de001cd7a': {'kinds': ['programme'], 'ended': True, 'date': '1963',
                   'summary': "Began a three-year West Berlin programme in 1963 with $3 million; $590,000 paid for artists and scholars to live in Berlin. The DAAD took the residencies over in 1965.",
                   'check': 'source-partly', 'checked_source': 'https://en.wikipedia.org/wiki/DAAD_Artists-in-Berlin_Program',
                   'checked_missing': "The Ford Foundation Annual Report 1963 (p. 49), which Wikipedia cites, was not read."},
    '3586965890': {'drop': 'the same tie as 0de001cd7a'},
    '7308fbe201': {'drop': 'the same tie as another kept entry for this space (3e82cd2926)'},
    '0cec9697a4': {'drop': 'the same tie as another kept entry for this space (4565f59833)'},
    '9b2f787f49': {'kinds': ['money'], 'summary': "Gave $25,000 or more in the year to 2025, in the Chairman's Circle.", 'date': '2025', 'check': 'record',
                   'checked_missing': "The exact sum is not known. Ford's database shows $50,000 general support approved in October 2024, likely the same gift."},
    'abe4d47d8c': None,   # placeholder for LUM (cid computed at run time)
}
PARKED_SETTLED = {'76ae57f365': 'replaced by the grants in Ford\'s database (data/ford_audit/grants.json); the logo sentence is no longer in the record',
                  'f88e6c4268': 'moved to 0de001cd7a, the current sentence, with a corrected summary',
                  '027a8eabdc': 'a drop; settled with f88e6c4268'}

# ---- Record text (institutions.json) ----
RECORD_EDITS = [
    ('chisenhale-gallery', 'funding', 'Ford, Terra, Asymmetry, Freelands and Mondriaan funds.', 'Ford Foundation, Terra, Asymmetry, Freelands and Mondriaan funds.'),
    ('pica-portland', 'funding', 'City of Portland, Warhol, Ford, Meyer Trust and Kinsman foundations;', 'City of Portland, the Ford Foundation, the Warhol, Meyer Trust and Kinsman foundations;'),
    ('venice-biennale', 'funding', '2026 donors include Getty, Ford, Batia and Idan Ofer', '2026 donors include Getty, the Ford Foundation, Batia and Idan Ofer'),
    ('museo-de-arte-contemporáneo-de-puerto-rico-san-juan', 'funding', 'Mellon, Ford, Luce', 'Mellon, Ford Foundation, Luce'),
    ('fokal-port-au-prince', 'funding', 'Kellogg, Ford and Citi-CAF fund it', 'Kellogg, the Ford Foundation and Citi-CAF fund it'),
    ('riwaq-biennale-ramallah', 'funding', 'British Council CPF, Ford, Open Society', 'British Council CPF, Ford Foundation, Open Society'),
    ('bronx-museum-of-the-arts-bronx', 'funding', 'Deutsche Bank Americas Foundation, Ford, Warhol and Luce foundations.', 'Deutsche Bank Americas Foundation, the Ford Foundation, the Warhol and Luce foundations.'),
    ('lagos-biennial-lagos', 'funding', 'Funded by Terra and Ford.', 'The Terra Foundation and the Ford Foundation fund it.'),
    ('eyebeam-new-york', 'funding', 'funded by Atlantic, Ford, Jerome and Arison Arts foundations, the NEA', 'funded by the Ford Foundation, the Atlantic, Jerome and Arison Arts foundations, the NEA'),
    ('lugar-de-la-memoria-la-tolerancia-y-la-inclusion-social-lum', 'funding', 'Small grants came from the Gerda Henkel and Ford foundations and', 'Small grants came from the Gerda Henkel Foundation, the Ford Foundation and'),
    # A US$ figure in the shown style, since the money map split "$775,000" at its comma and showed "$775".
    ('contemporary-image-collective-cairo', 'funding', 'Ford Foundation grants of $775,000 in all from 2009 to 2017', 'Ford Foundation grants of US$775K in all from 2009 to 2017'),
]
# National Museum Lagos: the ministry said in 2013 it would sign a memorandum with the foundation; no grant followed, and the
# $600,000 Ford grant of 2017 went to the Lagos State Government for a different museum. The funding line and the funder
# link no longer name Ford as a funder; the details keep the 2013 report and the not-related note.
RECORD_EDITS.append(('national-museum-lagos-lagos', 'funding', ' A Ford Foundation refit stalled.', ' A 2013 plan to renew it with outside money was not carried out.'))
UNLINK = [('national-museum-lagos-lagos', 'Ford Foundation')]
WHY_FROM_WATCH = ['sfmoma-san-francisco', 'venice-biennale', 'lugar-de-la-memoria-la-tolerancia-y-la-inclusion-social-lum']


def load(p):
    return json.load(open(os.path.join(ROOT, p)))


def dump(p, d, compact=False):
    with open(os.path.join(ROOT, p), 'w') as f:
        json.dump(d, f, ensure_ascii=False, **({'separators': (',', ':')} if compact else {'indent': 1}))
        if not compact:
            f.write('\n')


def grant_url(grantee, num):
    slug = re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', grantee.lower().replace('’', '').replace("'", ''))).strip('-')
    return f'{DB}{slug}-{num}'


def status(end):
    if not end:
        return 'unknown'
    return 'active' if end >= '2026-12' else 'historical'


def build_grants(recs):
    byid = {r['id']: r for r in recs}
    rows = []
    for g in G:
        space, num, grantee, amt, appr, start, end, cls, restr, purpose, progs, unknown = g[:12]
        via = g[12] if len(g) > 12 else None
        r = byid.get(space, {})
        url = grant_url(grantee, num)
        if num == 123128:
            url = DB + 'foundation-for-detroits-future-123128'
        conf = 'high' if amt is not None and appr else ('medium' if amt is not None or appr else 'low')
        rows.append({
            'grant_id': f'FF-{num}', 'funder_legal_name': 'Ford Foundation', 'grantee_legal_name': grantee,
            'space': space, 'space_name': r.get('name'), 'recipient_city': r.get('city'), 'recipient_country': r.get('country'),
            'activity_location': ('Barcelona and New York' if num == 142993 else 'Venice' if num in (118833, 145633, 139283) else r.get('city')),
            'programme': [PROGRAMMES[p][0] for p in progs], 'office': None,
            'amount': amt, 'currency': 'USD' if amt is not None else None, 'amount_type': 'awarded' if amt is not None else None,
            'approved': appr, 'start': start, 'end': end, 'status': status(end),
            'class': cls, 'restriction': restr, 'purpose': purpose,
            'channel': 'intermediary' if via else 'direct', 'via': INTERMEDIARIES[via][0] if via else None,
            'source': url, 'read_via': 'search index of the grant page', 'independent_sources': [],
            'verified': VERIFIED, 'confidence': conf,
            'unknown': ['awarding office', 'amount paid'] + list(unknown),
        })
    for space, _, grantee, amt, when, cls, purpose, src, unknown in SECONDARY:
        rows.append({
            'grant_id': 'SEC-' + hashlib.sha1(f'{space}|{when}|{amt}'.encode()).hexdigest()[:8], 'funder_legal_name': 'Ford Foundation',
            'grantee_legal_name': grantee, 'space': space, 'space_name': byid.get(space, {}).get('name'),
            'recipient_city': byid.get(space, {}).get('city'), 'recipient_country': byid.get(space, {}).get('country'),
            'activity_location': byid.get(space, {}).get('city'), 'programme': ["America's Cultural Treasures"] if 'Cultural Treasures' in purpose else [],
            'office': None, 'amount': amt, 'currency': 'USD', 'amount_type': 'aggregate' if cls == 'aggregate' else ('committed' if 'partners' in purpose else 'reported'),
            'approved': when, 'start': None, 'end': None, 'status': 'historical' if when and when[:4] < '2020' else 'unknown',
            'class': cls, 'restriction': 'unrestricted' if 'Cultural Treasures' in purpose else 'unknown', 'purpose': purpose,
            'channel': 'pooled' if 'partners' in purpose else 'direct', 'via': None, 'source': src, 'read_via': 'secondary source',
            'independent_sources': [], 'verified': VERIFIED, 'confidence': 'low' if 'wikipedia' in src else 'medium', 'unknown': unknown,
        })
    return rows


def stats(rows):
    """Totals that count each grant once: database grants only, direct only, known amounts only; pooled, aggregate,
    intermediary and secondary rows are reported apart, never summed in."""
    direct = [r for r in rows if r['grant_id'].startswith('FF-') and r['channel'] == 'direct']
    known = [r['amount'] for r in direct if r['amount'] is not None]
    culture = [r for r in direct if r['class'] != 'humanitarian']
    ck = [r['amount'] for r in culture if r['amount'] is not None]
    by_country = {}
    for r in culture:
        c = r['recipient_country'] or 'unknown'
        b = by_country.setdefault(c, {'grants': 0, 'documented_usd': 0, 'unknown_amounts': 0})
        b['grants'] += 1
        if r['amount'] is None:
            b['unknown_amounts'] += 1
        else:
            b['documented_usd'] += r['amount']
    by_class = {}
    for r in culture:
        b = by_class.setdefault(r['class'], {'grants': 0, 'documented_usd': 0})
        b['grants'] += 1; b['documented_usd'] += r['amount'] or 0
    return {
        'about': 'Computed by tools/ford_audit.py from grants.json. "Culture" leaves out the one humanitarian grant (FOKAL). Unknown amounts are counted apart and never as zero. Pooled, aggregate, intermediary and secondary rows are listed apart and not summed.',
        'database_grants_direct': len(direct), 'database_grants_direct_culture': len(culture),
        'unique_recipients_culture': len({r['grantee_legal_name'] for r in culture}),
        'unique_spaces_culture': len({r['space'] for r in culture}),
        'documented_usd_culture': sum(ck), 'grants_with_amount_culture': len(ck), 'grants_without_amount_culture': len(culture) - len(ck),
        'median_grant_usd_culture': statistics.median(ck) if ck else None,
        'documented_usd_all_direct': sum(known),
        'by_country': dict(sorted(by_country.items(), key=lambda kv: -kv[1]['documented_usd'])),
        'by_class': by_class,
        'kept_apart': [{'grant_id': r['grant_id'], 'space': r['space'], 'amount': r['amount'], 'why': r['channel'] if r['channel'] != 'direct' else r['read_via']}
                       for r in rows if r not in direct],
        'funding_dependence': 'Not computed: no recipient income for the matching years was gathered in this audit.',
    }


def relationships(rows, inf_ford):
    nodes, edges = [], []
    def node(i, t, label, **kw):
        nodes.append({'id': i, 'type': t, 'label': label, **kw})
    node('wealth:ford-motor-shares', 'historical_wealth', 'Ford Motor Company shares', period='1936-1974')
    node('foundation:ford', 'foundation', 'Ford Foundation')
    node('hq:ford', 'headquarters', '320 East 43rd Street, New York', city='New York', period='1968-')
    for reg, city in OFFICES:
        node('office:' + re.sub(r'\W+', '-', reg.lower()), 'regional_office', reg, city=city)
    for k, (label, desc, src) in PROGRAMMES.items():
        node('programme:' + k, 'programme', label, note=desc, sources=src)
    for k, (label, city, co) in INTERMEDIARIES.items():
        node('intermediary:' + k, 'intermediary', label, city=city, country=co)
    node('person:darren-walker', 'individual', 'Darren Walker', role='President, Ford Foundation (2013-2025)')
    edges.append({'from': 'wealth:ford-motor-shares', 'to': 'foundation:ford', 'type': 'historical_origin', 'period': '1936-1974',
                  'note': 'The endowment was built on Ford Motor shares, sold from the 1956 public offering to 1974. It now comes from the endowment\'s own investments.',
                  'source': 'https://en.wikipedia.org/wiki/Ford_Foundation', 'verification': 'secondary'})
    edges.append({'from': 'foundation:ford', 'to': 'hq:ford', 'type': 'administrative', 'period': '1968-', 'source': 'https://en.wikipedia.org/wiki/Ford_Foundation', 'verification': 'secondary'})
    for reg, _ in OFFICES:
        edges.append({'from': 'foundation:ford', 'to': 'office:' + re.sub(r'\W+', '-', reg.lower()), 'type': 'administrative', 'period': None,
                      'source': 'https://www.fordfoundation.org/work/our-grants/grants-database', 'verification': 'source'})
    spaces = set()
    for r in rows:
        spaces.add(r['space'])
        proj = 'project:' + r['grant_id']
        node(proj, 'funded_project', r['purpose'], grant_id=r['grant_id'], cls=r['class'], location=r['activity_location'])
        src_node = 'foundation:ford'
        if r['channel'] == 'intermediary':
            ik = 'intermediary:' + next(k for k, v in INTERMEDIARIES.items() if v[0] == r['via'])
            edges.append({'from': 'foundation:ford', 'to': ik, 'type': 'financial', 'amount': r['amount'], 'currency': r['currency'],
                          'period': r['approved'], 'grant_id': r['grant_id'], 'source': r['source'], 'verification': r['confidence']})
            # No financial edge on to the space: the onward transfer is not documented. A programme edge says what it was for.
            edges.append({'from': ik, 'to': 'space:' + r['space'], 'type': 'programme', 'note': 'onward payment not documented',
                          'period': r['approved'], 'source': r['source'], 'verification': 'undocumented_transfer'})
            continue
        for p in r['programme']:
            pk = next((k for k, v in PROGRAMMES.items() if v[0] == p), None)
            if pk:
                edges.append({'from': 'programme:' + pk, 'to': proj, 'type': 'programme', 'period': r['approved'], 'source': r['source'], 'verification': r['confidence']})
        edges.append({'from': src_node, 'to': 'space:' + r['space'], 'type': 'pooled_financial' if r['channel'] == 'pooled' else 'financial',
                      'amount': r['amount'], 'currency': r['currency'], 'amount_type': r['amount_type'], 'period': r['approved'] or None,
                      'awarding_office': 'unknown', 'grant_id': r['grant_id'], 'restriction': r['restriction'], 'source': r['source'], 'verification': r['confidence']})
        edges.append({'from': 'space:' + r['space'], 'to': proj, 'type': 'programme', 'period': r['approved'], 'source': r['source'], 'verification': r['confidence']})
    # Non-financial ties from the ledger: names, recognition, governance.
    for t in inf_ford['ties']:
        spaces.add(t['space'])
        if 'status' in t['kinds']:
            edges.append({'from': 'space:' + t['space'], 'to': 'foundation:ford', 'type': 'recognition', 'period': t.get('date'),
                          'note': t['summary'], 'source': t.get('checked_source'), 'verification': t.get('check')})
            edges.append({'from': 'person:darren-walker', 'to': 'space:' + t['space'], 'type': 'governance_appearance', 'period': t.get('date'),
                          'note': 'accepted the award as the foundation\'s president', 'source': t.get('checked_source'), 'verification': t.get('check')})
        if 'name' in t['kinds']:
            edges.append({'from': 'foundation:ford', 'to': 'space:' + t['space'], 'type': 'naming', 'period': t.get('date'),
                          'note': t['summary'], 'source': t.get('checked_source'), 'verification': t.get('check')})
    byid = {r['id']: r for r in load('institutions.json')}
    for s in sorted(spaces):
        r = byid.get(s, {})
        node('space:' + s, 'recipient', r.get('name') or s, city=r.get('city'), country=r.get('country'), lat=r.get('lat'), lon=r.get('lon'))
    return {'about': 'Directed, dated, typed network of the Ford Foundation\'s documented relationships. Edge types: historical_origin, administrative, programme, financial, pooled_financial, recognition, naming, governance_appearance. An intermediary is joined to a space only by a programme edge marked undocumented_transfer: money is not drawn through it. Shared funding between two spaces is not an edge.',
            'nodes': nodes, 'edges': edges}


def evidence(rows):
    out = []
    for r in rows:
        out.append({'source': r['source'], 'kind': 'Ford Foundation grants database' if r['grant_id'].startswith('FF-') else 'secondary',
                    'read_via': r['read_via'], 'supports': f"{r['grant_id']} {r['grantee_legal_name']}: {r['purpose']}",
                    'space': r['space'], 'verified': VERIFIED, 'confidence': r['confidence']})
    extra = [
        ('https://projects.propublica.org/nonprofits/api/v2/organizations/131684331.json', 'IRS Form 990-PF (ProPublica)', 'Total assets $16,791,366,964 (2023), $17,484,692,219 (2024); grants paid $607,405,678 (2023), $770,674,415 (2024)'),
        ('https://fordfoundation.org/the-latest/news-additional-pages/faqs-america-s-cultural-treasures', 'Ford Foundation announcement', "America's Cultural Treasures: 20 national grantees and seven regional funds"),
        ('https://www.insidephilanthropy.com/home/2020-9-30-behind-fords-bold-effort-to-back-arts-groups-serving-communities-of-color', 'Independent reporting', "America's Cultural Treasures first-round grants are unrestricted, over four years"),
        ('https://www.fordfoundation.org/news-and-stories/news-and-press/news/alice-l-walton-foundation-ford-foundation-mellon-foundation-and-pilot-house-philanthropy-announce-investments-for-more-diverse-leadership-in-art-museums', 'Ford Foundation announcement', 'Leadership in Art Museums, May 2023'),
        ('https://www.philanthropy.com/article/few-people-of-color-lead-in-art-museums-can-philanthropy-change-that', 'Independent reporting', 'Leadership in Art Museums: 19 museums, about $3M from each funder, most grants $650,000'),
        ('https://nonprofitquarterly.org/2014/07/07/the-foundation-tally-of-detroit-s-unprecedented-grand-bargain/', 'Independent reporting', 'Grand Bargain: Ford Foundation $125 million'),
        ('https://www.studiomuseum.org/press/ford-foundation-endows-position-of-director-and-chief-curator', 'Recipient announcement', "Ford endows the Studio Museum's director post"),
        ('https://www.fordfoundation.org/work/our-grants/awarded-grants/grants-database-faqs', 'Ford Foundation FAQ', 'The database covers grants since 2006; annual reports cover 1950-2012; archives 1936-2006 are at the Rockefeller Archive Center'),
        ('https://www.fec.gov/data/committee/C00046474/?cycle=2024', 'FEC', 'Ford Motor Company Civic Action Fund: a company PAC, not the foundation'),
    ]
    for u, k, s in extra:
        out.append({'source': u, 'kind': k, 'read_via': 'fetched or search excerpt', 'supports': s, 'space': '', 'verified': VERIFIED, 'confidence': 'high' if 'IRS' in k else 'medium'})
    return out


def apply_review(cands):
    rv = load('data/influence_review.json')
    byc = {c['cid']: c for c in cands}
    lum = [c for c in cands if c['funder'] == 'ford' and c['space'].startswith('lugar-de-la-memoria')]
    new = dict(NEW); new.pop('abe4d47d8c')
    for c in lum:
        if 'Jáuregui' in c['text']:
            new[c['cid']] = {'kinds': ['programme'], 'summary': "Supports LUM's research project on the Jáuregui family and the community of Soras, Ayacucho (LUM Memoria 2023).", 'date': '2023', 'check': 'record',
                             'checked_missing': "The amount and dates are not known; no grant to LUM was found in Ford's database."}
        else:
            new.setdefault(c['cid'], {'drop': 'the same tie as the research project entry'})
    # CIC's funding line (reworded to US$775K) and the lines the record edits name the foundation in: reviewed here.
    for c in cands:
        if c['funder'] != 'ford' or c['cid'] in rv or c['cid'] in new:
            continue
        if c['space'] == 'contemporary-image-collective-cairo':
            new[c['cid']] = {'drop': "the grants are entered one by one from Ford's database (data/ford_audit/grants.json)"}
        elif c['field'] == 'funding':
            new[c['cid']] = {'drop': 'the short funding line repeats the record\'s detailed line or the grants entered from the database'}
    changed = []
    for cid, v in FIX.items():
        assert cid in rv, cid
        before = dict(rv[cid]); rv[cid].update(v); changed.append({'cid': cid, 'before': before, 'after': rv[cid]})
    for cid, v in new.items():
        if cid not in byc:
            print('warning: candidate not found', cid); continue
        changed.append({'cid': cid, 'before': rv.get(cid), 'after': v}); rv[cid] = v
    dump('data/influence_review.json', rv)
    un = load('data/influence_review_unmatched.json')
    for k in PARKED_SETTLED:
        if k in un:
            changed.append({'cid': k, 'before': un[k]['verdict'], 'after': {'settled': PARKED_SETTLED[k]}}); del un[k]
    dump('data/influence_review_unmatched.json', un)
    return changed


def rekey(old, new, rec_changes):
    """The record edits reword sentences other funders' verdicts are keyed to (Bloomberg at the Bronx Museum, Walmart at
    MAC Puerto Rico). Each such verdict moves to the reworded sentence: same record, field and funder, the closest by
    difflib and at least 70% alike. tools/rekey_influence_review.py does this for wider rewrites; this covers only the
    fields edited here, so no other verdict is touched."""
    import difflib
    rv = load('data/influence_review.json')
    edited = {(c['id'], c['field']) for c in rec_changes}
    newc = {c['cid'] for c in new}
    moves = []
    for o in old:
        if (o['space'], o['field']) not in edited or o['cid'] not in rv or o['cid'] in newc:
            continue
        cand = [n for n in new if n['space'] == o['space'] and n['field'] == o['field'] and n['funder'] == o['funder'] and n['cid'] not in rv]
        best = max(cand, key=lambda n: difflib.SequenceMatcher(None, o['text'], n['text']).ratio(), default=None)
        if best and difflib.SequenceMatcher(None, o['text'], best['text']).ratio() >= 0.7:
            rv[best['cid']] = rv.pop(o['cid'])
            moves.append({'cid': o['cid'], 'moved_to': best['cid'], 'funder': o['funder'], 'before': o['text'], 'after': best['text']})
        elif rv[o['cid']].get('drop'):
            # A drop whose sentence the edit removed (a why_flagged line that repeated the funding list): nothing to keep.
            moves.append({'cid': o['cid'], 'removed': rv.pop(o['cid']), 'funder': o['funder'], 'before': o['text']})
        else:
            print('warning: no reworded sentence for', o['cid'], o['funder'], o['space'])
    dump('data/influence_review.json', rv)
    return moves


def apply_found(rows):
    """One researched entry per database grant, on the space's ledger, with the grant's fields for the record to show."""
    found = load('data/influence_found.json')
    keep = [x for x in found.get('ford', []) if x.get('run') != 'ford-audit']
    by = {}
    for r in rows:
        if not r['grant_id'].startswith('FF-'):
            continue
        # No "An amount not shown" opener and no "purpose not shown in the index" (user, 19 Dec 2026, slop check of the funder
        # card): a grant with no amount is "A grant", one with no purpose ends at its dates.
        amt = f"${r['amount']:,}" if r['amount'] is not None else 'A grant'
        when = ''
        if r['start'] and r['end']:
            when = f", {r['start']} to {r['end']}"
        elif r['approved']:
            when = f", approved {r['approved']}"
        via = f" to {r['via']}" if r['via'] else (f" to {r['grantee_legal_name']}" if r['grantee_legal_name'] != (r['space_name'] or '') else '')
        purpose = re.sub(r';? ?purpose not shown in the index', '', r['purpose'], flags=re.I).strip()
        # The first letter is lowered only for a common word: "Simone Leigh at the US Pavilion" and "Diverse Voices" keep it.
        words = purpose.split(' ', 2)
        if purpose and not (len(words) > 1 and words[1][:1].isupper()):
            purpose = purpose[0].lower() + purpose[1:]
        summary = f"{amt}{via}{when}: {purpose}." if purpose else f"{amt}{via}{when}."
        kinds = ['building'] if r['class'] == 'capital' else ['programme'] if r['class'] in ('exhibition', 'festival', 'programme', 'education', 'research') else ['money']
        if r['via']:
            kinds = ['money']   # paid to another body: nothing documented came with it at the space (and no Power lens entry)
        e = {'kinds': kinds, 'summary': summary, 'date': r['approved'] or '', 'source': r['source'], 'ended': r['status'] == 'historical',
             'grant': {k: r[k] for k in ('grant_id', 'grantee_legal_name', 'amount', 'currency', 'amount_type', 'approved', 'start', 'end', 'status',
                                         'class', 'restriction', 'programme', 'channel', 'via', 'read_via', 'confidence', 'unknown')}}
        by.setdefault(r['space'], {'space': r['space'], 'space_name': r['space_name'], 'city': r['recipient_city'], 'run': 'ford-audit', 'entries': []})['entries'].append(e)
    found['ford'] = keep + list(by.values())
    dump('data/influence_found.json', found)


def apply_sender():
    s = load('data/influence_senders.json')
    before = json.loads(json.dumps(s['ford']))
    s['ford']['made_from'] = ("Chartered in 1936 by Edsel Ford and Henry Ford and endowed with Ford Motor Company shares, which it sold from the 1956 public offering to 1974. "
                              "Its grants are now paid from the returns on its own invested endowment. It is independent of the company, and every tie here is the foundation's.")
    fig = s['ford'].get('figures', {})
    fig.pop('political', None)   # the Ford Motor Company Civic Action Fund is the company's PAC, not the foundation's
    cul = fig.get('culture', {})
    cul['largest_gift'] = {'text': '$2,000,000 to the Studio Museum in Harlem for a professional development programme, in the Ford Foundation grants database',
                           'amount': 2000000.0, 'currency': 'USD', 'source': grant_url('The Studio Museum in Harlem', 151943)}
    fig['culture'] = cul
    s['ford']['figures'] = fig
    facts = [f for f in s['ford'].get('facts', []) if f.get('kind') != 'scale']
    facts.insert(0, {'kind': 'scale', 'text': 'The Ford Foundation reported total assets of $17,484,692,219 at the end of 2024 and $770,674,415 in grants paid that year, in its Form 990-PF.',
                     'date': '2024', 'source': 'https://projects.propublica.org/nonprofits/api/v2/organizations/131684331.json'})
    s['ford']['facts'] = facts
    dump('data/influence_senders.json', s)
    return {'before': before, 'after': s['ford']}


def apply_profile():
    p = load('data/funder_profiles.json')
    ch = []
    for k, v in p.items():
        if k in ('ford', 'fordgrantstomuseum') and isinstance(v, dict) and 'sold between 1955 and 1974' in v.get('money', ''):
            b = v['money']; v['money'] = b.replace('sold between 1955 and 1974', 'sold from the 1956 public offering to 1974'); ch.append({'key': k, 'before': b, 'after': v['money']})
    dump('data/funder_profiles.json', p)
    return ch


def apply_records():
    path = os.path.join(ROOT, 'institutions.json')
    raw = open(path, encoding='utf-8').read()
    recs = json.loads(raw)
    byid = {r['id']: r for r in recs}
    ch = []
    for sid, field, old, new in RECORD_EDITS:
        r = byid[sid]; v = r.get(field) or ''
        if new in v:
            continue
        assert old in v, (sid, old)
        r[field] = v.replace(old, new); ch.append({'id': sid, 'field': field, 'before': v, 'after': r[field]})
    for sid, name in UNLINK:
        r = byid[sid]; fl = r.get('funder_links') or []
        if any(l.get('funder') == name for l in fl):
            ch.append({'id': sid, 'field': 'funder_links', 'before': fl, 'after': [l for l in fl if l.get('funder') != name]})
            r['funder_links'] = [l for l in fl if l.get('funder') != name]
    for sid in WHY_FROM_WATCH:
        r = byid[sid]
        if r.get('why_flagged') and r.get('why_flagged') != r.get('watch') and ('Ford' in r['why_flagged'] or r['why_flagged'] == r.get('funding')):
            ch.append({'id': sid, 'field': 'why_flagged', 'before': r['why_flagged'], 'after': r['watch']}); r['why_flagged'] = r['watch']
    if ch:
        # Written as tools/clean_data.py writes the file, so the diff holds only the lines changed.
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(recs, f, indent=2, ensure_ascii=True)
            if raw.endswith('\n'):
                f.write('\n')
        os.replace(path + '.tmp', path)
    return ch, recs


def write_csv(path, rows, cols):
    with open(os.path.join(OUT, path), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore')
        w.writeheader()
        for r in rows:
            w.writerow({k: ('; '.join(map(str, r[k])) if isinstance(r.get(k), list) else r.get(k)) for k in cols})


def main():
    os.makedirs(OUT, exist_ok=True)
    import importlib.util
    spec = importlib.util.spec_from_file_location('bi', os.path.join(ROOT, 'tools', 'build_influence.py'))
    bi = importlib.util.module_from_spec(spec); spec.loader.exec_module(bi)
    old_cands = bi.find_candidates(load('institutions.json'))
    rec_changes, recs = apply_records()
    rows = build_grants(recs)
    # Candidates are rebuilt first, so new sentences (the regex now reads "Fundación Ford") have ids to review.
    cands = bi.find_candidates(recs)
    review_changes = rekey(old_cands, cands, rec_changes) + apply_review(cands)
    apply_found(rows)
    sender = apply_sender()
    prof = apply_profile()
    json.dump({'entities': ENTITIES, 'offices': [{'region': r, 'city': c} for r, c in OFFICES],
               'intermediaries': [{'id': k, 'name': v[0], 'city': v[1], 'country': v[2]} for k, v in INTERMEDIARIES.items()],
               'programmes': [{'id': k, 'name': v[0], 'note': v[1], 'sources': v[2]} for k, v in PROGRAMMES.items()]},
              open(os.path.join(OUT, 'entities.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(rows, open(os.path.join(OUT, 'grants.json'), 'w'), ensure_ascii=False, indent=1)
    write_csv('grants.csv', rows, ['grant_id', 'funder_legal_name', 'grantee_legal_name', 'space', 'space_name', 'recipient_city', 'recipient_country',
                                   'activity_location', 'programme', 'office', 'amount', 'currency', 'amount_type', 'approved', 'start', 'end', 'status',
                                   'class', 'restriction', 'purpose', 'channel', 'via', 'source', 'read_via', 'verified', 'confidence', 'unknown'])
    ev = evidence(rows)
    write_csv('evidence_register.csv', ev, ['source', 'kind', 'read_via', 'supports', 'space', 'verified', 'confidence'])
    st = stats(rows)
    json.dump(st, open(os.path.join(OUT, 'stats.json'), 'w'), ensure_ascii=False, indent=1)
    orig = json.load(open(os.path.join(OUT, 'original', 'influence_ford.json')))
    json.dump(relationships(rows, orig), open(os.path.join(OUT, 'relationships.json'), 'w'), ensure_ascii=False, indent=1)
    # A second run finds the record edits already made: the log keeps the first run's before and after.
    prev_path = os.path.join(OUT, 'record_changes.json')
    if os.path.exists(prev_path):
        prev = json.load(open(prev_path))
        rec_changes = rec_changes or prev.get('records', [])
        review_changes = review_changes if len(review_changes) >= len(prev.get('review', [])) else prev['review']
        prof = prof or prev.get('profiles', [])
    json.dump({'records': rec_changes, 'review': review_changes, 'sender': sender, 'profiles': prof},
              open(os.path.join(OUT, 'record_changes.json'), 'w'), ensure_ascii=False, indent=1)
    print(f"{len(rows)} grant rows ({st['database_grants_direct']} direct from the database), {len(rec_changes)} record fields, {len(review_changes)} verdicts changed")
    print(f"culture: {st['database_grants_direct_culture']} grants to {st['unique_recipients_culture']} recipients, ${st['documented_usd_culture']:,} documented, median ${st['median_grant_usd_culture']:,.0f}, {st['grants_without_amount_culture']} with no amount")


def build_layer():
    """Rebuild assets/influence.json touching only what this audit changed. The committed candidates file was built from
    older record text, and a full rebuild (build_influence.py) would also drop about 70 verdicts of other funders whose
    sentences have since been reworded (Lauder's among them), which is the editor's to settle with
    tools/rekey_influence_review.py, not this audit's. So the committed candidates are kept, except the Ford ones and those
    in the record fields edited here, which are taken fresh from the records. Run: python3 -I tools/ford_audit.py --layer"""
    import importlib.util, subprocess
    spec = importlib.util.spec_from_file_location('bi', os.path.join(ROOT, 'tools', 'build_influence.py'))
    bi = importlib.util.module_from_spec(spec); spec.loader.exec_module(bi)
    committed = json.loads(subprocess.run(['git', 'show', 'HEAD:data/influence_candidates.json'], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    edits = json.load(open(os.path.join(OUT, 'record_changes.json')))['records']
    touched = {(c['id'], c['field']) for c in edits}
    fresh = bi.find_candidates(load('institutions.json'))
    take = lambda c: c['funder'] == 'ford' or (c['space'], c['field']) in touched
    merged = [c for c in committed if not take(c)] + [c for c in fresh if take(c)]
    merged.sort(key=lambda c: (c['funder'], c['space'], c['field']))
    dump('data/influence_candidates.json', merged)
    bi.build_layer(merged)


def update_link_counts():
    """After build_influence.py: the "Named on N atlas records" count the money maps print for the Ford Foundation was a
    snapshot (8). It becomes the number of spaces with a documented Ford Foundation tie that did not come through another
    body. Run: python3 -I tools/ford_audit.py --links"""
    inf = load('assets/influence.json')
    f = next(x for x in inf['funders'] if x['key'] == 'ford')
    n = len({t['space'] for t in f['ties'] if not t.get('via')})
    path = os.path.join(ROOT, 'institutions.json'); recs = json.load(open(path, encoding='utf-8'))
    hit = 0
    for r in recs:
        for l in r.get('funder_links') or []:
            if l.get('funder') == 'Ford Foundation' and l.get('institutions') != n:
                l['institutions'] = n; hit += 1
    with open(path + '.tmp', 'w', encoding='utf-8') as fh:
        json.dump(recs, fh, indent=2, ensure_ascii=True)
    os.replace(path + '.tmp', path)
    print(f'Ford Foundation funder links set to {n} spaces on {hit} records')


if __name__ == '__main__':
    import sys
    update_link_counts() if '--links' in sys.argv else build_layer() if '--layer' in sys.argv else main()
