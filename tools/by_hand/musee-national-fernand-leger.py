"""Musee national Fernand Leger, chemin du Val de Pome, Biot: Andre Svetchine's museum for Nadia Leger and Georges Bauquier, with a
second wing at right angles by Bernard Schoebel (1987-1990), as the Ministry of Culture's page on the building says.

The first building is one long hall between two rough stone end walls. Its south front is a tall blank wall that carries the mosaic,
standing over a deep glazed gallery with white piers, on a terrace above the lawn. The new wing runs north; on the car park side three
tall mosaic panels stand forward with glass between them, on the garden side one long wall carries another mosaic.

Sources: photographs of the south, east and west sides (Cote d'Azur tourism), the outline in OpenStreetMap, IGN's aerial photograph and
LiDAR HD. Measured, to about half a metre: the plan, hall roof 12.3 m, front wall 14 m, end walls up to 14.2 m, new wing 12.9, 13.6 and
14.7 m, terrace 1.2 m, all above the lawn. The car park to the east lies about 2 m lower. Estimated: the piers' places, the height of
the gallery (3.7 m), the foot of the panels and the steps. Left out: the mosaics' relief, rooflights and planting beds.

Frame: h.site(90, 43.6221, 7.11285): `along` is east, `out` is south, in metres.
"""


def draw(h):
    s = h.site(90, 43.6221, 7.11285)
    P, b, r = h.part, s.box, s.ring

    def end(a0, a1):
        q = P(b(a0, a1, -20.0, -5.6), 0, 14.2, 1.6, 'skillion')
        q[5] = 0
        return q
    wing = [(-30.4, -62.0), (-22.0, -62.0), (-20.6, -58.0), (-19.2, -57.2), (-19.2, -19.6), (-30.4, -19.6), (-30.4, -30.8),
            (-29.7, -34.3), (-29.2, -40.3), (-29.3, -44.9), (-29.8, -49.2), (-30.4, -55.1)]
    p = [
        # the first building: hall, mosaic wall over the gallery, end walls
        P(b(-60.4, -17.9, -19.6, -10.0), 0, 12.3),
        P(b(-60.4, -17.9, -10.0, -8.9), 0, 4.9),
        P(b(-60.4, -17.9, -10.0, -6.7), 4.9, 14.0),
        end(-61.7, -60.4), end(-17.9, -16.6),
        # terrace and its two flights of steps
        P(b(-61.7, -20.0, -8.9, 0.8), 0, 1.2),
        P(b(-62.6, -61.7, -5.6, 0.4), 0, 0.8), P(b(-63.5, -62.6, -5.6, 0.4), 0, 0.4),
        P(b(-27.0, -20.6, 0.8, 1.7), 0, 0.8), P(b(-27.0, -20.6, 1.7, 2.6), 0, 0.4),
        # the new wing: body, raised middle, stair block, the three panels
        P(r(wing), 0, 12.9),
        P(b(-24.6, -21.3, -55.0, -27.0), 12.9, 13.6),
        P(b(-26.6, -21.6, -27.0, -19.6), 12.9, 14.6),
        P(b(-21.4, -18.1, -57.0, -50.4), 1.2, 14.7),
        P(b(-21.4, -18.1, -47.0, -40.2), 1.2, 14.7),
        P(b(-21.4, -18.1, -36.6, -29.6), 1.2, 14.7),
    ]
    for k in range(9):                                                  # piers of the gallery; the entrance is east of them
        a = -59.6 + 4.05 * k
        p.append(P(b(a - .3, a + .3, -8.9, -6.9), 1.2, 4.9))
    o = [(-61.7, -20.0), (-30.4, -19.6), (-30.4, -62.0), (-22.0, -62.0), (-18.1, -57.0), (-18.1, -20.0), (-16.6, -20.0), (-16.6, -5.6),
         (-20.0, -5.6), (-20.0, 0.8), (-61.7, 0.8)]
    return {
        'o': [r(o)],
        'p': p,
        'v': 325,
        # the long mosaic wall between the stone ends, over the row of piers
        'g': [
            '#.........#',
            '###########',
            '#..##...#.#',
            '#.####.##.#',
            '#.##.###..#',
            '#..#..#...#',
            '###########',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '###########',
        ],
    }
