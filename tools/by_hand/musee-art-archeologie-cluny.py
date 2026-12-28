"""Musee d'art et d'archeologie de Cluny, in the palace of abbot Jean de Bourbon (1456 to 1485), a museum since 1866.

A long stone house under a steep tiled roof, facing south over the abbey street; a gabled wing comes forward at its west
end, an eight-sided stair tower rises behind, and a lower wing runs north from the east end.

Sources: a photograph of the south front (Burgundy tourist office); web summaries for the dates; OpenStreetMap's outline,
named for the palace (from the cadastre); IGN's aerial photograph and LiDAR HD heights. Measured, to about half a metre:
the outline, front eaves 11.6 m, ridge 19.2 m, west wing 14.8 m, stair tower 19.6 m, north wing 11.9 m, the lean-to behind
8 to 11.6 m. Estimated: the eaves of the west wing. The back was seen from the air only. The terrace and its stairs in
front are left out.

Frame: h.site(96.2, 46.4355, 4.6573), by the west end of the front (the record's pin stood about 180 m to the south when this
was drawn): `along` runs east along the front, `out` south to the street, in metres.
"""


def draw(h):
    s = h.site(96.2, 46.4355, 4.6573)
    P = h.part
    back = P(s.ring([(0.5, -23.4), (26.5, -23.9), (26.5, -19.6), (0.5, -19.6)]), 0, 11.6, 3.6, 'skillion')
    back[5] = 6
    p = [
        P(s.box(1.0, 38.5, -19.6, -9.7), 0, 19.2, 7.6, 'gabled'),
        back,
        # west wing with its clipped gable, and the low piece beside it
        P(s.box(0.8, 7.4, -13.5, -4.4), 0, 14.8, 3.0, 'half-hipped'),
        P(s.ring([(-1.4, -10.7), (0.8, -11.8), (0.8, -4.3), (-2.0, -4.2)]), 0, 7.0),
        # stair tower
        P(s.circle(29.6, -21.2, 3.8, 8), 0, 17.6),
        P(s.circle(29.6, -21.2, 4.0, 8), 17.6, 19.7, 2.1, 'cone'),
        # north wing and the shed in its corner
        P(s.box(29.6, 38.5, -46.8, -19.0), 0, 11.9, 2.7, 'gabled'),
        P(s.box(22.2, 29.6, -27.0, -23.8), 0, 4.2),
    ]
    return {
        'o': [s.ring([(-2.0, -4.2), (-1.0, -8.9), (-1.4, -10.7), (0.9, -12.1), (1.0, -19.1), (0.5, -23.2), (22.1, -23.8), (22.2, -27.0),
                      (29.5, -27.1), (29.7, -46.7), (38.6, -46.9), (38.5, -9.7), (7.3, -9.7), (7.4, -4.4)])],
        'p': p,
        'v': 0,
        'g': [
            '...#....#..',
            '..#########',
            '.##########',
            '###########',
            '###########',
            '#.#########',
            '###.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
