"""Musee des Beaux-Arts, Angers: the Logis Barrault, a late Gothic mansion, with the long classical ranges of the
seminary that took it over, round a paved terrace of glass roof lights and an older court to the north.

Sources: photographs of the square, both courts and the stair tower (musees.angers.fr, destination-angers.com,
my-loire-valley.com, codart.nl, paris1972-versailles2003.com); OpenStreetMap's outline; IGN's aerial photograph and
LiDAR HD surface. Measured, to about half a metre: the outline and the roofs. Estimated from photographs: the stair
tower (26 m) and its corner turret (30 m), which the LiDAR misses, the bell turret on the ridge (30.5 m) and the glass
entrance. Height 0 is the square. Left out: the Saint-Michel presbytery beside the south wing and the lower ranges to
the west and north-west, which are mapped as other buildings.

Frame: h.site(50, 47.468888, -0.554722): `along` runs north-east, towards the place du Musee, `out` south-east, in metres.
"""


def draw(h):
    s = h.site(50, 47.468888, -0.554722)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    p = [
        # terrace of the main court
        P(r([(-27.2, -12.6), (7.4, -12.8), (6.6, 18.5), (-27.3, 18.7)]), 0, 1.9),
        # main range on the square, its bell turret
        P(r([(7.6, -12.8), (17.8, -12.6), (16.9, 26.8), (5.9, 27.0)]), 0, 24.0, 6.2, 'hipped'),
        P(s.circle(12.2, 6.5, 1.1, 8), 22.5, 27.6),
        P(s.circle(12.2, 6.5, 1.3, 8), 27.6, 30.5, 2.9, 'cone'),
        # Logis Barrault, east and west parts, corner turret
        P(r([(-10.4, -22.6), (17.6, -22.8), (17.8, -12.6), (-10.4, -12.6)]), 0, 21.4, 5.0, 'gabled'),
        P(r([(-26.4, -23.3), (-10.4, -23.0), (-10.4, -15.2), (-26.4, -15.0)]), 0, 20.2, 3.0, 'hipped'),
        P(s.circle(-25.4, -14.4, 1.2, 8), 0, 17.6),
        P(s.circle(-25.4, -14.4, 1.3, 8), 17.6, 21.2, 3.2, 'cone'),
        # stair tower and turret in the north court
        P(r([(-10.4, -28.6), (-7.6, -28.4), (-6.2, -26.8), (-6.4, -22.5), (-10.4, -22.5)]), 0, 19.0),
        P(s.box(-10.2, -6.7, -27.8, -23.0), 19.0, 26.0, 5.0, 'hipped'),
        P(s.circle(-11.0, -25.0, 1.4, 20), 14.0, 25.0),
        P(s.circle(-11.0, -25.0, 1.6, 20), 25.0, 30.0, 5.0, 'cone'),
        # oriel on the court front, with its pointed roof
        P(s.box(-2.2, 0.8, -23.7, -21.0), 6.0, 20.4, 4.0, 'hipped'),
        # long north range: a high west wall, the roof falling to the court
        slope([(-17.1, -63.6), (-13.6, -63.4), (-15.6, -23.2), (-20.6, -23.4)], 0, 22.0, 1.2, 230),
        slope([(-13.6, -63.4), (-8.0, -63.0), (-10.5, -23.0), (-15.6, -23.2)], 0, 22.0, 6.4, 50),
        # north-west pavilion and the low terrace beside it
        P(r([(-29.2, -42.2), (-19.4, -41.9), (-19.8, -33.0), (-29.1, -33.0)]), 0, 24.6, 3.4, 'hipped'),
        P(r([(-29.1, -33.0), (-19.8, -33.0), (-20.6, -23.4), (-29.1, -23.4)]), 0, 2.6),
        # arcaded range of the north court and the pavilion where it meets the logis
        P(r([(9.7, -44.0), (14.6, -44.0), (15.8, -29.0), (10.2, -29.0)]), 0, 18.5, 2.4, 'gabled'),
        P(r([(11.4, -30.0), (20.9, -30.2), (21.6, -22.6), (11.4, -22.6)]), 0, 22.8, 5.2, 'hipped'),
        # the two wings on the square and the glass entrance between them
        P(r([(17.6, -23.0), (27.5, -22.5), (33.3, -16.7), (34.7, -12.0), (17.6, -12.4)]), 0, 12.0),
        P(r([(17.6, -23.0), (28.6, -22.4), (34.7, -12.0), (17.6, -12.4)]), 12.0, 17.8, 5.8, 'hipped'),
        P(r([(17.4, 1.2), (38.8, 1.9), (42.0, 11.8), (17.2, 13.6)]), 0, 16.8, 5.4, 'hipped'),
        P(s.box(17.4, 20.6, -8.6, -1.8), 0, 5.0),
        # south gallery
        P(r([(-27.3, 18.7), (7.0, 18.4), (7.0, 27.2), (-27.1, 28.0)]), 0, 11.6, 3.0, 'hipped'),
    ]
    out = [(-17.1, -63.6), (-8.0, -63.0), (-10.5, -28.6), (-6.2, -28.1), (-6.5, -22.5), (10.3, -22.4), (9.7, -44.0), (14.6, -44.0),
           (15.8, -30.1), (20.9, -30.2), (22.2, -23.2), (27.5, -22.5), (33.3, -16.7), (34.7, -12.0), (17.8, -12.4), (17.5, 1.2),
           (38.8, 1.9), (42.0, 11.8), (17.2, 13.6), (16.9, 26.8), (-27.1, 28.0), (-27.3, 18.7), (-27.2, -12.6), (-29.1, -23.4), (-29.2, -42.2),
           (-19.4, -41.9)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 240,
        'g': [
            '.....#.....',
            '.....#.....',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '####...####',
            '####...####',
        ],
    }
