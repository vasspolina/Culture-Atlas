"""Cultural and Museum Centre Karonga (2004): the dinosaur hall, under a tall red-gabled roof that sweeps down in a
curve on one side and stops over a strip of high windows, with a lower curved roof on the other.

The plan is OpenStreetMap's; Esri's satellite picture agrees and shows which side is the high one. The heights are scaled
from the people at the door on one photograph of the entrance (south-west) end: ridge about 12.8 m, top of the lower
roof 8.6 m, eaves about 4.7 m. They are estimates, within a metre or so. The curves are read off the same photograph and
drawn as flat slopes in steps. The back is known only from above. The two other sheds in the yard, which no photograph
shows from outside, are left out.
`along` runs north-east from the entrance end to the back (44 degrees); `out` runs south-east, down the tall roof.
"""


def draw(h):
    s = h.site(44, -9.9418, 33.92256)
    part, box = h.part, s.box

    def slope(a0, a1, o0, o1, z0, z1, solid):
        """A strip of roof from height z0 at o0 to z1 at o1, solid to the ground or a thin sheet."""
        lo, hi = min(z0, z1), max(z0, z1)
        q = part(box(a0, a1, o0, o1), 0 if solid else lo - 0.25, hi, round(hi - lo, 3), 'skillion')
        q[5] = 134 if z1 < z0 else 314         # the way it falls
        return q

    p = []
    # The tall roof: over the windows, then down its curve to the south-east.
    high = [(-1.8, 12.8), (0, 12.2), (1.9, 11.4), (4.5, 9.8), (7.5, 7.6), (9.6, 6.2), (12.4, 4.8)]
    for (o0, z0), (o1, z1) in zip(high, high[1:]):
        end = 17.7 if o1 < 4.6 else 12.6
        inner = 0 <= o0 and o1 < 12
        if inner:
            p.append(slope(-14, end - 0.6, o0, o1, z0 - 0.25, z1 - 0.25, True))
        p.append(slope(-15.4, end, o0, o1, z0, z1, False))
    p.append(part(box(-14, 12, 9.6, 11.4), 0, 5.0))
    p.append(part(box(-14, 17.1, 0, 0.3), 0, 11.9))            # the window wall under the ridge
    # The lower roof on the north-west side, its edge carried on posts.
    low = [(-8.8, 4.6), (-6.9, 5.2), (-4.6, 6.1), (-2.3, 7.2), (0, 8.6)]
    for (o0, z0), (o1, z1) in zip(low, low[1:]):
        if o0 > -7:
            p.append(slope(-14, 17.1, o0, o1, z0 - 0.25, z1 - 0.25, True))
        p.append(slope(-15, 17.7, o0, o1, z0, z1, False))
    for i in range(6):
        a = -14 + i * 6.1
        p.append(part(s.circle(a, -8.2, 0.25, 10), 0, 4.6))
    # The white column and the brick piers beside it that part the two roofs on the entrance end.
    p.append(part(s.circle(-14.5, 0, 0.3, 12), 0, 11.8))
    p.append(part(box(-14.4, -14, -1, -0.6), 0, 12.1))
    p.append(part(box(-14.4, -14, 0.6, 1), 0, 11.6))
    outline = [(-15.4, -8.8), (-15.4, 12.4), (12.6, 12.4), (12.6, 4.5), (17.7, 4.5), (17.7, -8.8)]
    # The swept roof, cut off at the ridge, with the lower one beside it.
    mark = ['...##......',
            '....###....',
            '....####...',
            '....#####..',
            '..#.#####..',
            '.##.######.',
            '###.#######',
            '.##.######.',
            '.#..######.',
            '.#..######.']
    return {'o': [s.ring(outline)], 'p': p, 'v': 65, 'g': mark}
