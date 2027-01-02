"""Midlands Arts Centre (mac), Cannon Hill Park, Birmingham: a white-roofed L of galleries and studios over a court, a glazed block
and a brick tower on the boating lake, a hexagonal hall with a wide roof, and older theatre blocks along the River Rea.

Plan: the laser heights, placed with the OSTN15 grid, with OpenStreetMap way 81001151 and the aerial. Measured: Environment
Agency 1 m lidar, above the paving of the court (111.3 m above sea level; the lake path is 0.8 m higher): the white roof,
one sloping plane from 9.8 m in the north-east to 13.9 m in the south-west, glazed block 11.3 m, brick tower 10.2 m with a
core of 11.3 m, hexagon roof 10.7 m with a cap of 12.2 m, river blocks 3 to 8.8 m with their slopes, bridge roof 4.5 m.
From photographs: the set-back glass under the hexagon's roof, the round timber stair in the corner of the court and the open
sides of the footbridge. The six folds of the hexagon's roof, within 0.5 m, are drawn flat; the bridge deck is drawn at
ground level, though it crosses a river bed 3.3 m lower. Left out: roof plant, and the open-air arena beside the building.
`along` runs north-east beside the river (bearing 54.6), `out` runs south-east to the lake.
"""


def draw(h):
    s, p = h.site(54.6, 52.4529, -1.9039), h.part
    def roof(edge, line, low, high):
        (a, b), (c, d) = edge, line
        return [p(s.ring([a, b, d, c]), 0, low), s.slope(edge, line, low, high)]
    def white(ring):                                                                       # the measured plane of the white roof
        z = [11.37 - 0.043 * a + 0.04 * o for a, o in ring]
        low, high = round(min(z), 2), round(max(z), 2)
        q = p(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = 11.7
        return [p(s.ring(ring), 0, low), q]
    hexagon = [(15.6, 15.5), (15.6, 24.5), (24.6, 30), (30, 25.3), (33.4, 19.5), (33.4, 15.5), (24.6, 10.3)]
    parts = [
        *white([(-25.6, 1.3), (36.6, 1.3), (36, 17.7), (-25.6, 17.7)]), *white([(-22.9, 17.7), (-3.6, 17.7), (-6.8, 34), (-6.8, 38.5), (-22.9, 38.5)]),
        p(s.circle(-3.6, 19.6, 1.9, 16), 0, 12.2),                                         # timber stair in the corner
        p(s.box(-22.9, -9, 38.5, 48.6), 0, 11.3),                                          # glazed block on the lake
        p(s.box(-9, 0.4, 34, 46.8), 0, 10.2), p(s.box(-6.2, -0.9, 37.6, 43), 10.2, 11.3),  # brick tower
        p(s.box(0.4, 3.8, 36, 46.5), 0, 2.8), p(s.box(-28.4, -22.9, 20.6, 36.6), 0, 3.8),
        p(s.ring([(16, 17.5), (16, 24.8), (24.8, 30.2), (33.2, 25), (33.5, 17.5)]), 0, 7.5),                # hexagonal hall
        p(s.ring(s.inset(hexagon, 1.3)), 7.5, 10), p(s.ring(hexagon), 10, 10.7), p(s.circle(24.5, 20.1, 2.7, 6), 10.7, 12.2),
        p(s.box(-35.6, 5.4, -12.5, 1.3), 0, 7), p(s.box(-35.6, -25.6, 1.3, 4.3), 0, 7), p(s.box(-35.6, -25.6, 4.3, 11.9), 0, 8.1),
        p(s.box(-35.6, -27.2, -17, -12.5), 0, 5.9), p(s.box(-27.2, -5, -17, -12.5), 0, 5.5), p(s.box(-5, 5.4, -19.5, -12.5), 0, 5.5),
        p(s.box(-35.6, -5, -20, -17), 0, 2.9), p(s.box(-31.5, -9.2, -24, -20), 0, 3.2),
        p(s.box(5.4, 12.8, -17.4, -10.8), 0, 5.5), p(s.box(5.4, 19.5, -10.8, 1.3), 0, 6.3),
        *roof(((12.8, -17.6), (29.6, -17.6)), ((12.8, -10), (29.6, -10)), 5.3, 8.8),       # white block by the river
        p(s.box(19.5, 29.6, -10, 1.3), 0, 5.4), s.slope(((19.5, -7.6), (29.6, -7.6)), ((19.5, -2.8), (29.6, -2.8)), 5.5, 7.9),
        p(s.box(29.6, 35.3, -17.6, 1.3), 0, 4.2), s.slope(((33.6, -9.5), (33.6, 1.3)), ((29.6, -9.5), (29.6, 1.3)), 4.2, 6.6),
        p(s.box(15, 22, -20.4, -17.6), 0, 3),
        *[p(s.ring([(9.8, -17.4), (14.2, -17.4), (14.4, -23.5), (17.9, -38.9), (13.4, -39.6), (10.2, -23.5)]), *z) for z in ((0, 0.3), (4.2, 4.5))],   # footbridge
        *[p(s.box(a + d - 0.12, a + d + 0.12, o - 0.12, o + 0.12), 0.3, 4.2) for a, o in ((10.5, -23.7), (11.3, -27.6), (12.2, -31.5), (13, -35.4), (13.7, -39.2)) for d in (0, 3.9)],
    ]
    return {'o': [s.ring([(13.4, -39.6), (17.9, -38.9), (14.4, -23.5), (14.2, -17.6), (15, -17.6), (15, -20.4), (22, -20.4), (22, -17.6), (35.3, -17.6),
                          (35.3, 1.3), (36.6, 1.3), (36, 17.7), (33.6, 17.7), (33.2, 25), (24.8, 30.2), (16, 24.8), (16, 17.7), (-2.6, 17.9),
                          (-1.7, 19.6), (-2.6, 21.3), (-4.3, 21.4), (-6.8, 34), (0.4, 34), (0.4, 36), (3.8, 36), (3.8, 46.5), (-9, 46.8), (-9, 48.6),
                          (-22.9, 48.6), (-22.9, 36.6), (-28.4, 36.6), (-28.4, 20.6), (-22.9, 20.6), (-22.9, 17.7), (-25.6, 17.7), (-25.6, 11.9),
                          (-35.6, 11.9), (-35.6, -20), (-31.5, -20), (-31.5, -24), (-9.2, -24), (-9.2, -20), (-5, -19.5), (5.4, -19.5), (5.4, -17.4),
                          (9.8, -17.4), (10.2, -23.5)])],
            'p': parts, 'v': 330,
            'g': ['###.......#',
                  '###...#.###',
                  '###########',
                  '#####.###.#',
                  '#.#########',
                  '#####.###.#',
                  '#.###.###.#',
                  '#####.###.#']}
