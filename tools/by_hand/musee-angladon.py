"""Musee Angladon, Avignon, 5 rue Laboureur: the Hotel de Massilian, a town house attributed to Jean Peru, the home of
the artists Jean Angladon and Paulette Martin, open as a museum since 1996.

A plain street front of three storeys under a tiled overhanging eave, bending a little with the street; behind it lean
ranges of about the same height close round one small inner court.

Sources: a photograph of the upper street front (horizon-provence.com; the only outside view found); the national
address base, which sets no. 5 on this front; OpenStreetMap's outline from the cadastre; IGN's aerial photograph and
LiDAR HD heights. Measured, to about half a metre: the outline, the eaves at 12 to 13 m, the roofs, and the low roof
over the court at 5 m. Estimated: where one range ends and the next begins. The back was seen from the air only.

Frame: h.site(0, 43.946, 4.80697): `along` is north, `out` is east, in metres; the street is on the west.
"""


def draw(h):
    s = h.site(0, 43.946, 4.80697)
    P = h.part
    r = s.ring

    def slope(pts, top, roof, down):
        q = P(r(pts), 0, top, roof, 'skillion')
        q[5] = down
        return q
    p = [
        # street range: south half with a ridge, north half with one slope falling to the street
        P(r([(-4.3, -6.8), (12.4, -5.4), (12.2, 0.8), (-3.1, 0.6)]), 0, 14.0, 1.1, 'gabled'),
        slope([(12.4, -5.4), (20.7, -4.1), (19.6, 7.8), (11.4, 7.6)], 14.2, 2.4, 278),
        slope([(20.7, -4.1), (26.1, -1.7), (23.3, 8.4), (19.6, 7.8)], 14.0, 2.4, 285),
        # south range
        slope([(-3.1, 0.6), (5.0, 0.6), (5.0, 7.4), (-2.2, 7.4)], 13.6, 0.9, 180),
        # court, roofed low
        P(s.box(5.0, 11.6, 0.6, 7.6), 0, 4.9),
        # east ranges
        slope([(-2.2, 7.4), (7.2, 7.4), (7.4, 15.4), (0.9, 16.2), (-0.1, 10.2), (-1.8, 10.4)], 15.0, 2.4, 90),
        slope([(7.2, 7.4), (14.6, 7.7), (14.6, 12.4), (7.3, 12.6)], 13.6, 1.6, 270),
        slope([(7.3, 12.6), (14.6, 12.4), (14.4, 15.0), (7.4, 16.6)], 13.6, 2.0, 90),
        # tongue at the south-east corner
        slope([(-8.7, 16.2), (0.8, 14.4), (7.4, 14.4), (7.4, 16.6), (1.9, 17.8), (-8.2, 19.2)], 13.4, 1.4, 270),
    ]
    out = [(26.1, -1.7), (20.7, -4.1), (15.0, -5.2), (9.9, -5.6), (1.8, -6.4), (-1.7, -6.3), (-4.3, -6.8), (-1.8, 10.4), (-0.0, 10.2),
           (0.8, 14.4), (-8.7, 16.2), (-8.2, 19.2), (1.9, 17.8), (14.4, 15.0), (14.6, 7.7), (17.4, 7.9), (20.8, 7.8), (23.3, 8.5)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 80,
        'g': [
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
        ],
    }
