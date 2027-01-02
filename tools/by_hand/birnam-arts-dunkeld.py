"""Birnam Arts, Station Road, Birnam by Dunkeld: the stone Birnam Institute with its big arched gable, and beside it the long
rounded hall clad in timber, joined by a low glazed link.

Outline: OpenStreetMap ways 136618833 (the institute, tagged as the library inside it) and 335592451. Measured: Scottish
Government 1 m lidar (phase 1), placed with the OSTN15 grid, above the terrace at the institute's door (59.5 m above sea
level): institute's ridge 10.4 m and side wings 9.9 m, hall 7.0 m at the eaves and 9.4 m along its ridge, west range 8.7 m,
link 6.2 m, low north wing 3.1 m. The road falls 2.5 m to the north, so the hall stands taller from there. Photographs
of the road front show which gables face it. Estimated: the eaves of the institute (6.7 m, from the slopes in the
lidar and a photograph) and the edges of the north wing, partly under trees. Left out: roof vents, chimneys, steps and terrace walls.
`along` runs east-south-east towards the road (bearing 104.6), `out` runs south along it.
"""
import math


def draw(h):
    s, p = h.site(104.6, 56.5583, -3.5776), h.part
    # the hall: straight sides and round ends, its roof two slopes with a fan at each end
    north = [(7.6 - 7.3 * math.cos(math.pi * i / 10), -23.3 - 7.3 * math.sin(math.pi * i / 10)) for i in range(11)]
    south = [(7.6 + 7.3 * math.cos(math.pi * i / 10), -12.4 + 7.3 * math.sin(math.pi * i / 10)) for i in range(11)]
    n, t = (7.6, -23.3), (7.6, -12.4)
    roof = [s.slope([(a, n[1]), (a, t[1])], [n, t], 7, 9.4) for a in (0.3, 14.9)]
    for end, top in ((north, n), (south, t)):
        for a, b in zip(end, end[1:]):
            q = s.slope([a, b], [top, (top[0] + b[0] - a[0], top[1] + b[1] - a[1])], 7, 9.4)
            q[0] = [s.ring([a, b, top])]
            roof.append(q)
    wing = [(-5.8, -20.7), (-6.4, -22.2), (-3.2, -26.8), (8.9, -43.5), (8.9, -29), (1, -22)]
    link = [(-4.9, -20.7), (1, -20.7), (1, -8), (7.3, -6), (7.3, -1.5), (-4.9, -1.5)]
    parts = [
        p(s.ring(north + south), 0, 7), *roof,
        p(s.box(-12.1, -4.9, -20.7, 3.4), 0, 8.7, 1.7, 'gabled'),
        p(s.ring(link), 0, 6.2),
        p(s.ring(wing), 0, 3.1),
        p(s.box(-7, 9.5, 2.5, 10.2), 0, 10.4, 3.7, 'gabled'),                # institute, its arched gable to the road
        p(s.box(-5.5, 0.5, -1.5, 6.2), 0, 9.9, 3.2, 'gabled'),
        p(s.box(1.2, 8.6, -1.5, 6.2), 0, 9.9, 3.3, 'gabled'),
    ]
    return {'o': [s.ring([(-12.1, 3.4), (-12.1, -20.7), (-6, -20.7), (-6.4, -22.2), (-3.2, -26.8), (8.9, -43.5), (8.9, -30.5)] + north[6:] + south[:6]
                         + [(7.3, -5), (7.3, -1.5), (8.6, -1.5), (8.6, 2.5), (9.5, 2.5), (9.5, 10.2), (-7, 10.2), (-7, 3.4)])],
            'p': parts, 'v': 290,
            'g': ['..#........',
                  '.###.......',
                  '#######....',
                  '#.###.#####',
                  '#...#######',
                  '#.#.#######',
                  '#.#.#######',
                  '#######...#',
                  '#.#.###...#']}
