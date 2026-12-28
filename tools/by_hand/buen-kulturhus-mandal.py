"""Buen kulturhus, Mandal, by 3XN: one white wedge on the quay, under a single curved planted roof that is highest behind the river front and
sinks to the ground at the south-east corner.

Plan and heights: Norway's national 1 m lidar (surface less terrain), checked against OpenStreetMap's outline (way 241940972), which follows it within
about a metre. The roof is laid through 29 measured points as flat triangles, in metres above the quay (1.7 m above sea): 14.4 at the crown over the
river front, 12.3 at its south-west corner, 10.8 at its north corner, about 1 at the south-east tip. Between the points it keeps mostly within half a
metre of the lidar, a metre at worst. Photographs from the river agree with the line of the roof.
Estimated: the canopy beside the south-west corner, 3.8 m high in patchy lidar. The front is glazed under a sweeping white wall, all in one plane, so
the cut-outs are not modelled. The footbridge is not part of the house.

`along` runs east, `out` south, from the point given.
"""
import math

P = [(2, -59.5, 10.8), (-3.5, -47, 13.4), (-10, -35, 14.4), (-20, -21, 13.6), (-29.5, -9, 12.3), (-12, -2.3, 12.2), 
     (1, 3.2, 12.4), (13, 6.8, 12.1), (24, 10.8, 8.7), (32, 15, 4.7), (40.5, 23.5, 0.9), (50.5, 10.5, 1.5), 
     (46.5, -3, 5.3), (42.5, -15, 8.8), (38.7, -25, 10.7), (33, -35, 10.8), (24.5, -43, 10.0), (14.5, -50.5, 10.4), 
     (5, -32, 14.1), (22, -18, 13.8), (-3, -22, 14.1), (12, -6, 13.2), (24, -2, 12.2), (33, -9, 11.7), 
     (30, -24, 12.5), (14, -39, 12.5), (38, 4, 6.9), (36, -15, 11.1), (4, -46, 12.7)]
T = [(0, 1, 28), (0, 17, 28), (1, 2, 18), (1, 18, 28), (2, 3, 20), (2, 18, 20), (3, 4, 5), (3, 5, 20), (5, 6, 20), 
     (6, 7, 21), (6, 20, 21), (7, 8, 22), (7, 21, 22), (8, 9, 26), (8, 22, 26), (9, 10, 11), (9, 11, 26), (11, 12, 26), 
     (12, 13, 23), (12, 23, 26), (13, 14, 27), (13, 23, 27), (14, 15, 24), (14, 24, 27), (15, 16, 25), (15, 24, 25), (16, 17, 25), 
     (17, 25, 28), (18, 19, 20), (18, 19, 25), (18, 25, 28), (19, 20, 21), (19, 21, 22), (19, 22, 23), (19, 23, 27), (19, 24, 25), 
     (19, 24, 27), (22, 23, 26)]
EDGE = 18       # the first 18 points go round the outline


def draw(h):
    s = h.site(90, 58.0252, 7.4559)
    p = []
    for t in T:
        a, b, c = (P[i] for i in t)
        u, v = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
        d = u[0] * v[1] - u[1] * v[0]
        gx, gy = (u[2] * v[1] - u[1] * v[2]) / d, (u[0] * v[2] - u[2] * v[0]) / d       # the triangle's slope
        lo, hi = min(a[2], b[2], c[2]), max(a[2], b[2], c[2])
        q = h.part(s.ring([a[:2], b[:2], c[:2]]), 0, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((90 + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        p.append(q)
    canopy = [(-29.5, -9), (-12, -2.3), (-13.5, 2.5), (-30, -2)]
    p.append(h.part(s.ring(canopy), 3.5, 3.8))
    return {'o': [s.ring([q[:2] for q in P[:EDGE]])], 'p': p, 'v': 140,
            'g': ['...####....',
                  '.#########.',
                  '###########',
                  '########..#',
                  '######.#.##',
                  '####.#.#.##',
                  '###.#.#.###',
                  '##.#.#.####']}
