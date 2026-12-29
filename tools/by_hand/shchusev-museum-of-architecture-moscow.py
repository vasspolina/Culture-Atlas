"""Shchusev State Museum of Architecture, Vozdvizhenka 5/25: the Talyzin mansion, dated about 1787 and joined to its
wings in 1805, with two buildings round the court behind it: the Ruina wing (west) and the Apothecary Order (south-east).

Sources: OpenStreetMap ways 32693733 (the mansion, 3 levels), 32693736 (the Ruina wing, 3 levels) and 96475627
(Apothecary Order, 2 levels), whose outlines are kept; three photographs on muar.ru (the street front from the west, the
court from the south-east corner, the Ruina wing across the court); Esri World Imagery for the roofs. The curved range
between the two rear buildings is left out: no source ties it to the museum.

Measured: the plan. Estimated: every height, from storeys: the mansion's cornice 15 m and its two pediments, street and
court, 19.2 m; the Ruina wing's eaves 11.5 m, lower than the mansion as the court photograph shows; the Apothecary
Order 7.5 m to the eaves under a steep hipped roof.

`along` runs east with the street front (bearing 96.6) from its west corner; `out` runs south, away from the street.
"""

EAVE = 15.0


def draw(h):
    s = h.site(96.6, 55.752604, 37.606759)
    part = h.part
    outline = s.ring([(0, 0), (72.6, 0), (72.5, 27.0), (64.1, 27.1), (64.1, 17.3), (56.4, 17.3), (56.4, 23.4),
                      (17.5, 23.4), (17.5, 19.9), (9.9, 19.9), (9.9, 24.5), (0, 24.5)])
    ruina = s.ring([(0, 24.5), (9.9, 24.5), (9.9, 30.5), (14.7, 30.5), (14.6, 39.3), (18.9, 39.3), (18.9, 64.2), (0, 64.2)])
    order = s.ring([(55.9, 62.8), (57.3, 38.2), (72.3, 39.0), (70.8, 64.0)])
    p = [
        part(s.box(17.5, 56.4, 0, 23.4), 0, 19.0, 4.0, 'hipped'),
        [[s.box(8.0, 20.0, 0, 18.0)], 0, 18.0, 3.0, 'gabled', None, 1],
        [[s.box(54.0, 66.0, 0, 17.3)], 0, 18.0, 3.0, 'gabled', None, 1],
        part(s.box(0, 11.1, -0.3, 24.5), 0, 18.0, 3.0, 'hipped'),
        part(s.box(62.5, 72.6, -0.3, 27.0), 0, 18.0, 3.0, 'hipped'),
        # The middle, a little proud of both fronts, with a pediment to the street and one to the court.
        part(s.box(26.6, 46.0, -0.9, 24.2), 0, EAVE),
        part(s.box(26.4, 46.2, -1.1, 24.4), EAVE, 19.2, 4.2, 'gabled'),
        # The Ruina wing.
        part(s.ring([(0, 24.5), (9.9, 24.5), (9.9, 30.5), (14.7, 30.5), (14.6, 39.3), (0, 39.3)]), 0, 11.5),
        part(s.box(0, 14.6, 30.5, 45.0), 0, 13.7, 2.2, 'hipped'),
        part(s.box(0, 18.9, 39.3, 64.2), 0, 13.7, 2.2, 'hipped'),
        # The Apothecary Order.
        part(order, 0, 12.0, 4.5, 'hipped'),
    ]
    for i in range(8):      # the street front's tall pilasters
        a = 27.4 + i * 2.55
        p.append(part(s.box(a - 0.5, a + 0.5, -1.5, -0.9), 4.5, 14.0))
    return {
        'o': [outline, ruina, order],
        'p': p,
        'v': 187,
        'g': [
            '.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
