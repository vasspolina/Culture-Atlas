"""Chateau de Belcastel, on its rock above the village and the Aveyron: a medieval castle, a ruin until the architect
Fernand Pouillon bought it in 1974 and rebuilt it.

A square keep stands over a flat-roofed hall block; a tall thin round tower and a stouter one hold the corners of the
curtain wall to the south, a walled platform with a low drum and a corner turret runs out to the east, and a ruined
court with a small round tower and a garden terrace lie to the west.

Sources: photographs on chateaubelcastel.com (one across the valley, one from a drone), tourisme-aveyron.com (from the
air on the west, and across the valley on the south) and les-plus-beaux-villages-de-france.org; the outline from the
French cadastre as OpenStreetMap has it; IGN's aerial photograph and LiDAR HD surface. Measured, to about half a metre:
the roofs, towers and platforms. The rock slopes: height 0 is taken at 446.6 m above the sea, the foot of the south
round tower, so the entrance court lies at 9 and the garden terrace at 4 (the west wall goes about 4 m lower still).
Estimated: thickness of walls, the floor of the ruined court. Trees, pool and sculpture are left out.

Frame: h.site(0) at 44.388889, 2.336111: `along` is north, `out` is east, in metres.
"""
import math


def draw(h):
    s = h.site(0, 44.388888888, 2.336111111)
    P = h.part
    r = s.ring

    def wall(a, b, w, base, top):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        x, y = -(b[1] - a[1]) / L * w / 2, (b[0] - a[0]) / L * w / 2
        return P(r([(a[0] + x, a[1] + y), (b[0] + x, b[1] + y), (b[0] - x, b[1] - y), (a[0] - x, a[1] - y)]), base, top)
    p = [
        # garden terrace on its retaining wall
        P(r([(-18, -30.5), (-22, -29.5), (-25.5, -25), (-26, -18), (-24.5, -8), (-22, -0.3), (-10, -0.3), (-12.6, -8), (-15.5, -20), (-9, -28)]), 0, 4.0),
        # ruined court to the west, with its low round tower
        P(r([(-15.6, -19.6), (-17, -22), (-15, -23.5), (-13.3, -24.7), (-7.9, -29.4), (-6.3, -27.5), (-4.5, -26), (-3, -23.4), (-6.5, -19.8)]), 0, 7.0),
        wall((-16.4, -23.2), (-8.0, -28.6), 1.1, 0, 9.8),
        wall((-8.0, -28.6), (-3.2, -23.6), 1.1, 0, 9.8),
        P(s.circle(-16.7, -22.0, 2.0, 24), 0, 10.0),
        # hall block: two flat roofs, a raised room, the parapet to the south-west
        P(r([(-15.4, -19.6), (-13.0, -10.6), (-1.6, -10.6), (0.2, -14.5), (-1.0, -19), (-4.5, -21.5), (-6.5, -19.6)]), 0, 19.0),
        P(r([(-15.4, -19.6), (-13.0, -10.6), (-11.8, -10.6), (-14.1, -19.6)]), 19.0, 20.6),
        P(s.box(-4.0, -0.2, -18.0, -11.6), 19.0, 22.0),
        P(r([(-4.5, -21.5), (-3.0, -23.4), (1.2, -28.7), (17.4, -22.0), (14.1, -11.9), (11.6, -13.8), (10.0, -18.0), (2.6, -20.0), (-1.0, -19.0)]), 0, 18.4),
        wall((1.4, -28.1), (17.0, -21.7), 1.0, 18.4, 19.4),
        P(r([(17.4, -22.0), (14.1, -11.9), (12.7, -12.9), (15.2, -21.0)]), 18.4, 21.0),
        P(r([(-1.0, -19.0), (2.6, -20.0), (2.0, -10.8), (-1.6, -10.6), (0.2, -14.5)]), 0, 13.0),
        # keep
        P(r([(2.6, -19.5), (11.2, -17.0), (9.2, -9.1), (1.4, -11.3)]), 0, 36.0),
        # tall round tower
        P(s.circle(-13.4, -8.9, 2.3, 28), 0, 24.0),
        # entrance court, curtain and the stout round tower
        P(r([(-12.0, -10.6), (9.2, -10.6), (9.2, 0.4), (4.5, 1.6), (-2.2, 2.0), (-9.0, 2.0)]), 0, 9.0),
        P(r([(-12.2, -8.0), (-9.4, 2.5), (-6.8, 2.5), (-9.4, -8.6)]), 0, 14.4),
        P(r([(-12.2, -8.0), (-9.4, 2.5), (-8.4, 2.5), (-11.2, -8.2)]), 0, 16.6),
        P(s.circle(-5.6, 4.8, 3.6, 32), 0, 21.6),
        P(s.box(-3.4, 1.8, -0.4, 2.8), 0, 18.0),
        P(s.circle(1.8, 2.0, 2.1, 24), 0, 18.0),
        P(s.box(1.8, 9.2, -1.4, 1.0), 0, 16.0),
        P(s.circle(6.4, 0.7, 1.7, 20), 0, 16.0),
        # walled platform to the east, its drum and turret
        P(r([(9.0, -9.0), (11.6, -13.8), (20.7, -6.7), (24.4, -4.0), (26.1, -0.7), (29.6, 4.1), (28.8, 6.3), (22.3, 9.9), (9.0, 0.5)]), 0, 15.6),
        wall((12.6, -13.0), (18.6, -8.0), 1.3, 15.6, 20.0),
        wall((8.8, 0.0), (22.3, 9.2), 1.2, 15.6, 17.0),
        wall((22.3, 9.2), (29.0, 5.4), 1.2, 15.6, 17.6),
        wall((24.6, -2.6), (29.4, 4.2), 1.3, 0, 19.6),
        P(s.circle(21.1, -3.1, 3.6, 32), 0, 21.2),
        P(s.circle(29.6, 4.8, 1.4, 16), 0, 22.0),
    ]
    return {
        'o': [r([(-18, -30.5), (-22, -29.5), (-25.5, -25), (-26, -18), (-24.5, -8), (-22, -0.3), (-10.3, -0.3), (-9.4, 6.2), (-7.1, 8.4),
                 (-4, 8.4), (-2.2, 5), (1.5, 4.2), (6.4, 2.4), (9.0, 0.5), (22.3, 9.9), (30.2, 6.4), (30.9, 4.4), (26.1, -0.7), (24.4, -4.0),
                 (20.7, -6.7), (14.1, -11.9), (17.4, -22.0), (1.2, -28.7), (-3.0, -23.4), (-7.9, -29.4), (-12, -30)])],
        'p': p,
        'v': 312,
        'g': [
            '......###..',
            '......###..',
            '.#....#.#..',
            '.#....###..',
            '.#..#####..',
            '.#####.##..',
            '.#.#.####..',
            '.########.#',
            '#####.#####',
            '#####.#####',
            '###########',
        ],
    }
