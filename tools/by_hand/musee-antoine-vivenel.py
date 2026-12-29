"""Musee Antoine Vivenel, 2 rue d'Austerlitz, Compiegne: the Hotel de Songeons, a private house of the late 18th century
between a walled court on the street and the Songeons park.

A long two-storey house under a hipped slate roof. On the park side a ledge runs the length of the front at first-floor
level, with a small round turret at each end. Two lower wings and a wall close the court.

Sources: photographs of the park front, the court, the street side and the north-east end (monumentum.fr, musees-compiegne.fr,
gralon.net, guide-tourisme-france.com); OpenStreetMap for the outlines; IGN's aerial photograph and LiDAR HD. Measured, to
about half a metre: outlines, house 10.2 m at the eaves and 14.2 m at the ridge, south-west wing 11 m, north-east wing 10.4 m
(partly under trees), the lean-to on the street 4.5 m. Estimated: the ledge (4.6 m), the turrets' height, the gable over the park
front, the steps in the court, and the street wall (4.2 m, from its shadow).

Frame: h.site(46, 49.4176, 2.8213): `along` runs north-east with the house, `out` runs south-east, from the park to the
street, in metres.
"""


def draw(h):
    s = h.site(46, 49.4176, 2.8213)
    P = h.part
    b = s.box

    gable = P(b(-5.2, -1.0, -2.4, 2.6), 9.0, 12.4, 1.6, 'gabled')
    gable[6] = 1      # its ridge runs back from the front
    p = [
        # house, its gable to the park, the ledge and the two turrets
        P(b(-19.8, 13.6, -2.3, 9.9), 0, 14.2, 4.0, 'hipped'),
        gable,
        P(s.ring([(-22.0, -2.3), (-22.0, -3.6), (-21.0, -4.7), (15.2, -4.7), (16.2, -3.6), (16.2, -2.3)]), 0, 4.6),
        P(s.circle(-19.8, -2.3, 1.1, 16), 4.6, 8.4),
        P(s.circle(13.6, -2.3, 1.1, 16), 4.6, 8.4),
        # steps to the door in the court
        P(b(-5.8, -0.6, 9.9, 11.8), 0, 1.8),
        # south-west wing
        P(b(-22.3, -14.8, 9.9, 24.4), 0, 11.0, 2.7, 'gabled'),
        P(b(-25.6, -18.5, 18.1, 24.4), 0, 10.8, 2.4, 'gabled'),
        # north-east wing
        P(b(12.7, 19.4, 9.4, 26.7), 0, 10.4, 3.0, 'gabled'),
        # street wall and lean-to
        P(b(-14.8, 5.3, 23.9, 24.5), 0, 4.2),
        P(b(5.3, 12.7, 23.9, 26.2), 0, 4.5),
    ]
    return {
        'o': [s.ring([(-22.0, -4.7), (16.2, -4.7), (16.2, -2.3), (13.6, -2.3), (13.6, 9.4), (19.4, 9.4), (19.4, 26.7), (12.7, 26.7),
                      (12.7, 26.2), (5.3, 26.2), (5.3, 24.5), (-25.6, 24.4), (-25.6, 18.1), (-22.3, 18.1), (-22.3, 9.9), (-19.8, 9.9),
                      (-19.8, -2.3), (-22.0, -2.3)])],
        'p': p,
        'v': 112,
        'g': [
            '.....#.....',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
