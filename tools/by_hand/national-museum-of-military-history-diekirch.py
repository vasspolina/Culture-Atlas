"""Musee national d'histoire militaire, 10 Bamertal, Diekirch, in the former brewery of the town.

Along the forecourt, end to end under steep roofs: the museum's rebuilt block (white below, grey above, solar panels on the
roof) and the old brewery house of rough masonry, a storey higher in the eaves; behind them three long workshop halls side
by side, each under its own ridge, and the brewery's round brick chimney. Across the lane stands a small glazed hall.

Measured: every roof height from the national lidar survey of Luxembourg (2024, half-metre grid, height above ground); the
outline from OpenStreetMap, which fits it. Seen in photographs: the front from the street, with the chimney (Visit
Luxembourg, liberationroute.com), the glazed hall across the lane and the older state before the rebuilding (Flickr), and
all roofs from above (Esri World Imagery). Estimated: the chimney, which the lidar surface leaves out: its foot is placed
from the air photograph and its height, 33 m, from the street photograph against the measured roofs. The back was seen from
the air only. The neighbour the glazed hall leans on is left out.

`along` runs east-north-east, away from the street (bearing 60), `out` south-south-east, along the front.
"""


def draw(h):
    s = h.site(60, 49.87095, 6.15985)
    part, box = h.part, s.box
    p = []

    def lean(a0, a1, o0, o1, top, rise, to):
        p.append([[box(a0, a1, o0, o1)], 0, top, rise, 'skillion', to, 0])

    # The rebuilt block: two unequal slopes from one ridge, and the lift housing at the back.
    lean(-25, -12.5, -28.9, -6.6, 14.2, 5, 240)
    lean(-12.5, 3.4, -28.9, -15.4, 14.2, 5.8, 60)
    lean(-12.5, -4, -15.4, -6.6, 13.8, 3.6, 60)
    p.append(part(box(-4, 1.6, -15.6, -11.2), 0, 11.5))
    # The old brewery house, and the low glazed entrance along its front.
    p.append([[box(-20.4, -4.8, -6.8, 19.1)], 0, 15.8, 4.7, 'gabled', None, 0])
    p.append(part(s.ring([(-26.2, -6.1), (-20.4, -6.4), (-20.3, 12.5), (-23.5, 12.7), (-25.2, 6), (-22.9, 5.3)]), 0, 3.7))
    # The three halls behind.
    for o0, o1, top in ((-11.4, -2.6, 7.8), (-2.6, 6, 8), (6, 14.7, 8.3)):
        p.append([[box(-4.8, 32, o0, o1)], 0, top, 2.5, 'gabled', None, 0])
    # The low yard building at the side, and the brick chimney.
    p.append(part(s.ring([(-2.8, 14.7), (9, 14.7), (9.1, 22.6), (.5, 22.4), (-2.8, 18)]), 0, 2.4))
    for z0, z1, r in ((0, 4, 1.7), (4, 14, 1.35), (14, 24, 1.15), (24, 32, .95), (32, 33, 1.15)):
        p.append(part(s.circle(10.8, 18.9, r, 16), z0, z1))
    # The glazed hall across the lane.
    p.append([[s.ring([(-31.2, -37.8), (-15.2, -37.8), (-15.2, -33.1), (-31.2, -33.1)])], 0, 4.9, .7, 'skillion', 150, 0])

    outline = [s.ring([(-25, -28.9), (3.4, -28.9), (3.4, -11.4), (32, -11.4), (32, 14.7), (12.5, 14.7), (12.5, 20.6), (9.1, 20.6), (9.1, 22.6), (.5, 22.4), (-2.8, 18), (-4.8, 18),
                       (-4.8, 19.1), (-20.4, 19.1), (-20.4, 12.5), (-23.5, 12.7), (-25.2, 6), (-22.9, 5.3), (-26.2, -6.1), (-25, -6.2)]),
               s.ring([(-31.2, -37.8), (-15.2, -37.8), (-15.2, -33.1), (-31.2, -33.1)])]
    # The street front: the long new block, the brewery house beside it, the chimney over both.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.###.',
            '.####.#####',
            '######.####',
            '#.#.##.#.##',
            '######.####',
            '######.#.##',
            '######.####']
    return {'o': outline, 'p': p, 'v': 100, 'g': mark}
