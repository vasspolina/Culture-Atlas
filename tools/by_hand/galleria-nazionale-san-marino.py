"""Galleria Nazionale San Marino: the Logge dei Volontari, a bent arcade of four bays, three arches each, under a terrace.

The gallery is behind the arches, below the paved belvedere, facing the Giardino dei Liburni. OpenStreetMap has the museum
as a point on this line and no building. The front is traced from Esri's view from above, where its four straight lengths
of about 10 to 13 m and the bends between them show, then moved about 6 m to sit with OpenStreetMap's garden fountain,
which the picture puts too far east. Photograph seen: the whole front from the garden (Waymarking, WM10KJK). All heights
are estimated from it by a person standing at the foot: parapet 9.3 m, arches from 3.9 to 7.7 m. Also estimated: how far
the rooms reach under the terrace, drawn 8 m, and the landing and stairs at the north-west end. The garden really climbs
to the north-west; the ground is drawn level. `along` is north and `out` is east of a point on the front.
"""
import math


def draw(h):
    s = h.site(0, 43.93715, 12.44565)
    # The front from north-west to south-east, (east, north) in metres.
    F = [(-12.8, 23.9), (-3, 14.8), (3.5, 4.9), (9.2, -5.3), (18.3, -15.2)]

    def unit(a, b):
        d = math.dist(a, b)
        return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
    dirs = [unit(a, b) for a, b in zip(F, F[1:])]

    def back(i, d):
        """The corner i of the front moved d metres in, square to the lengths that meet there."""
        n = [(-u[1], u[0]) for u in dirs[max(0, i - 1):i + 1]]
        x, y = sum(q[0] for q in n), sum(q[1] for q in n)
        k = d * len(n) / (x * x + y * y)
        return (F[i][0] + x * k, F[i][1] + y * k)

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def strip(i, d0, d1):
        return ring([back(i, d0), back(i + 1, d0), back(i + 1, d1), back(i, d1)])
    p = []
    for i, u in enumerate(dirs):
        n = (-u[1], u[0])
        L = math.dist(F[i], F[i + 1])

        def block(a0, a1, d0, d1):
            return ring([(F[i][0] + u[0] * a + n[0] * d, F[i][1] + u[1] * a + n[1] * d)
                         for a, d in ((a0, d0), (a1, d0), (a1, d1), (a0, d1))])
        p.append(h.part(strip(i, 0, 8), 0, 3.9))
        p.append(h.part(strip(i, 1.3, 8), 3.9, 7.7))
        p.append(h.part(strip(i, 0, 8), 7.7, 8.4))
        p.append(h.part(strip(i, 0, .5), 8.4, 9.3))
        # the piers between the arches, and the springing of each arch beside them
        w = (L - 2.4) / 3
        for j in range(4):
            c = 1.2 + j * w
            half = .4 if j in (1, 2) else .55
            p.append(h.part(block(c - half, c + half, 0, 1.3), 3.9, 7.7))
            p.append(h.part(block(max(0, c - half - .5), min(L, c + half + .5), 0, 1.3), 6.9, 7.7))
        # the pilaster at the start of each length, standing above the parapet
        p.append(h.part(block(-.4, .4, -.4, .6), 0, 9.8))
        if i == 3:
            p.append(h.part(block(L - .8, L, -.4, .6), 0, 9.8))
    # The landing before the two north-western lengths, and the stairs down along the third.
    p.append(h.part(strip(0, -3.5, 0), 0, 3))
    p.append(h.part(strip(1, -3.5, 0), 0, 3))
    u, n = dirs[2], (-dirs[2][1], dirs[2][0])
    for j in range(4):
        q = [(F[2][0] + u[0] * a + n[0] * d, F[2][1] + u[1] * a + n[1] * d)
             for a, d in ((j * 1.5, -3.5), (j * 1.5 + 1.5, -3.5), (j * 1.5 + 1.5, 0), (j * 1.5, 0))]
        p.append(h.part(ring(q), 0, 2.4 - j * .6))
    outline = ring(F + [back(i, 8) for i in range(4, -1, -1)])
    mark = ['#.#.#.#.#.#',
            '###########',
            '#..##..##..',
            '...#...#...',
            '...#...#...',
            '...#...#...',
            '###########',
            '###########']
    # Seen from the garden, looking north-east at the arches.
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
