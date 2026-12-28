"""CaixaForum Barcelona: the Casaramona textile factory at the foot of Montjuic, by Josep Puig i Cadafalch (1909-12),
an arts centre since 2002 with a new entrance by Arata Isozaki.

Three rows of long brick halls of one storey with a higher block at each end, streets between them, low lodges at the
four corners, two stair towers and two tall towers: a square one on Carrer de Mexic and a slender one with a loggia, a
round balcony and a blue cone. In front stand Isozaki's white stone wall and his glass roof on two branching steel trunks.
Measured: the plan (Spanish cadastre); the heights of the front row, the towers, the stair towers and the glass roof,
and the plan of that roof, read off the scaled sections and plan of the project (archdaily.com, 912598); the state
lidar agrees on the halls. Estimated: the rear lodges, the glass roofs over the streets and the exact spread of the
branches. The ground falls about 2 m to the north-west, which the model levels. The court of the entrance lies below
the ground and is not drawn, nor are the brick pinnacles and stepped battlements on every wall.

`along` runs north-east with the entrance front and `out` south-east from it, in metres from 41.3715, 2.1494.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(45, 41.3715, 2.1494)
    part = h.part
    p = []

    def poly(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def hall(a0, a1, o0, o1, roof, top, t=0.6):
        """A block with a flat roof behind a parapet."""
        box(a0, a1, o0, o1, 0, roof)
        q = part(s.box(a0, a1, o0, o1), roof, top)
        q[0].append(s.box(a0 + t, a1 - t, o0 + t, o1 - t))
        p.append(q)

    LOW, HIGH = (6.3, 7.2), (10.4, 11.6)
    # The rear row, the middle row, the front row.
    hall(-39.0, -23.7, -46.8, -26.7, *HIGH)
    hall(-23.7, 15.2, -46.8, -26.9, *LOW)
    hall(15.2, 30.6, -46.9, -26.9, *HIGH)
    hall(-46.0, -23.6, -19.6, 0.7, 5.2, 6.1)
    hall(-19.2, -6.5, -19.8, 0.6, 5.2, 6.1)
    hall(-2.1, 37.1, -19.8, 0.4, 5.2, 6.1)
    hall(-39.0, -23.7, 7.6, 27.6, *HIGH)
    hall(-23.7, 15.0, 7.5, 27.5, *LOW)
    hall(15.0, 30.3, 7.3, 27.5, *HIGH)
    # The four corner lodges and the walls with the gates across the corners.
    hall(-45.7, -40.3, 7.8, 20.6, 6.0, 7.1, .4)
    hall(31.5, 37.2, 7.3, 20.3, 4.3, 5.1, .4)
    hall(31.8, 37.4, -39.6, -27.0, 4.3, 5.1, .4)
    hall(-45.8, -40.3, -39.5, -26.7, 4.3, 5.1, .4)
    for (a, b), (c, d) in (((-45.7, 20.6), (-39.0, 27.6)), ((37.2, 20.3), (30.3, 27.5)),
                           ((37.4, -39.6), (30.6, -46.9)), ((-45.8, -39.5), (-39.0, -46.8))):
        k = .35 if d > 0 else -.35
        poly([(a, b), (c, d), (c, d - k), (a, b - k)], 0, 2.8)
    # The two stair towers, and the three-sided porches of the halls.
    hall(-36.8, -31.0, 0.7, 7.6, 13.2, 14.5, .5)
    hall(-36.5, -30.9, -26.7, -19.6, 13.2, 14.5, .5)
    poly([(-7.0, 7.5), (-7.0, 5.4), (-5.6, 4.0), (-3.2, 4.0), (-1.8, 5.4), (-1.8, 7.5)], 0, 6.4)
    poly([(-7.0, -26.9), (-7.0, -24.8), (-5.4, -23.2), (-3.0, -23.2), (-1.5, -24.8), (-1.5, -26.9)], 0, 6.4)
    # The glass roofs over the streets.
    box(-26.5, -9.4, 1.6, 6.8, 4.9, 5.2)
    box(-26.2, -9.4, -25.4, -20.4, 4.9, 5.2)

    # The slender tower on the south-west side.
    a, o = -29.2, -9.7
    sq = lambda r, z0, z1, roof=0, shape='': box(a - r, a + r, o - r, o + r, z0, z1, roof, shape)
    sq(2.12, 0, 17.6)
    sq(2.65, 17.6, 20.9)
    sq(1.75, 20.9, 23.4)
    for x in (-1.85, 1.85):
        for y in (-1.85, 1.85):
            box(a + x - .3, a + x + .3, o + y - .3, o + y + .3, 20.9, 23.4)
    sq(2.6, 23.4, 23.9)
    sq(2.12, 23.9, 24.7)
    for i in range(6):
        t = i * pi / 3
        p.append(part(s.circle(a + .85 * cos(t), o + .85 * sin(t), .17, 6), 24.7, 27.6))
    p.append(part(s.circle(a, o, 1.3, 20), 27.6, 28.1))
    p.append(part(s.circle(a, o, 1.75, 20), 28.1, 28.8))
    p.append(part(s.circle(a, o, .68, 16), 28.8, 33.3, 4.5, 'cone'))
    # The square tower on Carrer de Mexic.
    a, o = 34.75, -9.9
    sq(2.36, 0, 23.2)
    sq(2.75, 17.1, 18.3)
    ring = part(s.box(a - 2.36, a + 2.36, o - 2.36, o + 2.36), 23.2, 23.9)
    ring[0].append(s.box(a - 1.9, a + 1.9, o - 1.9, o + 1.9))
    p.append(ring)
    p.append(part(s.circle(a, o, .75, 16), 23.2, 25.6, .7, 'dome'))
    p.append(part(s.circle(a, o, .55, 8), 25.6, 30.4, 4.4, 'cone'))

    # Isozaki's wall along the avenue, the walled garden, and the glass roof on its two trunks.
    box(-38.6, 29.0, 44.8, 45.2, 0, 1.2)
    garden = part(s.box(-31.4, -13.7, 34.1, 39.7), 0, 1.3)
    garden[0].append(s.box(-31.0, -14.1, 34.5, 39.3))
    p.append(garden)
    GLASS = [(18.8, 29.8), (33.2, 34.6), (28.4, 49.1), (13.9, 44.2)]
    poly(GLASS, 7.7, 7.9)
    for (a, o), ends in (((24.8, 35.9), ((19.4, 32.6), (25.2, 32.4), (31.2, 36.0), (28.0, 40.2))),
                         ((22.4, 43.0), ((16.2, 43.4), (18.8, 38.6), (27.6, 47.0), (27.4, 41.4)))):
        box(a - .55, a + .55, o - .55, o + .55, 0, 3.2)
        n = 4
        for x, y in ends:
            L = ((x - a) ** 2 + (y - o) ** 2) ** .5
            u, w = (x - a) / L, (y - o) / L
            for i in range(n):
                t0, t1 = L * i / n, L * (i + 1) / n
                z = 3.0 + 4.7 * i / n
                poly([(a + u * t0 - w * .17, o + w * t0 + u * .17), (a + u * t1 - w * .17, o + w * t1 + u * .17),
                      (a + u * t1 + w * .17, o + w * t1 - u * .17), (a + u * t0 + w * .17, o + w * t0 - u * .17)],
                     round(z, 2), round(z + 4.7 / n, 2))
    outline = [s.ring([(-39.0, -46.8), (30.6, -46.9), (37.4, -39.6), (37.4, -27.0), (37.1, 0.4), (37.2, 20.3),
                       (30.3, 27.5), (-39.0, 27.6), (-45.7, 20.6), (-46.0, 0.7), (-46.0, -19.6), (-45.8, -39.5)]),
               s.ring(GLASS)]
    # The front: the two towers over the long low halls with their higher ends.
    mark = ['..#.....#..',
            '.###....#..',
            '..#....###.',
            '.###...###.',
            '.###...###.',
            '.###...###.',
            '####...####',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the avenue, looking north-west at the front, a little from the east.
    return {'o': outline, 'p': p, 'v': 300, 'g': mark}
