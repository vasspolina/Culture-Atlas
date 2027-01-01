"""Builds assets/hq.json: the headquarters of the funders and the offices of the people the funding map names.
Pins are city-level; `addr` is the publicly listed head-office address, given only where it is well known.
Keys match the funder keys in assets/money-maps.json (field 5 of a node); people are keyed `person:<name>`."""
import json, os
C = {  # city: (lat, lon)
 'New York':(40.7128,-74.0060),'London':(51.5074,-0.1278),'Manchester':(53.4808,-2.2426),'Amsterdam':(52.3676,4.9041),
 'The Hague':(52.0705,4.3007),'Copenhagen':(55.6761,12.5683),'Edinburgh':(55.9533,-3.1883),'Zurich':(47.3769,8.5417),
 'Ottawa':(45.4215,-75.6972),'Washington':(38.9072,-77.0369),'Munich':(48.1351,11.5820),'Frankfurt':(50.1109,8.6821),
 'Berlin':(52.5200,13.4050),'Paris':(48.8566,2.3522),'Vienna':(48.2082,16.3738),'Charlotte':(35.2271,-80.8431),
 'Toronto':(43.6532,-79.3832),'Bilbao':(43.2630,-2.9350),'Barcelona':(41.3874,2.1686),'Rome':(41.9028,12.4964),
 'San Ramon':(37.7800,-121.9800),'Wichita':(37.6872,-97.3301),'Seoul':(37.5665,126.9780),'Tokyo':(35.6762,139.6503),
 'Los Angeles':(34.0522,-118.2437),'Doha':(25.2854,51.5310),'Beirut':(33.8938,35.5018),'Lausanne':(46.5197,6.6323),
 'Sacramento':(38.5816,-121.4944),'Warsaw':(52.2297,21.0122),'Wellington':(-41.2866,174.7756),'Melbourne':(-37.8136,144.9631),
 'Sydney':(-33.8688,151.2093),'Rio de Janeiro':(-22.9068,-43.1729),'São Paulo':(-23.5505,-46.6333),'Auckland':(-36.8485,174.7633),
 'Belfast':(54.5973,-5.9301),'Brussels':(50.8503,4.3517),'Turin':(45.0703,7.6869),'Wolfsburg':(52.4227,10.7865),
 'Utrecht':(52.0907,5.1214),'Düsseldorf':(51.2277,6.7735),'Marseille':(43.2965,5.3698),'Dublin':(53.3498,-6.2603),
 'Courbevoie':(48.8973,2.2565),'Medellín':(6.2442,-75.5812),'Athens':(37.9838,23.7275),'Vancouver':(49.2827,-123.1207),
 'Victoria':(48.4284,-123.3656),'Much Hadham':(51.8667,0.0833),'Chicago':(41.8781,-87.6298),'Seattle':(47.6062,-122.3321),
 'Stamford':(41.0534,-73.5387),'Miami':(25.7617,-80.1918),'Columbus':(39.9612,-82.9988),'Cambridge':(42.3736,-71.1097),
 'Oslo':(59.9139,10.7522),'Neuilly-sur-Seine':(48.8846,2.2686),'Annandale-on-Hudson':(42.0207,-73.9115),
}
# key: (name, kind, city, country, address or None)
ORG = {
 'bloomberg':('Bloomberg Philanthropies','corp','New York','United States',None),
 'andywarhol':('Andy Warhol Foundation','found','New York','United States','65 Bleecker Street'),
 'artscouncilengland|United Kingdom':('Arts Council England','gov','Manchester','United Kingdom','The Hive, 49 Lever Street'),
 'artscouncilengland|UK':('Arts Council England','gov','Manchester','United Kingdom','The Hive, 49 Lever Street'),
 'nysca':('New York State Council on the Arts','gov','New York','United States',None),
 'mellon':('Mellon Foundation','found','New York','United States','140 East 62nd Street'),
 'nationalendowmentforarts':('National Endowment for the Arts','gov','Washington','United States','400 7th Street SW'),
 'mondriaan':('Mondriaan Fund','gov','Amsterdam','Netherlands',None),
 'bankofamerica':('Bank of America','corp','Charlotte','United States','100 North Tryon Street'),
 'canadacouncilforarts|Canada':('Canada Council for the Arts','gov','Ottawa','Canada','150 Elgin Street'),
 'ford':('Ford Foundation','found','New York','United States','320 East 43rd Street'),
 'princeclaus':('Prince Claus Fund','found','Amsterdam','Netherlands',None),
 'art':('Art Fund','found','London','United Kingdom',None),
 'garfieldweston':('Garfield Weston Foundation','found','London','United Kingdom',None),
 'prohelvetia':('Pro Helvetia','gov','Zurich','Switzerland','Hirschengraben 22'),
 'augustinusfonden':('Augustinus Fonden','found','Copenhagen','Denmark',None),
 'creativescotland':('Creative Scotland','gov','Edinburgh','United Kingdom','Waverley Gate, 2-4 Waterloo Place'),
 'bp':('BP','corp','London','United Kingdom',"1 St James's Square"),
 'nycdepartmentofculturalaffairs':('NYC Department of Cultural Affairs','gov','New York','United States',None),
 'nycdepartmentofculturalaffairs|United States':('NYC Department of Cultural Affairs','gov','New York','United States',None),
 'right:koch':('Koch Industries','corp','Wichita','United States','4111 East 37th Street North'),
 'federalgovernmentcommissionerforculture|Germany':('Federal Government Commissioner for Culture','gov','Berlin','Germany',None),
 'henrymoore':('Henry Moore Foundation','found','Much Hadham','United Kingdom',None),
 'vriendenloterij':('VriendenLoterij','corp','Amsterdam','Netherlands',None),
 'goetheinstitut':('Goethe-Institut','gov','Munich','Germany','Oskar-von-Miller-Ring 18'),
 'bailliegifford':('Baillie Gifford','corp','Edinburgh','United Kingdom',None),
 'bcartscouncil|Canada':('BC Arts Council','gov','Victoria','Canada',None),
 'bbva':('BBVA','corp','Bilbao','Spain',None),
 'afac':('Arab Fund for Arts and Culture (AFAC)','found','Beirut','Lebanon',None),
 'chevron':('Chevron','corp','San Ramon','United States','6001 Bollinger Canyon Road'),
 'luce':('Henry Luce Foundation','found','New York','United States',None),
 'ammodo':('Ammodo','found','Amsterdam','Netherlands',None),
 'creativeaustralia':('Creative Australia','gov','Sydney','Australia',None),
 'ministredelaculture|France':('Ministère de la Culture','gov','Paris','France',None),
 'cityofvancouver|Canada':('City of Vancouver','gov','Vancouver','Canada',None),
 'dorotheum':('Dorotheum','corp','Vienna','Austria',None),
 'doen':('DOEN Foundation','found','Amsterdam','Netherlands',None),
 'erste':('ERSTE Foundation','found','Vienna','Austria',None),
 'rbc':('RBC','corp','Toronto','Canada','200 Bay Street'),
 'institutfranais':('Institut français','gov','Paris','France',None),
 'imls':('Institute of Museum and Library Services','gov','Washington','United States',"955 L'Enfant Plaza North SW"),
 'shell':('Shell','corp','The Hague','Netherlands','Carel van Bylandtlaan 30'),
 'nycarlsberg':('Ny Carlsberg Foundation','found','Copenhagen','Denmark',None),
 'bmw':('BMW','corp','Munich','Germany','Petuelring 130'),
 'hsbc':('HSBC','corp','London','United Kingdom','8 Canada Square'),
 'ubs':('UBS','corp','Zurich','Switzerland','Bahnhofstrasse 45'),
 'artscouncil|Ireland':('The Arts Council of Ireland','gov','Dublin','Ireland',None),
 'artscouncilofireland|Ireland':('The Arts Council of Ireland','gov','Dublin','Ireland',None),
 'wolfson':('Wolfson Foundation','found','London','United Kingdom',None),
 'blavatnikfamily':('Blavatnik Family Foundation','found','New York','United States',None),
 'samsung':('Samsung','corp','Seoul','South Korea',None),
 'loterieromande':('Loterie Romande','corp','Lausanne','Switzerland',None),
 'californiaartscouncil|United States':('California Arts Council','gov','Sacramento','United States',None),
 'trianglenetwork':('Triangle Network','found','London','United Kingdom',None),
 'europeancultural':('European Cultural Foundation','found','Amsterdam','Netherlands',None),
 'polishministryofculture|Poland':('Polish Ministry of Culture','gov','Warsaw','Poland',None),
 'creativenewzealand':('Creative New Zealand','gov','Wellington','New Zealand',None),
 'opensociety':('Open Society Foundations','found','New York','United States','224 West 57th Street'),
 'creativevictoria':('Creative Victoria','gov','Melbourne','Australia',None),
 'ianpotter':('Ian Potter Foundation','found','Melbourne','Australia',None),
 'petrobras':('Petrobras','corp','Rio de Janeiro','Brazil',None),
 'bmo':('BMO','corp','Toronto','Canada',None),
 'qatarmuseums':('Qatar Museums','gov','Doha','Qatar',None),
 'aucklandcouncil|New Zealand':('Auckland Council','gov','Auckland','New Zealand',None),
 'arpels':('Van Cleef & Arpels','corp','Paris','France','22 Place Vendôme'),
 'ajuntamentdebarcelona':('Ajuntament de Barcelona','gov','Barcelona','Spain',None),
 'artscouncilni|UK':('Arts Council of Northern Ireland','gov','Belfast','United Kingdom',None),
 'esmefairbairn':('Esmée Fairbairn Foundation','found','London','United Kingdom',None),
 'deutschebank':('Deutsche Bank','corp','Frankfurt','Germany','Taunusanlage 12'),
 'citi':('Citi','corp','New York','United States','388 Greenwich Street'),
 'flemishcommunity':('Flemish Community','gov','Brussels','Belgium',None),
 'elephanttrust':('Elephant Trust','found','London','United Kingdom',None),
 'christies':("Christie's",'corp','London','United Kingdom',None),
 'hyundaimotor':('Hyundai Motor','corp','Seoul','South Korea',None),
 'hyundai':('Hyundai','corp','Seoul','South Korea',None),
 'uniqlo':('UNIQLO (Fast Retailing)','corp','Tokyo','Japan',None),
 'getty':('Getty','found','Los Angeles','United States','1200 Getty Center Drive'),
 'freelands':('Freelands Foundation','found','London','United Kingdom',None),
 'lavazza':('Lavazza','corp','Turin','Italy',None),
 'ita':('Itaú','corp','São Paulo','Brazil',None),
 'lvmhlouisvuitton':('LVMH','corp','Paris','France','22 Avenue Montaigne'),
 'chanel':('Chanel','corp','Neuilly-sur-Seine','France',None),
 'volkswagen':('Volkswagen','corp','Wolfsburg','Germany','Berliner Ring 2'),
 'stavrosniarchos':('Stavros Niarchos Foundation','found','Athens','Greece',None),
 'vsbfonds':('VSBfonds','found','Utrecht','Netherlands',None),
 'kunststiftungnrw':('Kunststiftung NRW','found','Düsseldorf','Germany',None),
 'rgionsud':('Région Sud','gov','Marseille','France',None),
 'italianministryofculture|Italy':('Italian Ministry of Culture','gov','Rome','Italy',None),
 'foyle':('Foyle Foundation','found','London','United Kingdom',None),
 'ontarioartscouncil|Canada':('Ontario Arts Council','gov','Toronto','Canada',None),
 'creatensw':('Create NSW','gov','Sydney','Australia',None),
 'totalenergies':('TotalEnergies','corp','Courbevoie','France',None),
 'cityofcopenhagen|Denmark':('City of Copenhagen','gov','Copenhagen','Denmark',None),
 'bancolombia':('Bancolombia','corp','Medellín','Colombia',None),
 'ako':('AKO Foundation','found','London','United Kingdom',None),
 'pritzkerfamily':('Pritzker family (Hyatt)','found','Chicago','United States','150 North Riverside Plaza'),
 'right:griffin':('Citadel (Ken Griffin)','corp','Miami','United States',None),
 'right:cohen':('Point72 (Steven Cohen)','corp','Stamford','United States',None),
}
# people: name -> (association, city, country, address)
PEOPLE = {
 'Leon Black':('Apollo Global Management, co-founder','New York','United States','9 West 57th Street'),
 'Thomas Pritzker':('Hyatt Hotels, executive chairman','Chicago','United States','150 North Riverside Plaza'),
 'Ronald Lauder':('Estée Lauder Companies','New York','United States','767 Fifth Avenue'),
 'Glenn Dubin':('Highbridge Capital Management, co-founder','New York','United States',None),
 'Les Wexner':('Wexner Foundation / L Brands','Columbus','United States',None),
 'Bill Gates':('Gates Foundation','Seattle','United States','500 5th Avenue North'),
 'Joi Ito':('MIT Media Lab (former director)','Cambridge','United States',None),
 'Martin Nowak':('Harvard University','Cambridge','United States',None),
 'Elisa New':('Harvard University','Cambridge','United States',None),
 'Leon Botstein':('Bard College','Annandale-on-Hudson','United States',None),
 'Reid Hoffman':('Greylock Partners','Menlo Park' if False else 'San Ramon','United States',None),
 'Jack Lang':('Institut du monde arabe (former president)','Paris','France',None),
 'Crown Princess Mette-Marit':('The Royal Palace','Oslo','Norway',None),
}
del PEOPLE['Reid Hoffman']  # Greylock office not confirmed; left off rather than guessed
out = {}
for k, (n, kind, city, ctry, addr) in ORG.items():
    lat, lon = C[city]; out[k] = {'n': n, 'k': kind, 'c': city, 'co': ctry, 'lat': lat, 'lon': lon, **({'a': addr} if addr else {})}
people = {}
for n, (assoc, city, ctry, addr) in PEOPLE.items():
    lat, lon = C[city]; people[n] = {'n': n, 'w': assoc, 'c': city, 'co': ctry, 'lat': lat, 'lon': lon, **({'a': addr} if addr else {})}
# Funder notes: what the funder says about why it gives to culture, with the page it rests on. Shown as the Note row of the
# funder's record (assets/hq-detail.js). Keep each to what the source states.
NOTES = {
 'opensociety': (
  "George Soros's grant-making network, named after Karl Popper's idea of the open society; it spent $1.2 billion in 2024, "
  "almost $700 million of it in grants, and $24.2 billion since it began (Devex). Its arts giving began in the Soros Center "
  "for Contemporary Art, opened in Budapest in 1985 as a documentation centre, and grew from 1992 into a network of about "
  "twenty Soros Centers for Contemporary Art across Central and Eastern Europe, the former Soviet Union and Central Asia "
  "(Budapest, Prague, Warsaw, Moscow, Kyiv, Sarajevo, Almaty and others), which ran exhibitions, catalogues and training "
  "before being spun off as independent organisations in 1999 and 2000. The foundation's stated reason is that art and "
  "culture carry open-society values and shape public attitudes, yet get too little recognition and money from governments, "
  "so its Arts and Culture Program set out to build an independent, innovative arts sector and to change cultural policy "
  "where states controlled culture; its culture team today puts it as art being an essential driver of social change. "
  "Later programmes followed the same line: the Documentary Photography Project and its Moving Walls shows, the Soros Arts "
  "Fellowship for socially engaged artists (from 2018; $100,000 unrestricted to each of 18 fellows in 2023), a $15 million "
  "four-year initiative from 2019 to speed the restitution of African objects after France's Sarr-Savoy report, and a "
  "$180,000 grant in 2024 to The Africa Institute in Sharjah for a fellowship on African heritage and repatriation. Critics, "
  "among them Octavian Esanu (\u201cthe managed avant-garde\u201d) and Aaron Moulton (\u201cThe Influencing Machine\u201d), read "
  "the centres as having set a Western-facing agenda for post-socialist art. Alexander Soros took control in June 2023; the "
  "network then cut about 40 per cent of its staff, closed offices from Kampala to Almaty and folded its programmes into "
  "four areas (climate justice, equity, expression, justice). National foundations in the network (Kosova Foundation for "
  "Open Society, the Open Society Initiative for West Africa, FOKAL in Haiti, the Mongolian Foundation for an Open Society) "
  "are counted here under the one network; several were closed or given a final package in 2024.",
  "https://www.e-flux.com/directory/203562/open-society-foundations"),
}
for k, (note, src) in NOTES.items():
    out[k]['w'] = note; out[k]['s'] = src
here = os.path.dirname(os.path.abspath(__file__))
# Funders researched against public sources (tools/hq_extra.json): each carries its source page in `s`.
extra = json.load(open(os.path.join(here, 'hq_extra.json')))
# Their `w` is the researcher's working note ('Label read as the local council'), kept in the file but not published.
for k, v in extra.items():
    out.setdefault(k, {f: x for f, x in v.items() if f != 'w'})
# Offices keyed to an older spelling of a funding line take today's keys from tools/hq_aliases.json ({office: [funding keys]};
# `drop` lists offices that repeat another office). An office no funding line names is left off the map: its record would be empty.
aliases = json.load(open(os.path.join(here, 'hq_aliases.json')))
for k in aliases.pop('drop', []): out.pop(k, None)
for k, ks in aliases.items():
    if k in out and ks: out[k]['also'] = ks
maps = json.load(open(os.path.join(here, '..', 'assets', 'money-maps.json')))
lines = [n for r in maps for n in r['nodes'] if len(n) > 5 and n[5]]
# The records name one body in several ways ('City of Marseille' for the Ville de Marseille, "Italy's culture ministry" for the
# Ministero della Cultura). tools/funder_same_body.json lists those wordings by country ('*' for any): {office: {country: [wording]}}.
# A plain 'Ministry of Culture' is listed only where one national ministry carries the name. Checked by hand, 26 Dec 2026.
same = json.load(open(os.path.join(here, 'funder_same_body.json')))
worded = {(c, w.lower()): k for k, d in same.items() for c, ws in d.items() for w in ws}
taken = {x for k, o in out.items() for x in (k, *o.get('also', []))}
for r in maps:
    for n in r['nodes']:
        if len(n) < 6 or not n[5] or n[1] == 'link' or n[5] in taken: continue
        k = worded.get((r['co'], n[0].lower())) or worded.get(('*', n[0].lower()))
        if k in out: out[k].setdefault('also', []).append(n[5]); taken.add(n[5])
used = {n[5] for n in lines}
# An office whose keys no line uses also takes the keys of the lines that spell its name ('LINZ AG' and 'Linz AG').
by_name = {}
for n in lines: by_name.setdefault(n[0].lower(), set()).add(n[5])
for k, o in out.items():
    if not ({k, *o.get('also', [])} & used) and o['n'].lower() in by_name: o['also'] = o.get('also', []) + sorted(by_name[o['n'].lower()])
# A researched funder profile (data/funder_profiles.json, tools/funder_profiles.py) gives the official name, the street address
# and a better source than the register scraper an office was first placed from. The city stays the office's: a profile that
# moves the seat is checked by hand, since the pin's coordinates come with the city. It runs after the lines are matched to
# offices by name: six offices ('Canton of Zurich', 'LINZ AG') lost their funding lines when the official name came first.
prof_path = os.path.join(here, '..', 'data', 'funder_profiles.json')
for k, p in (json.load(open(prof_path)) if os.path.exists(prof_path) else {}).items():
    o = out.get(k)
    if not o or p.get('wrong_match'): continue
    if p.get('name'): o['n'] = p['name']
    if p.get('address') and (not o.get('c') or p.get('city', o.get('c')) == o.get('c')): o['a'] = p['address']
    if p.get('sources'): o['s'] = p['sources'][0]
    # The name a reader knows it by, or the body that gives in its name ('Steven & Alexandra Cohen Foundation'): the page lists
    # it with the other spellings and finds the museum's sentence by it.
    if p.get('short') and p['short'] != p.get('name'): o['sn'] = p['short']
    # The researcher's kind over the one guessed from the name: a person is labelled as one, not as the company the line named.
    if p.get('kind') == 'person': o['kindLabel'] = 'Individual donor'; o['k'] = 'found'
    elif p.get('kind') in ('gov', 'corp', 'found'): o['k'] = p['kind']
# An office whose funding lines are hedge funds or investors ('priv' in tools/build_money_maps.py, from 17 Nov 2026) takes that
# group too, so its record and its dot say the same as the money map; the group is decided there, by name, not here.
priv = {n[5] for n in lines if n[1] == 'priv'}
for k, o in out.items():
    if {k, *o.get('also', [])} & priv: o['k'] = 'priv'
# tools/hq_keep.json: bodies the editor asked to see on the map though no museum's funding line names them (state media and
# friendship institutes, 1 Jan 2027). Each has a researched profile, so its record is not empty.
keep = set(json.load(open(os.path.join(here, 'hq_keep.json'))))
unused = sorted(k for k, o in out.items() if k not in keep and not ({k, *o.get('also', [])} & used))
for k in unused: del out[k]
print(len(unused), 'offices no funding line names, left off')
json.dump({'org': out, 'people': people}, open(os.path.join(here, '..', 'assets', 'hq.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'organisations,', len(people), 'people')
# The spaces with a money map: one or more funders whose head office is on record. A record's Money map button is offered
# only for these. A space whose funders have no
# office drew its own pin and a funder's name beside it, nothing that shows where the money comes from.
office = {k for k, o in out.items() for k in (k, *o.get('also', []))}
ids = sorted({r['id'] for r in json.load(open(os.path.join(here, '..', 'assets', 'money-maps.json')))
              for n in r['nodes'] if n[1] in ('gov', 'corp', 'found', 'priv') and len(n) > 5 and n[5] in office})
with open(os.path.join(here, '..', 'assets', 'money-ids.js'), 'w') as fh:
    fh.write('// Written by tools/build_hq.py: the spaces whose funders have a head office on the money map.\n')
    fh.write('window.ATLAS_MONEY_IDS = new Set(' + json.dumps(ids, ensure_ascii=False, separators=(',', ':')) + ');\n')
print(len(ids), 'spaces with a money map')
