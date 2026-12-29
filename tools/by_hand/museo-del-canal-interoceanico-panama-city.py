"""Museo del Canal Interoceánico, Plaza de la Independencia, Panama City: the former Grand Hotel (1875, OpenStreetMap).

Three storeys on a deep corner block. To the square, on the north, five open arches under two storeys of tall windows,
a long balcony, a wide flat eave and a steep tiled mansard with five dormers; behind it two low tiled ranges run back
along the side streets round a middle with lower flat roofs and roof lights, to a hipped range on Avenida A.

Plan: OpenStreetMap's outline (26.7 x 55.9 m), taken as the wall line; the roofs are measured on Esri World Imagery (0.08 m a
pixel), moved 1.7 m west to match it. Heights are estimates, none is published: scaled from a square-on
photograph of the front against its width (ground floor 6.3 m, eave 15.4 m, top of the mansard about 19.6 m). The
level of the flat roofs in the middle is the least certain: it was seen only from above.

`along` runs along the front to the east (95.4 degrees); `out` runs south, away from the square.
"""


def draw(h):
    s = h.site(95.4)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    W, E, N, S = -12.6, 12.7, -30.0, 24.7
    # The arcade to the square: six piers, stepped arches, the wall behind.
    box(W, E, N + 3.6, -12.0, 0, 6.3)
    bay = (E - W - 1.6) / 5
    for i in range(6):
        a = W + 0.8 + bay * i
        half = 1.2 if i in (0, 5) else 0.6
        c = a + (0.4 if i == 0 else -0.4 if i == 5 else 0)
        box(c - half, c + half, N, N + 0.9, 0, 5.2)
        if i < 5:
            box(a + 0.6, a + 1.2, N, N + 0.9, 4.2, 5.2)
            box(a + bay - 1.2, a + bay - 0.6, N, N + 0.9, 4.2, 5.2)
    box(W, E, N, N + 3.6, 5.2, 6.3)
    box(W, W + 0.8, N + 2.8, N + 3.6, 0, 5.2)
    box(E - 0.8, E, N + 2.8, N + 3.6, 0, 5.2)
    # The two upper storeys of the front block, the course below them and the balcony.
    box(W - 0.15, E + 0.15, N - 0.15, -12.0, 6.3, 6.7)
    box(W, E, N, -12.0, 6.7, 14.7)
    box(-7.6, 7.7, N - 1.0, N, 6.3, 7.6)
    # The side ranges and the rear range, and the flat roofs they enclose.
    box(W, -7.0, -12.0, S, 0, 14.7)
    box(6.0, E, -12.0, S, 0, 14.7)
    box(-7.0, 6.0, 17.0, S, 0, 14.7)
    box(-7.0, 6.0, -12.0, 17.0, 0, 13.4)
    box(-4.6, 2.6, -11.5, -2.0, 13.4, 14.6)
    box(-5.2, 3.2, -2.0, 3.9, 13.4, 16.0)
    box(-4.6, 1.8, 3.9, 13.0, 13.4, 14.6)
    # The eave all round.
    e = 1.1
    box(W - e, E + e, N - e, -12.0, 14.7, 15.4)
    box(W - e, -6.6, -12.0, S + e, 14.7, 15.4)
    box(5.6, E + e, -12.0, S + e, 14.7, 15.4)
    box(-6.6, 5.6, 16.6, S + e, 14.7, 15.4)
    # The mansard over the front block: steep sides, then a low hipped top; and its dormers.
    for d, z0, z1 in ((0.0, 15.4, 16.4), (0.35, 16.4, 17.4), (0.7, 17.4, 18.3)):
        box(W + 0.7 + d, E - 0.7 - d, N + 0.7 + d, -12.6 - d, z0, z1)
    box(W + 1.7, E - 1.7, N + 1.7, -13.6, 18.3, 19.6, 1.3, 'hipped')
    for i in range(5):
        a = W + 0.8 + bay * (i + 0.5)
        box(a - 0.75, a + 0.75, N + 0.2, N + 2.2, 15.4, 17.7, 0.5, 'round')
    # The low tiled roofs on the side ranges, and the rear hip.
    box(W - 0.6, -6.8, -12.0, 17.0, 15.4, 16.4, 1.0, 'gabled')
    box(5.8, E + 0.6, -12.0, 17.0, 15.4, 16.4, 1.0, 'gabled')
    box(W + 3.0, E - 3.0, 16.8, S + 0.6, 15.4, 18.0, 2.6, 'hipped')
    # Its mark: the front, dormers in the mansard, two rows of windows, five arches.
    mark = ['..#######..',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the square: the camera looks south.
    return {'o': [s.box(-13.3, 13.4, -30.6, 25.3)], 'p': p, 'v': 182, 'g': mark}
