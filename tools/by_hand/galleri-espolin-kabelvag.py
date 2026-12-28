"""Galleri Espolin, Storvagan, Kabelvag: a long low gallery set into the hillside, white walls under one grass roof that bends twice along the slope, a
gabled glass porch in the middle of the front and a gable end like a prow at the west.

Plan and heights: Norway's national 1 m lidar (surface less 8.0 m above sea, the ground at the porch), which follows OpenStreetMap's outline (way
513388605) within about half a metre; checked against photographs of the front, the porch and the west end. The roof is laid through 20 measured points
as flat triangles: ridge 5.2 to 5.6 m, front eaves 3.6 to 3.9, porch 4.2, rooflight at the back 5.3.
Estimated: the porch's own eaves (3.2). The earth banked against the walls, up to about 2 m at the front and higher at the back, is not drawn, so the
walls show more of their height than they do on the spot.

`along` runs along the front to the south-east (bearing 117.5), `out` towards the road, from the point given.
"""
import math

P = [(-29.9, -7, 3.9), (-23.6, 1.6, 3.0), (-21.4, 1.9, 2.9), (-21.3, -.8, 3.6), (-17.4, -4.1, 3.6), (.1, -4.1, 3.7), (6.8, -8.8, 3.8), (24.8, -8.5, 3.9),
     (24.9, -18.4, 3.7), (5.7, -18.5, 4.0), (-2.8, -12.6, 4.0), (-3.7, -17.3, 3.8), (-20.6, -17.5, 3.6), (-20.7, -13.5, 4.1), (-27.2, -3.3, 5.5),
     (-20.5, -8.3, 5.4), (-.5, -9.8, 5.2), (5.5, -14.2, 5.4), (24.9, -14, 5.6), (-3.7, -12.7, 4.1)]
T = [(0, 14, 15), (0, 15, 13), (14, 1, 2), (14, 2, 3), (14, 3, 15), (3, 4, 15), (4, 5, 16), (4, 16, 15), (13, 15, 16), (13, 16, 19), (13, 19, 11),
     (13, 11, 12), (5, 6, 17), (5, 17, 16), (16, 17, 9), (16, 9, 10), (16, 10, 19), (6, 7, 18), (6, 18, 17), (17, 18, 8), (17, 8, 9)]


def draw(h):
    b = 117.5
    s = h.site(b, 68.208056, 14.451389)
    p = []
    for t in T:
        a, c, d = (P[i] for i in t)
        u, v = [c[i] - a[i] for i in range(3)], [d[i] - a[i] for i in range(3)]
        k = u[0] * v[1] - u[1] * v[0]
        gx, gy = (u[2] * v[1] - u[1] * v[2]) / k, (u[0] * v[2] - u[2] * v[0]) / k       # the triangle's slope
        lo, hi = min(a[2], c[2], d[2]), max(a[2], c[2], d[2])
        q = h.part(s.ring([a[:2], c[:2], d[:2]]), 0, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((b + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        p.append(q)
    for a0, a1, turn in ((-3.3, -1.55, 180), (-1.55, .2, 0)):                 # the porch's gabled roof, ridge square to the front
        q = h.part(s.box(a0, a1, -5.8, -1.2), 0, 4.2, 1.0, 'skillion')
        q[5] = (b + turn) % 360
        p.append(q)
    q = h.part(s.box(6.3, 11.3, -22.2, -17.6), 0, 5.3, .9, 'skillion')        # rooflight, high side to the hill
    q[5] = b + 90
    p += [q, h.part(s.box(19.2, 22.8, -20.6, -18.3), 0, 3.6)]
    o = [P[i][:2] for i in (0, 1, 2, 3, 4)] + [(-3.3, -4.1), (-3.3, -1.2), (.2, -1.2), (.2, -4.1)] + [P[i][:2] for i in (6, 7, 8)] + [
        (22.8, -18.4), (22.8, -20.6), (19.2, -20.6), (19.2, -18.4), (11.3, -18.4), (11.3, -22.2), (6.3, -22.2), (6.3, -18.5)] + [P[i][:2] for i in (9, 10, 19, 11, 12, 13)]
    return {'o': [s.ring(o)], 'p': p, 'v': 45,
            'g': ['.....#.....',
                  '..#######..',
                  '###########',
                  '####.#.####',
                  '#.##.#.##.#',
                  '####.#.####']}
