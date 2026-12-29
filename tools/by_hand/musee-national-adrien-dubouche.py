"""Musee national Adrien Dubouche, Limoges: the porcelain museum of 1900 by Pierre-Henri Mayeux, joined to its former
school behind by Boris Podrecca's extension, opened in 2012.

A long stone front with a hipped roof of slate and glass and a gabled bay in the middle, between two lower wings that
reach forward to the street; behind it the low glazed-court roofs of the extension, two flat white blocks and the old
school's long range.

Sources: photographs of the front (Limoges tourist office, Panoramax street view); web summaries for architects and dates;
OpenStreetMap's outline (from the cadastre); IGN's aerial photograph and LiDAR HD heights. Measured, to about half a
metre: the outline and all roof heights (main eaves 12.6 m, ridge 17.7 m, middle gable 14.7 m, wings 10.8 m, school 15.7 m,
white blocks 12 m, court roofs 7.3 to 8.6 m). Estimated: the front steps. The back was seen from the air only.

Frame: h.site(130.6) at the pin: `along` runs south-east along the front, `out` south-west to the street, in metres.
"""


def draw(h):
    s = h.site(130.6)
    P = h.part
    wl = [(-35.0, -11.1), (-27.4, -11.1), (-27.4, 22.9), (-28.1, 24.0), (-29.1, 24.8), (-29.8, 25.3), (-35.1, 25.2)]
    wr = [(30.4, -11.0), (38.4, -10.9), (38.2, 25.5), (32.8, 25.5), (31.7, 24.8), (30.9, 24.0), (30.4, 23.1)]
    p = [
        # the museum of 1900
        P(s.box(-27.6, 30.6, -11.6, 3.4), 0, 17.7, 5.1, 'hipped'),
        P(s.box(-3.0, 6.2, -5.5, 4.0), 0, 14.8, 2.2, 'gabled'),
        P(s.box(-1.4, 4.6, 4.0, 4.8), 0, 0.5),
        # the wings: long low roofs with rounded inner corners
        P(s.ring(wl), 0, 9.4),
        P(s.box(-35.1, -27.4, -11.1, 22.8), 9.4, 10.8, 1.4, 'gabled'),
        P(s.ring(wr), 0, 9.6),
        P(s.box(30.4, 38.3, -11.0, 23.0), 9.6, 11.2, 1.6, 'gabled'),
        # the extension between: low roof, its ridged glazing, the old stair apse, two flat blocks
        P(s.box(-19.9, 23.1, -25.7, -11.5), 0, 7.3),
        P(s.ring([(-2.6, -11.5), (-2.6, -19.0), (-1.4, -20.3), (4.3, -20.3), (5.7, -19.0), (5.7, -11.5)]), 0, 11.6),
        P(s.box(-28.3, -19.9, -25.7, -11.5), 0, 12.0),
        P(s.box(23.1, 35.9, -25.7, -11.0), 0, 12.0),
        # the old school
        P(s.box(-27.9, 31.2, -36.8, -25.7), 0, 15.7, 2.7, 'hipped'),
        P(s.box(-4.6, 8.1, -37.7, -31.3), 0, 15.9, 2.0, 'gabled'),
        P(s.box(31.2, 35.9, -35.7, -26.7), 0, 4.4),
    ]
    for a in (-17.4, -14.1, -10.8, -7.5, 9.0, 12.3, 15.6, 18.9):
        p.append(P(s.box(a - 1.3, a + 1.3, -22.6, -13.0), 7.3, 8.7, 1.4, 'gabled'))
    return {
        'o': [s.ring([(-35.0, -11.1), (-28.3, -11.1), (-28.3, -25.7), (-27.9, -36.8), (-4.6, -36.8), (-4.6, -37.6), (8.1, -37.6),
                      (8.1, -36.8), (31.2, -36.7), (31.2, -35.7), (35.9, -35.6), (35.9, -10.9), (38.4, -10.9), (38.2, 25.5),
                      (32.8, 25.5), (31.2, 24.4), (30.4, 23.1), (30.4, 3.6), (-27.4, 3.4), (-27.4, 22.9), (-28.5, 24.4),
                      (-29.8, 25.3), (-35.1, 25.2)])],
        'p': p,
        'v': 41,
        'g': [
            '.....#.....',
            '..#######..',
            '.####.####.',
            '.#########.',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
