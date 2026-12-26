"""La Capilla del Hombre, Quito: a windowless box of rough stone with a cut-off cone standing on its flat roof.

Conceived by Oswaldo Guayasamin, architect Handel Guayasamin, begun 1995, opened 2002 (project data in Ekos magazine, which also
gives the main building as 30 by 30 m). Measured: OpenStreetMap's outline (29.7 by 29.6 m, with a smaller block on the south
side) agrees with that figure and with the Esri satellite view, which gives the cone's foot as 10 m across. Shape from a
photograph on Wikimedia Commons taken from the north-east, above the roof. Estimated from it: wall 7 m, cone 6.4 m, its top
3.4 m across. The south block is known only from above; its 4.5 m is judged from its shadow. The storey under the
ground is not drawn. The Guayasamin house next to it is another record. `along` runs east, `out` south.
"""


def draw(h):
    s = h.site(81.8)
    k = 111320
    pt = lambda e, n: s.of([h.pin[1] + e / k, h.pin[0] + n / 111320])
    ring = s.ring([pt(-16.7, 12.6), pt(12.4, 16.8), pt(16.7, -12.6), pt(-12.4, -16.9)])
    block = s.ring([pt(-3.9, -15.7), pt(7.7, -13.9), pt(9.6, -27.0), pt(-2.0, -28.7)])
    p = [h.part(ring, 0, 6.6), h.part(block, 0, 4.5)]
    # The edge of the wall stands a little above the roof.
    c = lambda d: [pt(-16.7 + d, 12.6 - d), pt(12.4 - d, 16.8 - d), pt(16.7 - d, -12.6 + d), pt(-12.4 + d, -16.9 + d)]
    p.append([[ring, s.ring(c(0.7))], 6.6, 7.0, 0, '', None, 0])
    # The cone, in rings, with its mast.
    a, o = pt(0, 0)
    n = 16
    for i in range(n):
        p.append(h.part(s.circle(a, o, 5.0 - 3.3 * (i + 0.5) / n, 32), 6.6 + 6.8 * i / n, 6.6 + 6.8 * (i + 1) / n))
    p.append(h.part(s.circle(a, o, 0.12, 6), 13.4, 16.0))
    # Rows of low rooflights along the foot of the north and east walls.
    for i in range(5):
        x = -4.6 + i * 2.1
        p.append(h.part(s.box(x, x + 1.4, -17.0, -15.6), 0, 0.5))
        p.append(h.part(s.box(15.6, 17.0, x, x + 1.4), 0, 0.5))
    # Its mark: the cone on the stone box.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [ring, block], 'p': p, 'v': 215, 'g': mark}
