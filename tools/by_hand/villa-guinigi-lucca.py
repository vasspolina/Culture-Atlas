"""Villa Guinigi, Via della Quarquonia, Lucca: one very long brick block of two storeys and an attic under a low gabled roof, opened on the ground floor by
an arcade of eight arches to the garden on the north and by another of seven to the lawn on the south.

Measured, from Tuscany's open data: the walls (building survey of 2000, 85 by 16.5 m; the 2016 and 2019 aerials agree) and the roof (2021 1 m surface
model), counted from the north garden, 17.2 m above the sea: eaves 14.9, ridge 17.5.
From photographs seen (the north side from both ends, the south side straight on and from the west): the number of arches, their crowns at about 6 m, a
white wall some 4.5 m behind each arcade (depth estimated). The north arcade is placed by counting the window bays, good to about 2 m; the south one to
about 4 m. The arches are drawn square. Left out: the row of small brick merlons on each end wall.

`along` runs east (bearing 80.7), `out` south; the known side, to the garden, is minus `out`.
"""


def draw(h):
    s = h.site(80.7, 43.844981, 10.512344)
    b, part = s.box, h.part
    a0, a1, n, so = -42.6, 42.7, -11.5, 5
    E, C, D = 14.9, 6.1, 4.5                            # eaves, crown of the arches, depth of the arcades
    n0, n1, s0, s1 = -18, 16.5, -14, 12
    p = [part(b(a0, a1, n, so), C, E),
         part(b(a0, n0, n, -3.2), 0, C), part(b(n1, a1, n, -3.2), 0, C), part(b(n0, n1, n + D, -3.2), 0, C),
         part(b(a0, s0, -3.2, so), 0, C), part(b(s1, a1, -3.2, so), 0, C), part(b(s0, s1, -3.2, so - D), 0, C)]
    w = (n1 - n0) / 8
    p += [part(b(n0 + i * w - .45, n0 + i * w + .45, n, n + .8), 0, C) for i in range(1, 8)]
    w = (s1 - s0) / 7
    p += [part(b(s0 + i * w - .4, s0 + i * w + .4, so - .8, so), 0, C) for i in range(1, 7)]
    # the roof
    for lo, hi, falls in ((n - 1.1, -3.25, 350.7), (-3.25, so + 1.1, 170.7)):
        q = part(b(a0, a1, lo, hi), E, 17.5, 2.6, 'skillion')
        q[5] = falls
        p.append(q)
    return {'o': [b(a0, a1, n, so)], 'p': p, 'v': 145,
            'g': ['###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '###########',
                  '###.#.#.###',
                  '#.#.#.#.#.#',
                  '###.#.#.###']}
