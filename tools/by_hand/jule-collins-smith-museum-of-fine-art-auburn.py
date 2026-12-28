"""Jule Collins Smith Museum of Fine Art, Auburn University, 901 South College Street, Auburn, Alabama.

A long stone building between a forecourt and a lake. One metal roof slopes up from the low entrance front to the tall
galleries over the lake, and turns up again at both ends, where a curved roof caps each end wall. In the middle a square
lantern under an arched roof stands over the entrance hall; low wings spread left and right of the door.

Measured, from the USGS laser scan of 2018 (GA_Central_2_2018), in metres above the paving before the entrance: every wall
line and roof slope, the eaves at the door 4.5, the galleries over the lake 9.8, the lantern 12.85, the two end walls 11,
the low rooms 4.1 to 6. The ground falls behind the two ends by 4 to 5 m; the drawing stands on the level of the entrance.
Estimated from photographs: how far the lantern's roof hangs over its walls (1 m), and the depth of its front bay.
OpenStreetMap (way 131619666) follows the building to within a metre.
Left out: windows, louvres, the lettered front, sunshades, the pool and its sculpture, garden walls.
Seen: the entrance side, the lake side and the north end; the south end only from the air and in the scan.

`along` runs north (bearing 1.2), `out` runs east, to the forecourt.
"""


def draw(h):
    s = h.site(1.2, 32.5877, -85.4838)
    part, box, ring = h.part, s.box, s.ring

    def slope(pts, top, low, down):     # one tilted roof plane on its walls; `down` is the bearing it falls towards
        return [[ring(pts)], 0, top, round(top - low, 2), 'skillion', down, 0]

    p = [
        slope([(-38.4, .3), (-26.9, .3), (-26.9, -9), (-.3, -9), (-.3, -.7), (49.1, -.7), (35.6, 12.8), (21.4, 12.8), (21.4, 13.3),
               (-25.4, 13.3)], 9.8, 4.45, 91.2),
        slope([(-38.4, .3), (-25.4, 13.3), (-25.4, 21.3), (-43.4, 21.3), (-43.4, 13.4), (-38.4, 13.4)], 8.8, 4.45, 1.2),
        slope([(49.1, -.7), (49.1, 12.8), (35.6, 12.8)], 7.7, 4.5, 181.2),
        # The end walls under their curved roofs.
        part(box(-43.4, -38.4, .3, 13.4), 0, 11, .6, 'round'),
        part(box(49.1, 53.4, .8, 12.4), 0, 11.05, .6, 'round'),
        # Low rooms on the lake side, and the wings beside the entrance.
        part(box(-34.2, -26.9, -4.8, .3), 0, 6),
        part(ring([(10.4, -9), (35, -9), (35, -4.2), (41.9, -4.2), (41.9, -.7), (10.4, -.7)]), 0, 4.7),
        part(ring([(-25.4, 13.3), (-12.3, 13.3), (-12.3, 14.5), (-15, 16.5), (-18.9, 18.3), (-21.8, 20), (-24.6, 21.3), (-25.4, 21.3)]), 0, 4.1),
        part(ring([(21.4, 12.8), (41.3, 12.8), (41.3, 15.6), (32.7, 15.6), (32.7, 20), (29, 18.8), (24.5, 16.9), (21.4, 15.5)]), 0, 4.1),
        # The lantern over the entrance hall.
        part(box(-.3, 10.4, -5.4, 1.6), 0, 11.3),
        part(box(2.2, 7.6, 1.6, 2.4), 0, 11.3),
        part(box(-1.5, 11.2, -6.2, 2.9), 11.3, 12.85, 1.2, 'round'),
    ]
    p[-1][6] = 1       # its crown runs from the door to the lake
    outline = ring([(-43.4, .3), (-34.2, .3), (-34.2, -4.8), (-26.9, -4.8), (-26.9, -9), (-.3, -9), (-.3, -6.2), (10.4, -6.2), (10.4, -9),
                    (35, -9), (35, -4.2), (41.9, -4.2), (41.9, -.7), (49.1, -.7), (49.1, .8), (53.4, .8), (53.4, 12.4), (49.1, 12.8),
                    (41.3, 12.8), (41.3, 15.6), (32.7, 15.6), (32.7, 20), (29, 18.8), (24.5, 16.9), (21.4, 15.5), (21.4, 13.3),
                    (-12.3, 13.3), (-12.3, 14.5), (-15, 16.5), (-18.9, 18.3), (-21.8, 20), (-24.6, 21.3), (-43.4, 21.3)])
    # The entrance front: the arched lantern over the long low wall and its door.
    mark = ['...#####...',
            '..#######..',
            '...#.#.#...',
            '...#####...',
            '###########',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 300, 'g': mark}
