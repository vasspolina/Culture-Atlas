"""Musee Alfred Canel, Pont-Audemer, 64 rue de la Republique: a narrow stone house on the street, with a slate mansard
and three dormers, and behind it the extension by the architect Philippe Prost of 2002.

The extension is a tall block under a single tilted metal roof, clad in timber above brick, that runs back from the
street house; a brick shaft with louvres and a low brick building of two storeys end it on the garden.

Sources: archi-guide.com (Pont-Audemer) for the extension's architect and date; visitors' photographs of the street
front and the garden side; OpenStreetMap's named outline from the cadastre; IGN's aerial photograph and LiDAR HD
heights. Measured, to about half a metre: the outline and the roofs (street house 14.2 m at the ridge, extension 14.8 m
falling to 13.7 m, shaft 10.8 m, low building 5.3 m). Estimated from photographs: the cornice (9.6 m) and the dormers.
The extension's roof runs about a metre past the cadastral line on the north and is drawn as it is seen from the air.
The house beside it over the passage and the outside spiral stair are not drawn.

Frame: h.site(24.3, 49.35665, 0.51595): `along` runs with the street, north-north-east; `out` runs back from it, in metres.
"""


def draw(h):
    s = h.site(24.3, 49.35665, 0.51595)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    tower = [(1.6, -4.4), (10.0, -4.7), (10.2, 0.3), (11.5, 0.2), (11.5, 4.2), (9.5, 4.4), (8.4, 4.8), (8.5, 9.2), (1.9, 9.3)]
    p = [
        # the street house: stone front, mansard and dormers
        P(r([(-2.7, -12.8), (4.1, -12.9), (4.4, -4.5), (1.6, -4.4), (1.6, -2.1), (-2.6, -2.1)]), 0, 9.6),
        slope([(-2.7, -12.3), (4.1, -12.4), (4.3, -7.0), (-2.7, -7.0)], 9.6, 14.2, 3.0, 294.3),
        slope([(-2.7, -7.0), (4.3, -7.0), (4.4, -4.5), (1.6, -4.4), (1.6, -2.1), (-2.6, -2.1)], 9.6, 14.2, 3.4, 114.3),
    ]
    p += [P(s.box(a - .6, a + .6, -12.8, -11.0), 9.6, 12.0, .5, 'gabled') for a in (-1.4, 0.7, 2.8)]
    p += [
        # the extension, its roof light, the shaft and the low building
        slope(tower, 0, 14.8, 1.2, 24.3),
        P(s.box(3.8, 7.2, 1.4, 4.2), 13.6, 16.1),
        P(r([(0.6, 9.2), (3.4, 9.2), (3.6, 13.7), (0.8, 13.7)]), 0, 10.8),
        P(r([(3.4, 9.2), (8.0, 9.2), (5.2, 15.5), (3.5, 15.5)]), 0, 5.3),
    ]
    out = [(-2.7, -12.8), (4.1, -12.9), (4.4, -4.5)] + tower[1:-1] + [(8.0, 9.2), (5.2, 15.5), (3.5, 15.5), (3.6, 13.7), (0.8, 13.7), (0.6, 9.2), (1.9, 9.2), (1.6, -2.1), (-2.6, -2.1)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 95,
        'g': [
            '.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '...........',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.##.##.##',
            '###########',
        ],
    }
