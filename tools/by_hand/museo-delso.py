"""Museo Delso, L'Alfas del Pi: the house of the painter and sculptor Pedro Delso, at the top of a lane of sculptures.

Which house it is: photographs of the museum (turideer.com, oddvar-schjolberg.com, the museum's Facebook page) show an
ochre house with a gabled two-storey block, a low flat-roofed wing with three windows, an open arched pavilion and,
beside the steps, a small tower with battlements. The state aerial photograph (PNOA) shows that house at the end of
the lane, about 150 m north of the pin. OpenStreetMap does not map it.
Measured: the walls, from the Spanish cadastre (parcel 0017010YH57E); the roof heights, from the state lidar (2.5 m
cells): ridge 6.4 m, south wing 3.3 to 4.6 m, pavilion wing about 2.5 m. Estimated: the slopes between the lidar
points, and the tower, whose place (south of the pool) is read from the aerial and whose height (5.4 m) from a
photograph. Left out: the pool, the steps, the garden and its sculptures, and the painted studio 110 m down the lane,
which the cadastre gives to the next property.

`along` runs east-south-east (bearing 104.5) with the north wall; `out` runs south-south-west, down the garden.
"""


def draw(h):
    s = h.site(104.5, 38.5919, -0.11658)
    part = h.part
    N, S = 14.5, 194.5     # down to the north, down to the south

    def pent(a0, a1, o0, o1, low, high, way):
        return [[s.box(a0, a1, o0, o1)], 0, high, round(high - low, 2), 'skillion', way, 0]

    p = [
        pent(-9.7, -2.1, -10.4, -3.4, 4.0, 6.4, N),        # the two-storey block, its long slope to the north
        pent(-9.7, -2.1, -3.4, 0.0, 5.0, 6.0, S),          # and the short one to the south
        part(s.box(-8.6, -1.9, 0.0, 3.0), 0, 4.6),         # the south wing steps down
        part(s.box(-8.6, -1.9, 3.0, 12.2), 0, 3.6),
        pent(-2.1, 3.0, -10.4, -4.6, 2.7, 3.6, S),         # the low range and porch in the corner
        pent(-2.1, 0.6, -4.6, -0.6, 2.4, 2.7, S),
        [[s.box(3.0, 14.0, -10.4, -5.0)], 0, 3.1, 0.9, 'gabled', None, 0],   # the open pavilion wing
        part(s.box(0.4, 2.6, 17.9, 20.1), 0, 4.7),         # the tower
        part(s.box(0.2, 2.8, 17.7, 20.3), 4.7, 5.0),
    ]
    # Its battlements: a merlon on each corner.
    for a in (0.2, 2.1):
        for o in (17.7, 19.6):
            p.append(part(s.box(a, a + 0.7, o, o + 0.7), 5.0, 5.5))
    outline = [s.ring([(-9.7, -10.4), (14, -10.4), (14, -5), (3, -5), (3, -4.6), (0.6, -4.6), (0.6, -0.6), (-1.9, -0.6),
                       (-1.9, 12.2), (-8.6, 12.2), (-8.6, 0), (-9.7, 0)]),
               s.box(0.2, 2.8, 17.7, 20.3)]
    # The battlemented tower with the gable behind it.
    mark = ['#.#.#......',
            '#####......',
            '#####..#...',
            '.###..###..',
            '.###.#####.',
            '.###.##.##.',
            '.###.#####.',
            '.###.#.#.#.',
            '.###.#.#.#.',
            '###########']
    # From the foot of the steps, looking north-west.
    return {'o': outline, 'p': p, 'v': 320, 'g': mark}
