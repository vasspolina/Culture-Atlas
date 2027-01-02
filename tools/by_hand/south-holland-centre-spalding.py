"""South Holland Centre, 23 Market Place, Spalding: theatre with a white front, a bowed window over the doors, a glass stair
hall on its left and a slim glass clock tower between the two.

Outline: OpenStreetMap way 415527586, with the lidar for what stands inside it. Measured: Environment Agency 1 m lidar,
moved about 2 m onto the map, above the paving of the Market Place (6.9 m above sea level): main roof 15.2 m, block over
the stage side 18.1 m, upper roof behind the white front 16.0 m, white front 14.2 m, brick stair tower
at the back 16.9 m, south block 16.1 m. The laser passes through glass, so the glass hall (10.8 m), the clock tower
(17 m, where one echo gives 16.3 m) and its clock (to 18.8 m) are read from photographs against the white front.
Estimated: the bowed window and its two columns, the steps, and the long balcony and its roof at the back, from one
photograph. The ground behind, by the river, is 1.7 m lower; the drawing stands on the level of the Market Place.
`along` runs east-south-east from the Market Place to the back (bearing 114), `out` runs south along the front.
"""
import math


def draw(h):
    s, p = h.site(114, 52.786738, -0.150255), h.part

    def bow(half, deep, z0, z1):      # a shallow curve standing out from the front wall
        r = (half * half + deep * deep) / (2 * deep)
        t = math.asin(half / r)
        return p(s.ring([(-22.4 + r - deep - r * math.cos(t * i / 6), 2.6 + r * math.sin(t * i / 6)) for i in range(-6, 7)]), z0, z1)

    clock = p(s.box(-22.8, -21.2, -4.4, -2.8), 17, 18.8, 0.9, 'round')
    clock[6] = 1                                                             # its round face to the front
    parts = [
        p(s.ring([(-14.8, -9.3), (19.8, -9.3), (19.8, 5.4), (17.8, 9.8), (12.4, 9.8), (12.4, 7.9), (-14.8, 7.9)]), 0, 15.2),
        p(s.box(6.5, 12.4, 7.9, 10.4), 0, 16.1),
        p(s.box(-13.6, -8.7, -8.3, -2), 15.2, 18.1),
        p(s.box(-17.6, -14.8, -9.1, -2.6), 0, 14.7),
        p(s.box(-22.4, -14.8, -2.6, 7.7), 0, 14.2),                          # the white front
        p(s.box(-18.4, -14.8, -2.6, 4.6), 14.2, 16),
        p(s.box(-22.6, -17.6, -8.8, -2.6), 0, 10.8),                         # glass stair hall
        p(s.box(-23.2, -20.8, -4.8, -2.4), 0, 17),                           # clock tower
        clock,
        bow(3.1, 1.4, 4.6, 11.2), bow(4.1, 1.9, 11.2, 11.7),
        *[p(s.circle(-24, o, 0.15, 8), 0, 11.2) for o in (0.6, 4.6)],
        p(s.box(-24.3, -22.4, -0.6, 5.8), 0, 0.6), p(s.box(-24.7, -24.3, -0.6, 5.8), 0, 0.4), p(s.box(-25.1, -24.7, -0.6, 5.8), 0, 0.2),
        p(s.box(16, 22.3, -9.6, -6.1), 0, 16.9),                             # brick stair tower at the back
        p(s.box(19.8, 21.6, -6.1, 5.4), 8, 8.3), p(s.box(19.8, 22, -6.1, 5.4), 11.4, 11.6),
    ]
    return {'o': [s.ring([(-25.1, -0.6), (-22.4, -0.6), (-22.6, -2.4), (-23.2, -2.4), (-23.2, -4.8), (-22.6, -4.8), (-22.6, -8.8), (-17.6, -8.8), (-17.6, -9.3),
                          (16, -9.3), (16, -9.6), (22.3, -9.6), (22.3, -6.1), (21.6, -6.1), (21.6, 5.4), (19.8, 5.4), (17.8, 9.8), (12.4, 9.8), (12.4, 10.4),
                          (6.5, 10.4), (6.5, 7.9), (-22.4, 7.7), (-22.4, 5.8), (-25.1, 5.8)])],
            'p': parts, 'v': 100,
            'g': ['...#.......',
                  '..###......',
                  '...#.......',
                  '...########',
                  '######...##',
                  '#.##.#####.',
                  '#.##.#.#.##',
                  '#.##.#.#.##',
                  '#.##.#.#.##',
                  '#.##.#####.',
                  '######.#.##']}
