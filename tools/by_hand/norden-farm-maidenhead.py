"""Norden Farm Centre for the Arts, Altwood Road, Maidenhead: a theatre of plain brick, timber and slate-clad boxes between a
Georgian farmhouse and an 18th-century weatherboarded barn, with low tiled foyers round a yard. Opened on 17 September 2000
(the centre's site); by Xobo Architecture with Paul Jenkins of Architecture for the Arts (Xobo's site).

Plan: the laser heights, placed with the OSTN15 grid, with OpenStreetMap way 49157906 and the aerial. The farmhouse
(way 49158120) is mapped about 3 m too far west. Measured: Environment Agency 1 m lidar, above the yard (40.3 m above sea
level): theatre 8.2 m, brick box 6.3 m, clad box 5.5 m, barn 7.5 m, farmhouse 9.6 m (its own ground is 0.6 m higher),
foyers 6 m and 5.1 m, every eave and slope. From photographs of the yard: the overhang of the clad box, the curved white
wall in front of it, the glass link, which the laser passes through (3.5 m), and the porch on columns.
Left out: a low flat-roofed block behind the farmhouse, whose use is not known, and the neighbours' barns to the west.
`along` runs east-south-east beside the barn and Altwood Road (bearing 108.6), `out` runs south to the road. The theatre (`t`) and
the farmhouse (`f`) are turned by 22.5 and 16.5 degrees.
"""


def draw(h):
    lat, lon = 51.5154, -0.746087
    s, t, f, p = h.site(108.6, lat, lon), h.site(131.1, lat, lon), h.site(125.1, lat, lon), h.part
    def roof(g, edge, line, low, high):
        (a, b), (c, d) = edge, line
        return [p(g.ring([a, b, d, c]), 0, low), g.slope(edge, line, low, high)]
    parts = [
        p(t.box(-29.7, -14.8, -40.8, -18.2), 0, 8.2, 0.8, 'gabled'),                       # theatre
        p(t.box(-35.3, -29.7, -45.3, -38), 0, 5.4), p(t.box(-35.5, -29.7, -38, -31.5), 0, 3.1),
        p(t.box(-32.3, -29.7, -31.5, -18.7), 0, 2.7), p(t.box(-14.8, -11.5, -39.6, -23.5), 0, 3.6),
        p(s.ring([(2.4, -45.9), (9.7, -45.7), (9.3, -28), (-4, -28), (2.4, -43)]), 0, 2.7),
        p(t.box(-26.5, -20.8, -18.2, -12), 0, 6.3),                                        # brick box
        p(t.box(-20.8, -8.3, -18.2, -10.9), 0, 2.4), p(t.box(-20.8, -8.3, -18.2, -9.3), 2.4, 5.5),       # clad box
        p(t.box(-14.8, -8.3, -23.5, -18.2), 0, 5.4),
        p(t.ring([(-17.7, -7.7), (-15.4, -8.3), (-13, -8.5), (-10.8, -8.4), (-10.8, -8.1), (-13, -8.2), (-15.4, -8), (-17.6, -7.4)]), 0, 4.6),
        p(s.box(-7.3, 8.4, -32, -19.6), 0, 6, 3.3, 'hipped'),                              # tiled foyers
        p(s.box(-1.6, 7.6, -18.8, -1), 0, 5.1, 2.7, 'hipped'), p(s.box(-1.6, 8, -19.6, -18.2), 0, 2.7),
        p(s.box(-7.3, -1.4, -5.2, 4.8), 0, 3.2, 1.2, 'gabled'),
        p(s.box(-1.4, 4, -2, 4.8), 0, 3.9, 1.6, 'gabled'), p(s.box(4, 8.6, -1.2, 4.8), 0, 3.8, 1.2, 'gabled'),
        *roof(s, ((-21.4, 4.2), (9.1, 4.2)), ((-21.4, 10), (9.1, 10)), 1.9, 7.5),          # barn
        *roof(s, ((-21.4, 13.4), (9.1, 13.4)), ((-21.4, 10), (9.1, 10)), 4, 7.5),
        *[p(s.box(a - 2.3, a + 2.3, 3.7, 9), 0, 5.5, 2, 'gabled') for a in (-11.9, 1.3)],
        p(f.box(-42.2, -30.6, -23.6, -12.4), 0, 9.6, 3.9, 'gabled'),                       # farmhouse
        p(f.box(-37.9, -34.9, -12.4, -10.9), 2.9, 3.9, 0.6, 'gabled'),                     # its porch
        *[p(f.circle(a, -11.2, 0.17, 10), 0, 2.9) for a in (-37.6, -36.9, -35.9, -35.2)],
        p(s.ring([(-24.9, -28.5), (-18, -28.5), (-17.5, -25), (-24.4, -25)]), 0, 3.5),     # glass link
    ]
    parts[-6][6] = 1                                                                       # the porch's gable faces the yard
    return {'o': [s.ring([(-15.3, -55.4), (-10, -53.3), (-11.6, -49), (2, -43.5), (2.4, -46), (9.8, -45.8), (9.3, -28), (8.5, -28), (8.4, -19.6),
                          (7.7, -18.2), (7.7, -1.3), (8.6, -1.3), (8.7, 4.1), (9.2, 4.1), (9.2, 13.4), (-21.4, 13.4), (-21.5, 4.1), (-7.3, 4.1),
                          (-7.3, -5.3), (-1.6, -5.3), (-1.6, -17.2), (-4.2, -11.8), (-15.4, -16.7), (-14.8, -19.2), (-19.9, -21.3), (-18.4, -25),
                          (-24.5, -25), (-25.7, -20.6), (-36.9, -23.9), (-33.8, -34.7), (-22.6, -31.5), (-23.4, -28.6), (-20.4, -28.6),
                          (-22.7, -29.8), (-17.8, -41.5), (-20.8, -42.9)])],
            'p': parts, 'v': 35,
            'g': ['..#........',
                  '.###.......',
                  '#####.#####',
                  '#####.#####',
                  '#.#.##.#.##',
                  '#####..#.##',
                  '##.##..#.##']}
