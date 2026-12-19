"""Fondazione Giorgio Cini: the former Benedictine monastery of San Giorgio Maggiore, Venice.

The monastery block south of the church: the Manica Lunga, the monks' long dormitory (Giovanni and Andrea Buora,
early 1500s); the Cypress Cloister beside it (Buora, about 1516 to 1540); Longhena's library wing (1641 onwards)
between that cloister and the Palladian cloister (begun to Palladio's design in 1579, finished in the 1600s); the long
south range closing both; Palladio's refectory (1560 to 1562), which runs south from the middle; and the three-storey
range on the water to the west. The church of San Giorgio Maggiore, its campanile and the buildings north of the church
are separate and left out.

Sources: OpenStreetMap's building parts for the monastery (way 138800498, Wikidata Q3320338), whose outlines are good and
are kept here in metres; the Commons photograph taken from the campanile looking south-west over the Cypress Cloister
(Manica Lunga on the left, library wing on the right, refectory rising behind), and a view of the island from the San
Marco campanile showing the west range on the water. The record's pin (45.42903, 12.34495) lies on the 1950s building
about 130 m east of the cloisters, not on the monastery.

Heights: OpenStreetMap's own (south range 14, refectory 20, library wing 17, cloister walks 12 to 13, west range 14 to
16 m) checked against the photographs; the Manica Lunga is drawn as one gabled range 16.5 m wide, eaves about 12 m and
ridge 16 m (estimated: OSM splits it into two overlapping strips). Roof heights are estimates for low Venetian pitches.
No dimension here is published apart from the outlines.

Frame: `along` runs NNE (bearing 19) with the Manica Lunga, from the south range towards the lagoon; `out` runs ESE,
so the Palladian cloister lies at out -60..-21, the Cypress Cloister at out -8..32, the Manica Lunga at out 33..49.
"""


def draw(h):
    s = h.site(19, 45.42900, 12.34330)
    P = h.part

    def r(pts):
        return s.ring(pts)

    p = [
        # Manica Lunga, the dormitory, and its north head
        P(s.box(-42.8, 81.4, 32.6, 49.2), 0, 16, 4, 'gabled'),
        P(s.box(81.4, 86.6, 32.7, 49.2), 0, 15, 1.5, 'hipped'),
        # Longhena's library wing between the cloisters
        P(s.box(-31.0, 12.5, -17.6, -7.7), 0, 18, 2.5, 'gabled'),
        # south range across both cloisters, and Palladio's refectory south of it
        P(r([(-31.5, 38.2), (-42.7, 38.1), (-41.8, -71.4), (-30.5, -71.3)]), 0, 15, 2.5, 'gabled'),
        P(s.box(-83.1, -31.0, -17.0, -4.1), 0, 20, 3, 'hipped'),
        P(s.box(-53.1, -42.2, -25.6, -16.8), 0, 13, 3, 'hipped'),
        # Cypress Cloister: south walk, north range
        P(s.box(-31.0, -26.6, -8.0, 32.6), 0, 12, 1.5, 'skillion'),
        P(r([(14.7, 6.5), (14.3, 32.5), (7.4, 32.5), (7.8, 6.5)]), 0, 15, 2, 'gabled'),
        P(r([(7.8, 6.5), (8.1, -7.7), (11.6, -7.7), (11.2, 6.5)]), 0, 15, 1.5, 'skillion'),
        P(r([(15.4, -6.6), (15.1, 6.5), (11.2, 6.5), (11.6, -6.5)]), 0, 13),
        # Palladian cloister: east, south, west and north walks
        P(r([(7.4, -21.5), (9.9, -17.4), (-31.0, -17.6), (-26.0, -21.6)]), 0, 13, 2.5, 'skillion'),
        P(r([(-30.5, -65.5), (-25.9, -60.5), (-26.0, -21.6), (-31.0, -17.6)]), 0, 13, 2.5, 'skillion'),
        P(r([(-30.5, -65.5), (10.3, -65.6), (7.6, -60.4), (-25.9, -60.5)]), 0, 13, 2.5, 'skillion'),
        P(r([(7.8, -65.6), (12.8, -65.6), (12.5, -17.3), (7.4, -17.4)]), 0, 13, 2.5, 'gabled'),
        # small blocks between the Palladian cloister and the church
        P(r([(17.6, -30.8), (10.0, -30.8), (10.2, -49.9), (17.8, -49.8)]), 0, 13, 4, 'skillion'),
        P(r([(24.0, -49.7), (23.8, -38.9), (14.8, -39.0), (15.0, -49.7)]), 0, 11, 2, 'gabled'),
        P(s.box(17.1, 24.0, -52.2, -49.7), 0, 4.6),
        P(s.box(10.1, 17.1, -55.1, -48.0), 0, 11, 2, 'hipped'),
        # west range on the water, its south end and the wing along the canal
        P(s.box(-18.3, 0.2, -74.8, -65.6), 0, 16, 2, 'hipped'),
        P(r([(14.2, -87.8), (13.8, -65.6), (3.1, -65.6), (3.5, -75.8), (-20.2, -78.3), (-19.1, -92.8)]), 0, 14, 2.5, 'gabled'),
        P(r([(-20.2, -78.3), (-25.8, -78.8), (-26.0, -71.9), (-22.2, -71.8), (-22.2, -65.8), (-42.5, -65.8),
             (-42.4, -76.9), (-19.1, -92.8)]), 0, 15, 2.5, 'hipped'),
        P(s.box(-25.9, -22.6, -75.3, -71.9), 0, 8),
        P(r([(-53.4, -41.0), (-64.2, -41.4), (-64.2, -44.5), (-92.3, -26.6), (-100.8, -39.7), (-53.0, -69.8)]), 0, 12, 3, 'gabled'),
        P(s.box(-53.1, -42.0, -64.9, -60.7), 5, 8, 1, 'gabled'),
    ]

    o = r([(86.6, 32.7), (86.6, 49.2), (-42.8, 49.2), (-42.5, -4.1), (-83.1, -4.1), (-83.1, -17.0), (-53.2, -16.9),
           (-53.1, -25.6), (-42.2, -25.5), (-42.5, -60.7), (-53.2, -60.9), (-53.4, -41.0), (-64.2, -41.4),
           (-64.2, -44.5), (-92.3, -26.6), (-100.8, -39.7), (-53.0, -69.8), (-53.1, -64.9), (-42.5, -64.8),
           (-42.4, -76.9), (-19.1, -92.8), (14.2, -87.8), (13.7, -65.5), (17.1, -55.1), (17.1, -52.2), (24.0, -52.1),
           (23.9, -38.9), (17.7, -38.9), (17.6, -30.8), (14.7, -30.8), (15.4, -6.6), (14.7, 6.5), (14.3, 32.5),
           (81.4, 32.7)])

    # two cloisters side by side, the library between, the Manica Lunga to the east, the refectory to the south
    mark = [
        '.........##',
        '.........##',
        '###########',
        '#...#....##',
        '#...#....##',
        '#...#....##',
        '###########',
        '###########',
        '....##.....',
        '....##.....',
        '....##.....',
    ]
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
