"""Musee Rolin, Autun: the late medieval Hotel Rolin, two steep slate wings that meet at an octagonal stair tower,
and the Hotel Lacomme, plainer ranges round a second court with a long front on the place Saint-Louis.

Sources: photographs of both courts, the front on the square and several from the air (structurae.net, autun.com,
lunetoile.com, lesechos.fr, lejsl.com, cathedrale.autun-art-et-histoire.fr); OpenStreetMap's outline; IGN's aerial
photograph and LiDAR HD surface. Measured, to about half a metre: the outline and the roofs. Estimated from
photographs: the stair tower (eaves 14.3 m, tip 22 m), the dormers and the gate wall. The round former prison, the
house in front of it and the former courthouse are being joined to the museum by building works not yet finished
(opening announced for about 2030), so they are left out.

Frame: h.site(90, 46.94575, 4.29936111): `along` is east, `out` is south, in metres.
"""


def draw(h):
    s = h.site(90, 46.94575, 4.29936111)
    P = h.part
    r = s.ring

    def dormer(a, o, ux, uy, width, depth, base, top):
        """A dormer on a wall at (a, o); (ux, uy) points out of the wall."""
        w = width / 2
        q = P(r([(a - uy * w, o + ux * w), (a - uy * w - ux * depth, o + ux * w - uy * depth),
                 (a + uy * w - ux * depth, o - ux * w - uy * depth), (a + uy * w, o - ux * w)]), base, top, 1.8, 'gabled')
        return q
    p = [
        # Hotel Rolin: wing on the street, north wing in slate, its tiled east end
        P(r([(-24.0, -30.5), (-16.4, -33.0), (-9.3, -10.8), (-16.9, -8.3)]), 0, 19.2, 9.6, 'gabled'),
        P(r([(-21.6, -25.6), (-10.2, -30.8), (-14.2, -39.5), (-25.6, -34.4)]), 0, 17.5, 7.6, 'gabled'),
        P(r([(-14.0, -29.6), (2.4, -36.6), (-0.9, -44.3), (-17.4, -38.2)]), 0, 15.6, 7.0, 'hipped'),
        P(r([(-15.8, -39.4), (-14.6, -43.4), (-10.3, -45.0), (-8.4, -41.0)]), 0, 9.3),
        # stair tower
        P(s.circle(-13.4, -28.6, 2.2, 8), 0, 14.3),
        P(s.circle(-13.4, -28.6, 2.5, 8), 14.3, 22.0, 7.6, 'cone'),
        # dormers on the court
        dormer(-11.8, -18.6, 0.95, -0.316, 2.4, 3.6, 8.0, 14.4),
        dormer(-13.8, -24.6, 0.95, -0.316, 2.2, 3.2, 8.0, 13.8),
        dormer(-9.9, -30.8, 0.414, 0.911, 2.2, 3.2, 8.0, 13.8),
        # round tower at the north-west corner and the low link to it
        P(s.circle(-24.3, -39.3, 3.3, 30), 0, 11.6),
        P(s.circle(-24.3, -39.3, 3.6, 30), 11.6, 15.8, 4.0, 'cone'),
        P(r([(-26.8, -37.6), (-25.6, -32.8), (-20.6, -34.6), (-21.8, -38.0)]), 0, 6.2),
        # range between the two courts
        P(r([(-15.3, -9.4), (-12.4, -3.1), (0.6, -9.1), (-2.3, -15.4)]), 0, 16.0, 4.6, 'gabled'),
        # Hotel Lacomme: east range and the front on the square
        P(r([(-4.6, -12.6), (0.9, -16.6), (12.2, 0.4), (6.0, 4.0)]), 0, 14.8, 4.6, 'hipped'),
        P(r([(-8.4, 8.0), (8.6, -3.4), (14.9, 4.3), (-4.3, 17.2)]), 0, 15.2, 5.2, 'hipped'),
        # gate wall on the street
        P(r([(-12.5, -3.2), (-11.9, -3.4), (-7.9, 8.0), (-8.5, 8.2)]), 0, 3.6),
        P(r([(-11.5, -0.4), (-10.5, -0.8), (-9.2, 3.0), (-10.2, 3.4)]), 0, 5.0),
    ]
    out = [(-24.0, -30.5), (-16.9, -8.3), (-15.3, -9.4), (-12.5, -3.2), (-8.4, 8.0), (-4.3, 17.2), (14.9, 4.3), (12.2, 0.4), (0.9, -16.6), (-8.2, -12.4),
           (-9.3, -10.8), (-14.4, -26.6), (-11.2, -28.6), (-10.2, -30.8), (2.4, -36.6), (-0.9, -44.3), (-10.3, -45.0), (-14.6, -43.4),
           (-15.8, -39.4), (-21.0, -37.4), (-21.4, -40.9), (-24.3, -42.6), (-27.2, -40.9), (-26.8, -37.6), (-25.6, -32.8)]
    return {
        'o': [r(out), r([(-12.4, -3.1), (-7.9, 8.0), (4.4, -0.2), (-0.8, -8.4)])],
        'p': p,
        'v': 290,
        'g': [
            '.....#.....',
            '.....#.....',
            '....###....',
            '##..###..##',
            '###.###.###',
            '#.#####.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####',
            '#.#.###.#.#',
            '#####.#####',
        ],
    }
