"""Musee des Beaux-Arts, 85 rue des Arenes, Dole: the Pavillon des Officiers, a barracks building of the 1760s; the museum since
1980, after works by Louis Miquel.

Two three-storey stone wings in an L under steep tiled roofs, round a forecourt open to the street. The end of one wing stands on
the street with the museum's door, under a stone balcony with a balustrade that runs its whole width.

Sources: street photographs of 2025 (Panoramax), the ministry's photograph, OpenStreetMap, IGN aerial and LiDAR HD.
Measured: the outline; ridges 21.8 m, eaves 14. Estimated from the photographs: the balcony (floor at 4.6 m, 1.3 m deep) and the eaves' overhang.
Left out: the carving on the street front, the chimneys and dormers, the forecourt's railings, and the long barracks beside it.

Frame: h.site(225) at 47.08956, 5.48913: `along` runs south-west with the street, `out` north-west to the street, in metres.
"""


def draw(h):
    s = h.site(225, 47.08956, 5.48913)
    P, x, r = h.part, s.box, s.ring
    ell = [(-15.2, 15.7), (.9, 15.7), (.9, 1.4), (18.9, 1.4), (18.9, -14.9), (-15.2, -14.9)]
    p = [
        P(r(ell), 0, 13.6),
        P(x(-15.9, 1.6, -15.6, 16.4), 13.6, 21.8, 7.8, 'hipped'),
        P(x(-15.9, 19.6, -15.6, 2.1), 13.6, 21.8, 7.8, 'hipped'),
        P(x(-15.2, .9, 15.7, 17), 4.2, 4.6),
        P(x(-15.2, .9, 16.7, 17), 4.6, 5.6),
        P(x(-15.2, -14.9, 15.7, 16.7), 4.6, 5.6),
        P(x(.6, .9, 15.7, 16.7), 4.6, 5.6),
        P(x(-10.2, -4.1, 15.7, 16), 0, 13.6),
    ]
    return {'o': [r(ell)], 'p': p, 'v': 115, 'g': [
        '...#.......',
        '..######...',
        '.##########',
        '###########',
        '#.#.#######',
        '#####.#.#.#',
        '#.#.#######',
        '#####.#.#.#',
        '###########',
        '#.#.##.#.#.',
        '#.#.#######']}
