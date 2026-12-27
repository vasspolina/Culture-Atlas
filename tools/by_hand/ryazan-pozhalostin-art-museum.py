"""Ryazan State Art Museum named after Ivan Pozhalostin, ulitsa Svobody 57: the classical mansion of the Ryumin family,
which became a boarding house of the gymnasium in the 1830s.

Sources: OpenStreetMap relation 1608342, whose outline is kept (no levels or heights are mapped); two photographs on
putevka.com (the street corner with its tower, from the west; the garden front with its portico, from the south); Esri
World Imagery for the roofs.

Measured: the plan. Estimated: every height. Two tall storeys, cornice 10.5 m, scaled from the people beside the
portico; a third storey stands as a tower on each end of the garden front, its walls to 15.2 m; the six-columned portico
in the middle has a pediment to 14 m. The rear range and the annex at the back are seen only from above, so their
heights are guesses.

`along` runs south-east with the garden front (bearing 137.1) from the street corner; `out` runs towards the garden, so
the building lies at out 0 and below.
"""

EAVE = 10.5


def draw(h):
    s = h.site(137.1, 54.627223, 39.750938)
    part = h.part
    outline = s.ring([(0, 0), (85.3, 0), (84.2, -24.8), (62.6, -39.2), (58.5, -34.8), (75.2, -23.6), (75.7, -18.9),
                      (46.1, -18.2), (45.7, -20.9), (37.8, -20.2), (37.8, -15.7), (33.8, -15.5), (33.5, -20.1),
                      (26.1, -19.8), (26.4, -13.4), (18.1, -13.0), (17.1, -27.9), (10.4, -27.8), (10.2, -33.1),
                      (-1.3, -32.6)])
    p = [
        part(s.ring([(-0.5, -11.0), (17.7, -11.0), (17.1, -27.9), (-1.1, -27.9)]), 0, 14.0, 3.5, 'hipped'),    # street wing
        part(s.ring([(-1.1, -27.9), (10.4, -27.9), (10.2, -33.1), (-1.3, -32.6)]), 0, EAVE),
        part(s.box(10.0, 42.0, -13.2, 0), 0, 13.6, 3.1, 'gabled'),                                            # garden front, north half
        part(s.box(40.0, 78.0, -18.6, 0), 0, 14.4, 3.9, 'hipped'),                                            # south half, deeper
        part(s.ring([(74.0, 0), (85.3, 0), (84.2, -24.8), (75.2, -23.6)]), 0, 13.0, 2.5, 'hipped'),           # south end
        part(s.ring([(84.2, -24.8), (62.6, -39.2), (58.5, -34.8), (75.2, -23.6)]), 0, 7.0, 1.8, 'gabled'),    # rear range
        part(s.ring([(26.4, -13.2), (26.1, -19.8), (33.5, -20.1), (33.8, -13.2)]), 0, 8.5, 1.5, 'hipped'),
        part(s.ring([(33.8, -13.2), (33.8, -15.5), (37.8, -15.7), (37.8, -20.2), (45.7, -20.9), (46.0, -13.2)]), 0, 6.5),
        # The corner tower, its street corner cut.
        part(s.ring([(3.6, 0), (13.6, 0), (13.6, -13.4), (-0.5, -13.4), (-0.2, -3.6)]), 0, 18.2, 3.0, 'hipped'),
        part(s.box(71.4, 85.3, -12.6, 0), 0, 18.2, 3.0, 'hipped'),
        # The portico.
        part(s.box(36.5, 50.1, 0, 3.6), 0, 1.0),
        part(s.box(36.5, 50.1, 0, 3.6), 9.3, EAVE),
        [[s.box(36.3, 50.3, -9.3, 3.9)], EAVE, 14.0, 3.5, 'gabled', None, 1],
    ]
    for i in range(6):
        a = 37.3 + i * 2.4
        p.append(part(s.box(a - 0.5, a + 0.5, 2.3, 3.3), 1.0, 9.3))
    return {
        'o': [outline],
        'p': p,
        'v': 47,
        'g': [
            '##...#...##',
            '##..###..##',
            '##.#####.##',
            '###########',
            '#..#.#.#..#',
            '##.#.#.#.##',
            '#..#.#.#..#',
            '##.#.#.#.##',
            '###########',
        ],
    }
