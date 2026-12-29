"""Musee des Beaux-Arts, place Sainte-Croix, Orleans: Christian Langlois's stone block beside the cathedral, opened in 1984.
Three storeys stand on an arcaded ground floor; a taller corner block with its own hipped roof rises behind the entrance bay.

Sources: photographs from the square and from the garden to the east (artsupp.com, officiel-galeries-musees.fr,
45.agendaculturel.fr, lejournaldesarts.fr, placestotravel.com); architect and year from museesorleans.fr and monumentum.fr;
OpenStreetMap for the outline; IGN aerial photograph and LiDAR HD. Measured: outline, south range 14.5 m at the eaves and
about 19 m on its shallow roof, north range 18.2 and 22.8 m, corner block 18.7 and 23.9 m, entrance bay 14.6 and 18.0 m.
Estimated: the arcade's height (5.2 m), its depth (4 m) and the number of its bays on the south side.
Left out: the lower wing on the west (town hall and tourist office) and the ranges round the court on the north, which belong to
the town hall's extension as far as the sources tell; the museum's own mapped outline covers neither.

Frame: h.site(84) at the pin: `along` runs east along the side facing the cathedral, `out` runs south towards the
cathedral, in metres.
"""


def draw(h):
    s = h.site(84)
    P = h.part
    b = s.box
    A = 5.2      # top of the arcade

    def lean(q, bearing):      # a one-way slope, falling towards the bearing
        q[5] = bearing
        return q

    p = [
        # ground floor behind the arcade
        P(s.ring([(-19.8, -20.8), (25.8, -20.8), (25.8, 6.9), (-5.8, 6.9), (-5.8, 8.5), (-10.9, 8.5), (-10.9, 0.3), (-19.8, 0.3)]), 0, A),
        # corner block
        P(b(-19.8, -6.5, -20.8, 4.2), A, 23.9, 5.2, 'hipped'),
        # north range, and the flat roof beside the corner block
        P(b(-12.0, 29.8, -20.8, -7.2), A, 22.8, 4.6, 'hipped'),
        P(b(-6.5, 1.2, -14.0, -5.5), 14.5, 21.9),
        # south range: walls, the outer slopes, the shallow roof between them
        P(b(-6.5, 29.6, -8.0, 10.9), A, 14.5),
        lean(P(s.ring([(-6.5, 5.5), (23.4, 5.5), (29.6, 10.9), (-6.5, 10.9)]), 14.5, 17.9, 3.4, 'skillion'), 174),
        lean(P(s.ring([(23.4, -8.0), (29.6, -8.0), (29.6, 10.9), (23.4, 5.5)]), 14.5, 17.9, 3.4, 'skillion'), 84),
        lean(P(b(-6.5, 23.4, -8.0, 5.5), 14.5, 19.8, 1.9, 'skillion'), 174),
        # entrance bay
        P(b(-14.9, -1.8, -3.0, 12.5), A, 18.0, 3.4, 'hipped'),
    ]
    # piers of the arcade
    w = 0.65
    south = [-1.2 + i * 3.02 for i in range(11)]
    for a in south[1:]:
        p.append(P(b(min(a - w, 28.3), min(a + w, 29.6), 9.8, 10.9), 0, A))
    for a in (-14.25, -10.3, -6.4, -2.45):
        p.append(P(b(a - w, a + w, 11.4, 12.5), 0, A))
    for o in (4.6, 8.4):
        p.append(P(b(-14.9, -13.8, o - w, o + w), 0, A))
    p.append(P(b(-19.8, -18.5, 2.9, 4.2), 0, A))
    # east side: a blank wall at the corner, then the openings
    p.append(P(b(28.7, 29.6, 4.8, 9.8), 0, A))
    for o in (0.6, -3.6, -8.0, -12.0, -16.0, -20.1):
        p.append(P(b(28.7, 29.7, o - w, o + w), 0, A))
    return {
        'o': [s.ring([(-19.8, -20.8), (29.8, -20.8), (29.6, 10.9), (-1.8, 10.9), (-1.8, 12.5), (-14.9, 12.5), (-14.9, 4.2),
                      (-19.8, 4.2)])],
        'p': p,
        'v': 40,
        'g': [
            '...#.......',
            '..###......',
            '.#####.....',
            '.#####.###.',
            '.##########',
            '.#.#.#.#.#.',
            '.##########',
            '.#.#.#.#.#.',
            '.##########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
        ],
    }
