"""Museo Ostiense, in the excavations of Ostia Antica: the old salt store (Casone del Sale) of the papal works, given a long plain classical front
with a low pediment in the 1860s. Behind the front block a deep hall with low tiled roofs on both sides and three gabled lanterns with skylights
down the middle, and a lower room with a glazed roof at the back.

Measured: the plan from OpenStreetMap (ways 85535159 and 1527476537, 29 m wide); its length drawn 1.5 m shorter, as Esri's dated aerials of 2022 and
2025 show it; roofs and lanterns from the same aerials, moved back by their lean. Heights of the front from the drawn elevation on the park's own
page about the building, scaled on that width: cornice 9.8 m, top of the pediment 11.4 m, pediment 9 m wide.
Worked out from the shadows and a drone photograph: the hall stands about 1.7 m lower than the front block. A photograph of the front corner shows
the same. The City of Rome's volumes give 11.0 m for the front block, near the top of the pediment, and 4.7 m for the hall, which that photograph rules out.
Estimated: roof slopes, lantern heights (about 12 m), the back room (6 m). A small light well in the front block is left out.

`along` runs with the front (bearing 61.4), `out` south-south-east to the ruins.
"""


def draw(h):
    B = 61.4
    s = h.site(B, 41.755543, 12.287711)
    b, part = s.box, h.part
    W, E, F, M, N = -14.4, 14.6, 18.6, 9.0, -18.0     # sides, front, back of the front block, back of the hall
    H, C = 8.0, 9.8                                  # hall eaves, front cornice
    m = .1                                           # the middle of the front

    def roof(ring, base, top, rise, shape, to=None, across=0):
        """to: the compass bearing a single slope falls to."""
        q = part(ring, base, top, rise, shape)
        q[5], q[6] = to, across
        return q

    # front block, its middle a little forward, cornice and pediment
    p = [part(b(W, E, M, F), 0, C), part(b(m - 4.1, m + 4.1, F, F + .3), 0, C),
         part(b(W - .4, E + .4, F - .6, F + .5), C - .6, C), part(b(m - 4.5, m + 4.5, F, F + .8), C - .6, C),
         roof(b(m - 4.5, m + 4.5, F - 3.0, F + .8), C, 11.4, 1.6, 'gabled', across=1),
         roof(b(W, E, M, F - .6), C, 10.7, .9, 'skillion', (B + 90) % 360)]
    # corner piers of the front, turning the corner
    p += [part(b(W - .15, W + 1.0, F - 1.2, F + .15), 0, C), part(b(E - 1.0, E + .15, F - 1.2, F + .15), 0, C)]
    # hall: walls, a low slope to each side
    p += [part(b(W, E, N, M), 0, H),
          roof(b(W - .3, m, N - .3, M), H, 10.3, 2.3, 'skillion', (B + 180) % 360), roof(b(m, E + .3, N - .3, M), H, 10.3, 2.3, 'skillion', B)]
    # the three lanterns, gabled to the front, each with a raised skylight
    for a0, a1, o0, o1 in ((-4.6, 4.8, -16.8, -9.0), (-5.6, 5.8, -7.4, .1), (-4.0, 4.6, 1.8, 8.2)):
        c, l = (a0 + a1) / 2, (o0 + o1) / 2
        p += [part(b(a0, a1, o0, o1), H, 10.7), roof(b(a0 - .2, a1 + .2, o0 - .2, o1 + .2), 10.7, 12.0, 1.3, 'gabled', across=int(o1 - o0 < a1 - a0)),
              roof(b(c - 3.0, c + 3.0, l - 1.6, l + 1.6), 11.2, 12.4, .6, 'gabled', across=0)]
    # back room, with a parapet round its glazed roof
    p += [part(b(-13.0, 13.2, -26.0, N), 0, 5.4)]
    p += [part(b(-13.0, 13.2, -26.0, -25.5), 5.4, 6.0), part(b(-13.0, -12.5, -26.0, N), 5.4, 6.0), part(b(12.7, 13.2, -26.0, N), 5.4, 6.0)]
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.........#',
            '#.#.###.#.#',
            '#.#.....#.#',
            '###########',
            '#.#.###.#.#',
            '#...#.#...#',
            '#####.#####']
    o = [(W, F), (E, F), (E, N), (13.2, N), (13.2, -26.0), (-13.0, -26.0), (-13.0, N), (W, N)]
    # From the ruins, a little to the east of the front.
    return {'o': [s.ring(o)], 'p': p, 'v': 312, 'g': mark}
