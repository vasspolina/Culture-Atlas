"""Musee Reattu, Arles: the Grand Priory of the Order of Malta, built from the late 15th century on a bend of the
Rhone, later the house and studio of the painter Jacques Reattu.

A long stone wing turns with the river bank, with a corbelled corner turret where its west half meets the plainer east
half; behind it lower ranges close round two courts and a light well, and a taller block stands over the street.

Sources: photographs of the river front (museereattu.arles.fr, cityzeum.com, apidae-tourisme.com and the Ministry of
Culture's Memoire base, one of them old), of the street door (cityzeum.com) and of a court (Memoire); OpenStreetMap's
outline; IGN's aerial photograph and LiDAR HD surface. Measured, to about half a metre: the outline, the roofs. The
ground falls to the river; height 0 is the street, 7.3 m above the sea. Estimated: the turret's corbel, and which way
the small roofs round the light well fall. Trees are left out, and so is the house at the south-east corner, which is
mapped apart.

Frame: h.site(0, 43.679172, 4.627884): `along` is north, towards the river, `out` is east, in metres.
"""


def draw(h):
    s = h.site(0, 43.679172, 4.627884)
    P = h.part
    r = s.ring

    def slope(pts, top, roof, down):
        q = P(r(pts), 0, top, roof, 'skillion')
        q[5] = down
        return q
    p = [
        # river wing, west to east
        P(r([(13.6, -40.6), (18.9, -40.6), (21.5, -32.2), (14.4, -32.0)]), 0, 12.7, 1.1, 'gabled'),
        P(r([(14.4, -32.0), (21.5, -32.2), (23.7, -7.4), (16.4, -7.4)]), 0, 12.7, 1.2, 'gabled'),
        P(r([(16.4, -7.4), (23.0, -7.4), (23.9, 2.2), (17.0, 2.2)]), 0, 12.7, 1.2, 'gabled'),
        P(r([(17.0, 2.2), (23.9, 2.2), (25.2, 18.6), (18.2, 18.8)]), 0, 13.5, 1.2, 'gabled'),
        # corner turret on its corbel
        P(s.circle(23.6, -7.7, 0.7, 20), 6.6, 7.4),
        P(s.circle(23.6, -7.7, 1.1, 20), 7.4, 8.2),
        P(s.circle(23.6, -7.7, 1.5, 24), 8.2, 12.4),
        # low range at the west end and the roofs round the light well
        P(r([(4.6, -41.3), (17.8, -44.1), (18.9, -40.6), (4.8, -40.4)]), 0, 8.8),
        P(r([(4.8, -40.4), (13.7, -40.4), (14.3, -34.0), (5.0, -33.4)]), 0, 8.4),
        P(r([(9.4, -34.0), (14.3, -34.0), (14.6, -29.0), (10.0, -29.6)]), 0, 8.0),
        P(r([(5.3, -29.2), (14.6, -29.2), (15.0, -24.8), (5.6, -24.8)]), 0, 9.4),
        P(r([(5.6, -24.8), (15.0, -24.8), (15.6, -19.4), (5.9, -18.6)]), 0, 11.3, 0.8, 'gabled'),
        # street wing, west
        P(r([(3.0, -44.0), (-4.2, -33.9), (-4.0, -32.0), (5.0, -32.0), (4.4, -41.4)]), 0, 11.9),
        P(r([(-4.0, -32.0), (5.0, -32.0), (6.0, -14.6), (-1.9, -14.6)]), 0, 12.7, 1.1, 'gabled'),
        # tall block on the street, stair block in the court
        P(r([(-1.8, -14.6), (6.0, -15.0), (6.2, -5.6), (-0.9, -5.4)]), 0, 15.4, 0.8, 'gabled'),
        slope([(5.0, -18.6), (8.8, -18.6), (9.3, -13.1), (5.6, -12.6)], 13.6, 1.0, 0),
        # ranges between the two courts
        P(r([(5.6, -9.3), (16.2, -10.7), (16.4, -7.0), (5.8, -6.6)]), 0, 8.8),
        slope([(5.8, -6.6), (16.4, -7.0), (17.0, 1.3), (6.2, 2.1)], 11.0, 1.7, 90),
        # street wing, east, its roof falling to the street
        slope([(-0.8, -5.4), (6.2, -5.6), (8.0, 18.8), (1.3, 19.4)], 10.8, 2.3, 180),
        slope([(7.2, 12.7), (13.0, 12.4), (13.4, 18.4), (7.8, 18.8)], 11.8, 1.2, 270),
        P(r([(12.8, 12.4), (17.6, 12.3), (18.2, 18.6), (13.2, 18.4)]), 0, 10.0),
        slope([(13.0, 18.4), (28.5, 18.4), (28.1, 22.4), (13.3, 22.6)], 10.0, 1.6, 90),
    ]
    out = [(28.1, 22.4), (28.5, 18.4), (25.2, 18.4), (22.9, -7.3), (23.7, -7.4), (21.6, -31.1), (21.5, -32.2), (17.8, -44.1), (14.0, -43.3),
           (4.0, -41.4), (3.0, -44.8), (-4.2, -33.9), (-1.9, -14.6), (-0.8, -5.2), (1.3, 19.4), (12.9, 18.4), (13.3, 22.6)]
    return {
        'o': [r(out), r([(16.2, -10.7), (5.5, -9.3), (5.3, -12.0), (9.4, -13.1), (8.8, -18.7), (15.1, -19.5)]),
              r([(16.0, 1.3), (17.1, 12.3), (7.2, 12.7), (6.4, 2.1)]), r([(9.4, -34.0), (10.0, -29.6), (5.5, -29.0), (5.0, -33.4)])],
        'p': p,
        'v': 235,
        'g': [
            '...........',
            '..#........',
            '.###.......',
            '###########',
            '###.#.#.#.#',
            '.##########',
            '#.#########',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###########',
            '####.##.###',
        ],
    }
