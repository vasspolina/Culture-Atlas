"""Tachineputa Museum, Goshogawara (opened 2004): a tall curved building made to keep parade floats some 23 m high.

It is known from the street on the south: a brick tower whose roof is lifted on posts over an open terrace, a glazed drum at its
foot, on its right the bulging glass wall of the float hall, on its left a long curved wing that bends away, its roof sweeping
down from the tower. A plain long block stands behind.
Plan: OpenStreetMap, whose outline holds only the whole; the divisions come from the aerial of Japan's mapping agency, on which
the tall roofs lean about 4 m east and 4 m north of their walls. No height is published in what was read. Heights are estimated
from the people in photographs (japan47go.travel, Wikimedia Commons, Walker Plus): top of the tower roof 38 m,
its brick 33 m, the float hall 30 m, the wing 28.5 m, the drum 18.5 m. The block behind (28 m) and the roofs in the middle were
seen only from above, apart from one corner. Left out: the machinery on the roof, masts, the mesh round the stair.
`along` runs with the block behind (bearing 126, about south-east), `out` toward the south-west.
"""
from math import atan2, degrees


def draw(h):
    s = h.site(126, 40.810931, 140.443286)
    # The wing, from its north-west end to the tower: its inner (convex) and outer (concave) wall, and the roof's height there.
    inn = [(-28, 4), (-18, 4), (-9, 4.4), (-1, 7.5), (4, 11.8), (8, 16), (11.6, 21), (14.5, 26), (18.5, 33.5)]
    out = [(-28, 14), (-20, 14), (-12, 14.7), (-4, 18), (0, 21.8), (2.8, 25.2), (5.2, 28.6), (7, 32), (9, 36.6)]
    top = [28.5, 28.5, 28.7, 29.2, 30, 31.2, 33.4, 35.6, 38]
    p = []

    def lay(pts, base, high):
        p.append(h.part(s.ring(pts), base, high))

    for i in range(8):
        quad = s.ring([inn[i], inn[i + 1], out[i + 1], out[i]])
        lo, hi = top[i], top[i + 1]
        a = inn[i + 1][0] + out[i + 1][0] - inn[i][0] - out[i][0]
        o = inn[i + 1][1] + out[i + 1][1] - inn[i][1] - out[i][1]
        falls = (126 + degrees(atan2(o, a)) + 180) % 360
        if i < 6:
            p.append([[quad], 0, hi, round(hi - lo, 2), 'skillion' if hi > lo else '', round(falls, 1) if hi > lo else None, 0])
        else:   # the tower: brick, then the lifted roof
            p.append([[quad], 0, 33.3, 0, '', None, 0])
            p.append([[quad], round(lo - 1.1, 1), hi, round(hi - lo, 2), 'skillion', round(falls, 1), 0])
    # The roof's edge past the tower, the room under it, two posts.
    lay([(9, 36.6), (18.5, 33.5), (19.3, 35.2), (9.8, 38.4)], 36.6, 38)
    lay([(5.4, 28.4), (11.8, 21.2), (14.5, 26), (7, 32)], 33.3, 34.4)
    for a, o in ((9.6, 35.6), (17.3, 33)):
        p.append(h.part(s.circle(a, o, .4, 8), 33.3, 36.8))
    # The drum at its foot, the canopy over the door, the round stair on the wing.
    p.append(h.part(s.circle(11.4, 37.6, 3.1, 24), 0, 18.5))
    lay([(14.2, 35), (18.5, 33.5), (19.6, 36.6), (15.2, 38.2)], 4.2, 4.8)
    p.append(h.part(s.circle(-2, 21.6, 2.7, 20), 0, 30.6))
    # The float hall behind its bulging glass, under a roof that reaches a little past it.
    glass = [(26.8, -5), (26.8, 9), (26.4, 16), (25.2, 22), (23, 27), (20, 31.2), (18.2, 33)]
    edge = [(28, -5), (28, 9), (27.6, 16.4), (26.3, 22.6), (24, 27.8), (20.8, 32.2), (18.5, 33.5)]
    back = [(14.5, 26), (11.6, 21), (8, 16), (13.5, -5)]
    lay(glass + back, 0, 29)
    lay(edge + back, 29, 30)
    # The block behind, and the lower roofs in the middle.
    lay([(-24.2, -21.2), (26.6, -21.2), (26.6, -5), (-24.2, -5)], 0, 28)
    lay([(-24.2, -5), (-16, -5), (-16, 4), (-24.2, 4)], 0, 27.5)
    lay([(-16, -5), (13.5, -5), (8, 16), (4, 11.8), (-1, 7.5), (-9, 4.4), (-16, 4)], 0, 25)
    p.append(h.part(s.circle(6.5, -.6, 6.3, 28), 25, 28.6))
    o = s.ring([(-24.2, -21.2), (26.6, -21.2), (26.6, -5)] + edge + [(19.6, 36.6), (15.2, 38.2), (12.5, 40.6), (9.5, 40.2), (8.3, 37.5)] + out[::-1] + [(-28, 4), (-24.2, 4)])
    # From the street: the tower with its lifted roof, the wing falling away on the left, the glass hall on the right.
    mark = ['.....####..',
            '.....#..#..',
            '...#.####..',
            '#########..',
            '###########',
            '###.####.#.',
            '###.####.#.',
            '###.####.#.',
            '###.####.#.',
            '###.####.#.',
            '###.####.#.']
    return {'o': [o], 'p': p, 'v': 15, 'g': mark}
