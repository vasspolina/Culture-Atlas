"""Athenaeum, 201 Prince Street, Alexandria, Virginia: a small temple-fronted hall, with one gabled roof over the whole
building and a porch of four columns facing Prince Street.

Measured, from the open laser survey of northern Virginia (USGS 3DEP, VA_NorthernVA_1_B22), above the walk in front of the
steps (8.75 m above sea): roof edge 7.55 m, ridge 9.75 m, roof 10.9 by 20 m. The walls are OpenStreetMap way 227894492,
which the survey confirms to about 0.3 m; the Esri aerial lies some 2.5 m off there. The ground falls about a metre to the back.
Estimated from photographs of the front (Liberty Photo Art, Alamy, Getty): the column height, spacing and
thickness, the depth of the porch, its floor (0.85 m) and steps. The building's date is not given: no source for it was read.
Left out: windows, door surrounds, the chimney, the brick garden wall.

`along` runs along Prince Street (bearing 98.6), `out` south towards it.
"""


def draw(h):
    s = h.site(98.6, 38.80332, -77.04177)
    W, E, N, S = -12.9, -2.7, -21.3, -2.0
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    box(W, E, N, S - 2.1, 6)                         # the hall
    box(W, E, S - 2.1, S, .85)                       # porch floor
    box(W, E, S, S + .4, .57)
    box(W, E, S + .4, S + .8, .28)
    for i in range(4):
        a = W + .55 + i * (E - W - 1.1) / 3
        p.append(h.part(s.circle(a, S - .55, .44, 16), .85, 6))
    box(W, E, N, S, 7, 6)                            # entablature
    box(-13.15, -2.25, -21.75, -1.75, 9.75, 7, 2.2, 'gabled')
    return {'o': [s.box(W, E, N, S + .8)], 'p': p, 'v': 332, 'g': [
        '.....#.....',
        '...#####...',
        '.#########.',
        '###########',
        '###########',
        '.#..#.#..#.',
        '.#..#.#..#.',
        '.#..#.#..#.',
        '.#..#.#..#.',
        '###########']}
