"""MA*GA, Via Egidio De Magri 1, Gallarate: a brick museum bent round a circular plaza. A tall concave wall stands over a band of sloping glass, and from
its two ends flat brick walls run out past the building, each with one great opening. Behind are an L of flat-roofed galleries and an older hall under
twin ridged roofs. The museum also houses the town library's rooms (HIC).

Plan: Lombardy's town map for galleries, hall and low annexes; the curve (a circle about the plaza's centre), the two free walls and the hall's ridges are
read off the aerials of 2015, 2018 and 2021.
Measured (town map): galleries and side walls 12.9 m, stair block 14.6, annexes 3.7 to 5.2.
From one raised photograph and two from the plaza, through fitted cameras checked against those two figures: curved wall 14.8 (good to about 1 m), top of
the glass 4.6, openings about 10 m high, hall 13.2 at the eaves and 15 at the ridges; the town map's 10.2 for the hall is too low, for the photograph
shows its wall rising behind the galleries. Estimated: how far the free wall on the north side runs.
Not drawn: skylights and machinery on the roofs, the plaza's steps, the outside stair.

`along` runs south-east, `out` south-west; the plaza opens to the east.
"""
import math

B = 141


def draw(h):
    s = h.site(B, 45.65416667, 8.79777778)
    part = h.part
    cx, cy = 13.7, -32.3                                   # centre of the plaza
    p = []

    def wall(ring, top, base=0):
        p.append(part(s.ring(ring), base, top))

    def strip(a, c, t, base, top):
        d = math.hypot(c[0] - a[0], c[1] - a[1])
        x, y = -(c[1] - a[1]) / d * t / 2, (c[0] - a[0]) / d * t / 2
        wall([(a[0] + x, a[1] + y), (c[0] + x, c[1] + y), (c[0] - x, c[1] - y), (a[0] - x, a[1] - y)], top, base)

    def at(r, d):
        return cx + r * math.cos(math.radians(d)), cy + r * math.sin(math.radians(d))
    d0, d1 = 52, 184.5
    # curved wall and the sloping glass under it
    p.append(part(s.arc(cx, cy, 21.3, 22.2, d0, d1, 30), 0, 14.8))
    n = 14
    for i in range(n):
        a, c = d0 + (d1 - d0) * i / n, d0 + (d1 - d0) * (i + 1) / n
        q = part(s.ring([at(16, a), at(16, c), at(21.4, c), at(21.4, a)]), 0, 4.6, 4.5, 'skillion')
        q[5] = round((B + (a + c) / 2 + 180) % 360, 1)
        p.append(q)
    # galleries and stair block
    arc = [at(22.1, d0 + (d1 - d0) * i / 16) for i in range(17)]
    wall([(32.1, -3.1), (30.1, -12.4)] + arc + [(-10.1, -40.2), (-20.1, -38), (-10.7, 5.7)], 12.9)
    wall([(-13.7, -8.6), (-10.7, 5.7), (-5.3, 4.5), (-8.2, -9.5)], 14.6)
    # free walls with their openings
    e, f = at(21.8, d0), (39.9, -17.2)
    pt = lambda a, c, t: (a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t)
    for a, c, t0, t1 in ((e, f, .4, .8), (at(21.8, d1), (-10.7, -47), .38, .75)):
        strip(a, pt(a, c, t0), .8, 0, 12.9)
        strip(pt(a, c, t0), pt(a, c, t1), .8, 10, 12.9)
        strip(pt(a, c, t1), c, .8, 0, 12.9)
    # hall: two ridged roofs side by side
    A, C, D, F = (-42.5, -38.1), (-31.2, 14.9), (-9.9, 10.5), (-21.3, -42.6)
    wall([A, C, D, F], 13.2)
    for i in range(4):
        q0, q1, r0, r1 = pt(A, F, i / 4), pt(A, F, (i + 1) / 4), pt(C, D, i / 4), pt(C, D, (i + 1) / 4)
        q = part(s.ring([q0, r0, r1, q1]), 13.2, 15, 1.8, 'skillion')
        q[5] = round((B - 12 + (180 if i % 2 == 0 else 0)) % 360, 1)
        p.append(q)
    # low annexes on the car park
    wall([(-31.2, 14.9), (-9.9, 10.5), (-1, 8.2), (.3, 13.6), (-4.7, 16.9), (-20.5, 20.5), (-29.6, 22.4), (-30.3, 19.6), (-35.1, 20.6), (-35.9, 17.5)], 3.7)
    wall([(-1, 8.2), (.3, 13.6), (5.5, 12.3), (4.1, 7)], 4.4)
    wall([(4, 5.8), (5.7, 12.3), (25.6, 7.4), (23.8, .8)], 5.2)
    glass = [at(16, d0 + (d1 - d0) * i / 16) for i in range(17)]
    o = [(32.1, -3.1), (30.1, -12.4)] + glass + [at(22.1, d1), (-10.1, -40.2), (-20.9, -40.6), (-21.3, -42.6), A, (-35.9, 17.5), (-35.1, 20.6), (-30.3, 19.6), (-29.6, 22.4), (-4.7, 16.9), (.3, 13.6), (25.6, 7.4), (23.8, .8), (23.5, -1.3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 276,
            'g': ['...........',
                  '##.......##',
                  '###########',
                  '###########',
                  '#.#######.#',
                  '#.#######.#',
                  '#.#.....#.#',
                  '#.##...##.#',
                  '...#####...']}
