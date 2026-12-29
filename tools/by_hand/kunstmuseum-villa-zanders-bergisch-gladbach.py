"""Kunstmuseum Villa Zanders, Bergisch Gladbach: the villa of 1873-74 built for Maria Zanders of the paper-making family, a
city art museum since 1992 (the city and museum guides, as reported in search results; none of them named the architect). A brick block
under steep slate roofs, with two pavilions round a narrow entrance court, a many-sided bay on the west side and
one-storey annexes on the lawn side.

Measured: North Rhine-Westphalia's open surface model (0.5 m), terrain model, 20 cm aerial and LoD2 building model
(DENW45AL00000ubW). Heights are above the ground at the entrance, 86.2 m above the sea: eaves 13.1 m, roof 16.8, low strips
in the court 12.2, entrance 6.3, annexes 5.6. Photographs seen: the entrance front, both corners of it, the lawn side, the west
side with the bay and the north side (Bing image search thumbnails). Trees hide the west corner of the roof from the
aircraft: it is taken to match the rest. Estimated: the width of the steep roof edge (1.7 m), the terrace on the north side.
The top of the roof, which rises another 0.5 m or so to low ridges, is drawn flat. Left out: dormers, chimneys, roof lanterns,
balconies, the pediment over the door.

Frame: h.site(333.2, 50.9908, 7.13056), the record's pin: `along` runs north-north-west, `out` east-north-east to the entrance.
"""
import math


def draw(h):
    s = h.site(333.2, 50.9908, 7.13056)

    def steep(pts, eave, top, w):
        """Walls to the eaves, then a steep roof edge w wide on every side, and the flat top inside it."""
        n = len(pts)
        turn = 1 if sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) > 0 else -1
        nor = []
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            nor.append((-(b[1] - a[1]) / d * turn, (b[0] - a[0]) / d * turn))        # inward
        inner = []
        for i in range(n):
            p, q = nor[i - 1], nor[i]
            k = w / (1 + p[0] * q[0] + p[1] * q[1])
            inner.append((pts[i][0] + (p[0] + q[0]) * k, pts[i][1] + (p[1] + q[1]) * k))
        out = [h.part(s.ring(inner), 0, top)]
        for i in range(n):
            j = (i + 1) % n
            q = h.part(s.ring([pts[i], pts[j], inner[j], inner[i]]), 0, top, top - eave, 'skillion')
            q[5] = round((333.2 + math.degrees(math.atan2(-nor[i][1], -nor[i][0]))) % 360, 1)
            out.append(q)
        return out

    main = [(-2.7, -8.6), (20.2, -8.6), (20.2, 18.3), (12.8, 18.3), (12.8, 8.7), (5.1, 8.7), (5.1, 18.3), (-2.7, 18.3), (-2.7, 8.8), (-6.8, 8.8),
            (-6.8, .6), (-2.7, .6)]
    bay = [(6.2, -5.2), (6.2, -9.7), (7.9, -11.3), (10.1, -11.3), (11.7, -9.7), (11.7, -5.2)]
    P = steep(main, 13.1, 16.8, 1.7) + steep(bay, 13.1, 16.8, 1.5) + [
        h.part(s.box(5.1, 7.4, 8.7, 17), 0, 12.2),              # low strips either side of the entrance
        h.part(s.box(10.6, 12.8, 8.7, 17), 0, 12.2),
        h.part(s.box(7.4, 10.6, 8.7, 17.6), 0, 6.3),            # entrance
        h.part(s.box(-6.3, -2.7, 8.8, 17.6), 0, 5.6),           # annexes on the lawn side
        h.part(s.box(-6.4, -2.7, -8, .6), 0, 5.6),
        h.part(s.box(20.2, 22.4, 1.1, 8.6), 0, .8),             # terrace on the north side
    ]
    o = s.ring([(-6.4, -8), (-2.7, -8.6), (6.2, -8.6), (6.2, -9.7), (7.9, -11.3), (10.1, -11.3), (11.7, -9.7), (11.7, -8.6), (20.2, -8.6), (20.2, 1.1), (22.4, 1.1),
                (22.4, 8.6), (20.2, 8.6), (20.2, 18.3), (12.8, 18.3), (12.8, 17.6), (5.1, 17.6), (5.1, 18.3), (-2.7, 18.3), (-2.7, 17.6), (-6.3, 17.6),
                (-6.3, 8.8), (-6.8, 8.8), (-6.8, .6), (-6.4, .6)])
    return {
        'o': [o],
        'p': P,
        'v': 266,
        'g': ['.##.....##.',
              '####...####',
              '####...####',
              '###########',
              '#.##.#.##.#',
              '###########',
              '#.##.#.##.#',
              '#.#######.#',
              '###########',
              '#.##...##.#',
              '####...####'],
    }
