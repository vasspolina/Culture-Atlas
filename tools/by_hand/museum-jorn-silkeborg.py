"""Museum Jorn, Silkeborg (Niels Frithiof Truelsen, opened 1982, extended by him in 1998; lex.dk, the museum's own history page): white
brick under dark metal roofs round a garden court. A row of six gables stands on the east side, a long wing with a
ridge of glass on the west, and between them the low bar whose court wall carries Jean Dubuffet's ceramic relief.

Measured: the plan only, from OpenStreetMap's outline, with ridges and valleys placed from Esri's aerial view.
No height was found (Denmark's height model needs a key), so heights are estimates from the museum's own aerial photograph and
Flickr 2940406765 and 2941261260, taking the entrance door as 2.3 m: gables 8 m, their eaves 4.8 m, the relief wall
4.3 m, the west wing's glass ridge 8.8 m, the flat roofs 4.2 m. The red-tiled house and the white screen walls beside it are
not drawn.
`along` runs across the museum to the east-north-east (bearing 74.9), `out` runs down the gables to the south-south-east.
"""


def draw(h):
    s = h.site(74.9)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    def lean(a0, a1, o0, o1, base, eave, top, down):
        q = part(s.box(a0, a1, o0, o1), base, top, top - eave, 'skillion')
        q[5] = down
        p.append(q)
    N, S, E, W = 344.9, 164.9, 74.9, 254.9
    # The low flat-roofed rooms along the north and east, stepping round the trees.
    p.append(part(s.ring([(-23.6, -33.8), (-21.2, -33.8), (-21.2, -38.3), (-1.3, -38.3), (-1.3, -41.0), (21.2, -41.0), (21.2, -38.3), (25.5, -38.3),
                          (28.0, -35.9), (28.0, -27.1), (32.4, -22.6), (32.4, -18.4), (34.8, -18.6), (34.8, 0.0), (9.7, 0), (9.7, -15.4), (5, -20), (-23.6, -20)]), 0, 4.2))
    p.append(part(s.ring([(9.7, 0), (32.3, 0), (32.3, 1.8), (30.3, 3.8), (30.4, 22.2), (27.9, 22.2), (27.9, 23.8), (25.8, 25.9), (25.8, 37.5), (23.6, 39.9), (17.0, 39.9),
                          (17.0, 42.2), (14.9, 44.3), (10.3, 44.3), (10.3, 42), (3.5, 42), (3.5, 28.6), (7.6, 24), (7.6, 3.6)]), 0, 4.2))
    lean(13.2, 23.4, -22.0, -19.6, 4.2, 4.3, 5.4, S)                    # a skylight near the entrance
    box(21.5, 26.0, 0.2, 5.6, 4.2, 5.2)                                 # plant
    # The six gables in three pairs: a short slope to the north, a longer one to the south.
    for a0, a1, o0, r, o1, lo, hi in ((9.7, 26.0, -15.4, -10.9, -6.8, 4.8, 5.2), (9.7, 21.4, -6.8, -2.6, 1.7, 5.2, 4.8), (5.4, 21.6, 6.1, 11.3, 15.6, 4.8, 5.2),
                                      (5.4, 17.0, 15.6, 19.9, 24.4, 5.2, 4.8), (1.3, 17.0, 28.6, 33.2, 37.7, 4.8, 5.2), (1.3, 12.6, 37.7, 41.8, 46.8, 5.2, 4.7)):
        lean(a0, a1, o0, r, 0, lo, 8.1, N)
        lean(a0, a1, r, o1, 0, hi, 8.1, S)
    # The bar behind the relief.
    lean(-19.3, 5.6, -20.8, -15.4, 0, 4.3, 7.7, S)
    lean(-23.0, 5.6, -24.0, -20.8, 0, 4.4, 7.7, N)
    # The west wing: a long roof to the west, a shorter one to the court, glass along the ridge; its end wall stands up as a fin.
    lean(-35.9, -24.8, -27.1, 9.0, 0, 4.1, 8.4, W)
    lean(-24.8, -19.3, -27.1, 9.0, 0, 5.4, 8.4, E)
    box(-26.2, -23.4, -14.5, 9.0, 7.6, 8.8)
    lean(-36.0, -24.8, 9.0, 9.6, 0, 4.5, 8.9, W)
    lean(-24.8, -18.6, 9.0, 9.6, 0, 6.6, 8.9, E)
    lean(-35.9, -25.6, 9.6, 15.3, 0, 3.9, 7.7, W)
    lean(-32.9, -25.6, 15.3, 18.0, 0, 5.0, 7.7, W)
    lean(-25.6, -18.6, 9.6, 15.3, 0, 5.2, 7.7, E)
    lean(-25.6, -21.2, 15.3, 18.0, 0, 6.1, 7.7, E)
    o = [(-21.2, -38.3), (-1.3, -38.3), (-1.3, -41.0), (21.2, -41.0), (21.2, -38.3), (25.5, -38.3), (28.0, -35.9), (28.0, -27.1), (32.4, -22.6), (32.4, -18.4),
         (34.8, -18.6), (34.8, 0.0), (32.3, 0.0), (32.3, 1.8), (30.3, 3.8), (30.4, 22.2), (27.9, 22.2), (27.9, 23.8), (25.8, 25.9), (25.8, 37.5), (23.6, 39.9), (17.0, 39.9),
         (17.0, 42.2), (14.9, 44.3), (10.3, 44.3), (10.3, 46.8), (1.3, 46.8), (1.3, 28.6), (5.3, 23.8), (5.4, 6.2), (7.6, 6.1), (7.6, 3.6), (9.6, 1.5), (9.7, -15.4),
         (-19.3, -15.4), (-19.3, 8.9), (-18.6, 8.9), (-18.6, 15.3), (-21.2, 15.3), (-21.2, 18.0), (-32.9, 18.0), (-32.9, 15.3), (-35.9, 15.3), (-35.9, -27.1),
         (-23.6, -27.1), (-23.6, -33.8), (-21.2, -33.8)]
    mark = ['..#....#...',
            '.###..###..',
            '#####.#####',
            '#...###...#',
            '#...#.#...#',
            '#...#.#...#',
            '###########']
    # From the south-west, over the wing with the glass ridge into the court and at the row of gables.
    return {'o': [s.ring(o)], 'p': p, 'v': 40, 'g': mark}
