"""Tower of the Sun, Suita: Taro Okamoto's white tower for Expo '70, with two swept arms and three faces.

By Taro Okamoto, 1970. Published: about 70 m high to the tip of the rod on its head, the body about 65 m (Osaka Prefecture),
20 m across at the foot, arms of about 25 m, the golden face on top 10.6 m and the sun's face in front 12 m across.
The profile, the height and thickness of the arms and the place of both faces are measured on the park's straight-on photograph
from the south, at the scale of the 20 m foot; the rod on the head comes out at 70 m on the same scale, so the scale holds.
The place on the ground is OpenStreetMap's, which agrees with two aerials. Estimated: how far the arms sweep back (the outline
puts their tips 8 m behind the middle), how far the faces stand out, and the round section of the body. Left out: the rod on
the head, the red and black paint, the flat black sun on the back and the sunken court round the foot.
`along` runs east; `out` runs south, the way the tower faces. The middle of the foot is at along 0, out 20.4.
"""
import math


def draw(h):
    s = h.site(90, 34.8097, 135.5324)
    C = 20.4
    # Height and radius of the body, off the photograph.
    prof = [(0, 10), (8.4, 9.4), (17.3, 8.7), (29.1, 7.3), (38, 5.7), (45.4, 4.7), (52.8, 3.9), (62, 3.9)]

    def r_at(z):
        for (z0, r0), (z1, r1) in zip(prof, prof[1:]):
            if z <= z1:
                return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        return prof[-1][1]

    p, n = [], 21
    for i in range(n):
        z0, z1 = 60 * i / n, 60 * (i + 1) / n
        p.append(h.part(s.circle(0, C, round(r_at((z0 + z1) / 2), 2), 32), round(z0, 2), round(z1, 2)))
    # The arms: pieces that thin out and rise towards the tip. Distance from the middle, underside, top.
    arm = [(6, 17.2, 26.0), (10, 18.2, 27.1), (14, 19.9, 28.0), (18, 22.0, 28.9), (22, 24.4, 29.8), (26, 27.4, 30.6), (30, 30.6, 31.2)]

    def edge(x):
        for (a, b, t), (a1, b1, t1) in zip(arm, arm[1:]):
            if x <= a1:
                k = (x - a) / (a1 - a)
                return b + (b1 - b) * k, t + (t1 - t) * k
        return arm[-1][1:]

    def mid(x):
        return C - 1 - 6.8 * ((x - 6) / 24) ** 1.2
    for side in (-1, 1):
        for i in range(12):
            x0, x1 = 6 + 2 * i, 8 + 2 * i
            b, t = edge((x0 + x1) / 2)
            w0, w1 = [(edge(x)[1] - edge(x)[0]) * .46 for x in (x0, x1)]
            p.append(h.part(s.ring([(side * x0, mid(x0) - w0), (side * x1, mid(x1) - w1), (side * x1, mid(x1) + w1), (side * x0, mid(x0) + w0)]),
                            round(b, 2), round(t, 2)))

    def disc(z, r, back, front, m):
        for i in range(m):
            z0, z1 = z - r + 2 * r * i / m, z - r + 2 * r * (i + 1) / m
            q = math.sqrt(r * r - ((z0 + z1) / 2 - z) ** 2)
            p.append(h.part(s.box(-q, q, C + back, C + front), round(z0, 2), round(z1, 2)))
    disc(25.6, 6, 4, 9, 8)         # the sun's face
    disc(58.7, 5.3, 2.8, 4.8, 8)     # the golden face
    o = s.circle(0, C, 10)
    mark = ['.....#.....',
            '....###....',
            '.....#.....',
            '.....#.....',
            '#...###...#',
            '.#..###..#.',
            '..#######..',
            '...#####...',
            '....###....',
            '...#####...',
            '...#####...']
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
