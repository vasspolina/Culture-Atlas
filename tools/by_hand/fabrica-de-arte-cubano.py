"""Fábrica de Arte Cubano, Calle 26 and Calle 11, Vedado, Havana (built about 1910 as an industrial plant; later the
El Cocinero cooking-oil factory, 1930s to 2010; opened as the FAC by X Alfonso in February 2014).

From the street photograph captioned as the former oil factory on EcuRed, a night view of the chimney and of the gable's
upper wall in a 2016 blog post, the 2016 interior photographs on Wikimedia Commons (steel trusses under a pitched roof),
and OpenStreetMap, which maps the complex as one arts-centre area with four buildings; EcuRed says the space is
"cuatro naves". The tall stone nave on the corner shows its gable end to Calle 26: a pitched roof between square
corner piers that stand above the slope, a pier at the apex, and a long side to Calle 11 divided into bays by
pilasters. Behind it, on Calle 26, stands the round brick chimney lettered EL COCINERO on a square base with a
corbelled band. Nothing here is published as a figure: the nave's eaves (12 m) and ridge (17 m) are read from the
photograph against the people in front of it (OpenStreetMap gives four levels), the chimney (35 m) against the gable,
and the three lower naves (9 to 12 m) and the restaurant block under the chimney (8 m) are estimated. The footprints
are OpenStreetMap's, squared to the street grid.
`along` runs northeast up Calle 11 from the corner with Calle 26; `out` runs southeast down Calle 26.
"""


def draw(h):
    s = h.site(50, 23.1275844, -82.410158)   # the street corner of the corner nave
    part = h.part
    p = []
    # The corner nave: stone, gabled, its gable end on Calle 26 (along = 0).
    p.append(part(s.box(0, 44.5, 0, 25), 0, 17.0, 5.0, 'gabled'))
    # Its corner piers, standing above the eaves at each end, and the pier at the apex of the street gable.
    for a in (0, 43.3):
        for o in (0, 23.8):
            p.append(part(s.box(a, a + 1.2, o, o + 1.2), 0, 13.5))
    p.append(part(s.box(0, 1.2, 11.8, 13.2), 12.0, 18.5))
    # Pilasters along the Calle 11 side, rising a little above the eaves.
    for a in (7.4, 14.8, 22.2, 29.6, 37.0):
        p.append(part(s.box(a, a + 0.9, -0.4, 0.5), 0, 12.6))
    # The second nave, on along Calle 11, lower.
    p.append(part(s.box(44.5, 78.0, 0, 25.4), 0, 12.0, 3.5, 'gabled'))
    # The block under the chimney, on Calle 26 (the El Cocinero restaurant, its terrace on the roof).
    p.append(part(s.ring([(-0.3, 25), (44.2, 25.2), (43.9, 49.7), (11.8, 49.4), (11.9, 41.1), (-0.4, 41.1)]), 0, 8.0))
    # The back nave, across the yard.
    p.append(part(s.box(48.4, 91.8, 29.8, 52.0), 0, 10.0, 3.0, 'gabled'))
    # The chimney: a square brick base with a corbelled band, then a round shaft that narrows to the top.
    p.append(part(s.box(0.3, 4.5, 36.3, 40.5), 0, 9.0))
    p.append(part(s.box(0.0, 4.8, 36.0, 40.8), 9.0, 10.2))
    z, r = 10.2, 1.9
    for step in range(5):
        top = z + 4.8
        p.append(part(s.circle(2.4, 38.4, r, 24), z, top))
        z, r = top, r - 0.14
    p.append(part(s.circle(2.4, 38.4, r + 0.15, 24), z, 35.0))
    # The ground the centre covers: OpenStreetMap's arts-centre area.
    o = s.ring([(0, 0), (44.6, 0.5), (78.2, 0.9), (77.9, 25.6), (91.9, 30.2), (91.7, 52.0), (48.3, 51.5), (40.8, 51.5),
                (3.3, 51.0), (-0.6, 51.0), (-0.5, 41.1), (-0.3, 24.9)])
    # Its mark: the stepped gable of the corner nave and the tall chimney beside it.
    mark = ['.........#.',
            '.........#.',
            '....#....#.',
            '#..###...#.',
            '##.####.###',
            '#######.###',
            '#######.###',
            '#.#.#.#.###',
            '#######.###']
    # Seen from across Calle 11, as in the street photograph: the long side, the gable on Calle 26, the chimney behind.
    return {'o': [o], 'p': p, 'v': 100, 'g': mark}
