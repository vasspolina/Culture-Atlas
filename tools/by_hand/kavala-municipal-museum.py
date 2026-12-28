"""Kavala Municipal Museum, in the Municipal Tobacco Warehouse on Kapnergati Square: a long four-storey block under four tiled roofs side by
side, each closed towards the square by a curved attic piece with an arched top.

It stands about 300 m west-north-west of the record's pin.
Plan: OpenStreetMap's outline (way 320195356), 49.4 by 19.3 m; the cadastre's aerial shows the same block and the four ridges running back
from the front.
Heights: solved from five photographs of the front together, scaled by that outline: main cornice 15.0 m, tops of the attic arches 18.3, good
to about 0.4 m; a photograph from the air gives ridges near the arch tops.
Estimated: ridges 18.2 and valleys 15.5, attic wall 16.0, shoulders of the attic pieces 17.2.
Left out: pilasters, urns, balconies, scrolls and small arches of the attic.

`along` runs east along the front, `out` south to the square; 0, 0 is 40.93835, 24.4093.
"""


def draw(h):
    s = h.site(100, 40.93835, 24.4093)
    P = h.part
    L, R, B, F = -24.4, 25.1, -15.3, 4.1
    u = (R - L) / 4
    p = [P(s.box(L, R, B, F), 0, 15.0), P(s.box(L, R, F - .6, F), 15.0, 16.0)]
    for n in range(4):
        q = P(s.box(L + u * n, L + u * (n + 1), B, F - .6), 15.0, 18.2, 2.7, 'gabled')
        q[5] = 100
        c = L + u * (n + .5)
        r = P(s.box(c - 1.5, c + 1.5, F - .9, F), 17.2, 18.3, 1.1, 'round')
        r[5] = 100
        p += [q, P(s.box(c - 2.5, c + 2.5, F - .9, F), 15.0, 17.2), r]
    return {'o': [s.box(L, R, B, F)], 'p': p, 'v': 25,
            'g': ['.#..#..#..#',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#']}
