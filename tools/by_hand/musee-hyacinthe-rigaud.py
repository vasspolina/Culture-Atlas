"""Musee d'art Hyacinthe Rigaud, 21 rue Mailly, Perpignan: two joined town houses, the Hotel de Mailly on rue Mailly and
the Hotel de Lazerme on rue de l'Ange, of the 17th and 18th centuries; joined and refitted by Stephane Barbotin-Larrieu,
opened in June 2017 (the city's press kit, Ministry of Culture).

The museum is known by its entrance: a curved stone screen with a balustrade and a tall gateway, a small forecourt, and
an arched passage through the front range to the court behind. The rest is tile-roofed ranges round three courts.

Sources: photographs of the gateway (tourist office, musees-occitanie.fr) and the architect's view of it (press kit); IGN
aerial. Measured: outline and courts from OpenStreetMap; roof heights and slopes from IGN's open lidar survey (LiDAR HD):
front range 13.7 m, highest roof 16.6, terraces beside the forecourt about 4. Estimated: the screen (5.1 m with its
balustrade), its gateway and the passage, from the photographs; small roofs are simplified.
Left out: the hanging garden's raised ground and the houses between the two mansions that the map keeps apart.

Frame: h.site(195) at 42.69793, 2.8933: `along` runs south along rue Mailly, `out` west to that street.
"""


def draw(h):
    b = 195
    s = h.site(b, 42.69793, 2.8933)
    P, r, x = h.part, s.ring, s.box

    def lean(ring, base, top, roof, way):       # a roof falling towards `way`, degrees from `along` towards `out`
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        return q
    A = lambda a, c, z0, z1: P(s.arc(4.4, 32.6, 5.6, 6.5, a, c, 10), z0, z1)
    p = [
        # curved screen on the street: two sides, the lintel over the gateway, the terraces behind
        A(212, 253, 0, 5.1),
        A(287, 328, 0, 5.1),
        A(253, 287, 3.5, 5.1),
        P(r([(-2.7, 22.9), (1.6, 23.1), (1.4, 26.4), (-.2, 27.8), (-1, 29.2), (-2.9, 28.9)]), 0, 4.1),
        P(r([(7.4, 23.3), (14.2, 24), (12, 30), (9.8, 29.8), (9, 27.8), (7.3, 26.4)]), 0, 3.8),
        # Hotel de Mailly: front range over its arched passage, then the ranges round the court
        P(x(-2.1, 2.6, 12.6, 23), 0, 4.3),
        P(x(6.6, 14.4, 12.6, 23.2), 0, 4.3),
        P(x(-2.1, 14.4, 12.6, 23.1), 4.3, 13.7, 2.2, 'gabled'),
        lean(r([(-5.7, 4), (.2, 4), (-.3, 12.6), (-2.1, 12.6), (-2.1, 16.2), (-6.4, 15.7)]), 0, 14.1, 2.1, 0),
        lean(r([(9.1, 3.8), (14.9, 3.5), (14.7, 12.6), (8.3, 12.6)]), 0, 13.9, 2, 180),
        lean(r([(-6.4, -3), (6, -2.4), (14.9, .4), (14.9, 3.8), (-5.7, 4.1)]), 0, 13.9, 1.6, 90),
        lean(r([(-7.7, -9.4), (4.8, -9.6), (5.8, -2.4), (-6.4, -3)]), 0, 13.2, 2.4, 270),
        P(x(1.9, 4.8, -16, -9.6), 0, 10.4),
        lean(r([(4, -17.2), (13, -17.2), (14.9, .4), (5.8, -2.2)]), 0, 16.6, 2.7, 0),
        # Hotel de Lazerme: the long range on rue de l'Ange, the ranges round its court
        P(x(-26.3, -13.5, -32.2, -20.6), 0, 14.4, 2.1, 'gabled'),
        lean(r([(-26.3, -20.6), (-18.7, -20.6), (-18.6, -4.2), (-26.3, -4.8)]), 0, 14.7, 2.3, 180),
        P(r([(-18.7, -20.6), (-14, -20.6), (-14, -13.5), (-18.8, -12.8)]), 0, 15.8),
        lean(r([(-14, -21.5), (4, -22), (4, -15.7), (-7.2, -14.4), (-14, -13.5)]), 0, 13.3, 1.5, 270),
        lean(r([(-3.4, -33.4), (1.7, -33.8), (.9, -36.5), (2, -36.9), (2, -21.8), (-2.8, -21.8)]), 0, 14.1, 1.7, 180),
        lean(r([(2, -36.9), (7.2, -38.8), (12.8, -26), (2, -26)]), 0, 13.2, 2.9, 0),
        P(r([(2, -26), (12.8, -26), (14.6, -23.3), (8.7, -21.4), (8, -17.2), (4, -17.2), (2, -21.8)]), 0, 12.6),
    ]
    outer = [(-7.2, -14.4), (-7.7, -6.4), (-6.7, -6.3), (-5.7, 4.4), (-6.4, 15.7), (-2.1, 16.4), (-2.9, 28.9), (-1, 29.2), (4.4, 26.1),
             (9.8, 29.8), (12, 30), (14.2, 24.5), (14.9, 3), (13, -17.2), (8, -16.6), (8.7, -21.4), (15.2, -23.9), (8.5, -39.3),
             (.9, -36.5), (1.7, -33.8), (-3.4, -33.4), (-2.8, -22.5), (-13.3, -21.2), (-13.7, -32.8), (-26.3, -32), (-26.3, -4.8),
             (-18.5, -4.1), (-18.9, -12.8)]
    # the gateway in its curved screen, the front range's windows over the balustrade
    return {'o': [r(outer)], 'p': p, 'v': 105, 'g': [
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '###.....###',
        '###.....###',
        '###.....###',
        '###.....###']}
