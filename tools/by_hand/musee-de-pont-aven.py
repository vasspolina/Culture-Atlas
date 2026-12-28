"""Musee de Pont-Aven, place Julia, Pont-Aven: the annexe of the Hotel Julia, a tall white front with granite bands and tall
studio windows, rebuilt and enlarged by Atelier de l'Ile and reopened on 26 March 2016.

One long house of five storeys at its low end under a slate roof, a dark metal entrance along its foot, a low curved gable over one
bay; behind it, at a right angle, a new flat-roofed gallery wing in timber and zinc beside a garden.

Sources: the ministry's photograph, the tourist office's pictures of the garden side and of the model, street pictures of 2024 (Panoramax),
OpenStreetMap, IGN aerial and LiDAR HD. Measured, above the street at the west end (it climbs about 3 m to the east): ridge
21.4 m, eaves 17.6, gallery wing 13.8, its glazed edge 11; outline. Estimated: entrance, curved gable and the glazed lower floor of the wing.
Left out: chimneys, dormers and balconies, and the building called Le Pavillon behind the east end, which the map keeps apart.

Frame: h.site(276) at 47.85512, -3.74668: `along` runs west with the front, `out` north to the square, in metres.
"""


def draw(h):
    s = h.site(276, 47.85512, -3.74668)
    P, x, r = h.part, s.box, s.ring
    crown = P(x(-9.6, -5.8, 13.2, 14.4), 17, 19.2, 1.4, 'round')
    crown[6] = 1
    p = [
        P(x(-15, 17.8, 2.6, 14.2), 0, 21.4, 3.8, 'gabled'),
        P(x(-15, 17.8, 14.2, 14.5), 17.1, 17.6),
        crown,
        P(x(3.4, 17.4, 14.2, 15.3), 0, 3.7),
        P(x(-3.6, 3.4, 14.2, 14.6), 0, 2.6),
        P(r([(6.6, 2.6), (17, 2.6), (16.3, -21.6), (6.9, -21.2)]), 0, 13.8),
        P(x(4.2, 6.8, -19, -5), 0, 11),
        P(x(4.2, 6.8, -5, 2.6), 0, 5),
    ]
    return {'o': [r([(-15, 14.5), (3.4, 14.5), (3.4, 15.3), (17.4, 15.3), (17.8, 14.5), (17.8, 2.6), (17, 2.6), (16.3, -21.6), (6.9, -21.2), (6.8, -19), (4.2, -19), (4.2, 2.6), (-15, 2.6)])],
            'p': p, 'v': 186, 'g': [
        '###########',
        '###########',
        '#..##.#.#.#',
        '#..####.###',
        '#..##.#.#.#',
        '###########',
        '#.###.#.#.#',
        '#.###.#.#.#',
        '#####......',
        '######...##',
        '######...##']}
