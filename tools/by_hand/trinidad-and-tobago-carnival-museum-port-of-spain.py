"""Trinidad and Tobago Carnival Museum: the old Penny Bank, on the north-east corner of Duke and Charlotte Streets, Port of Spain.

OpenStreetMap maps nothing on this corner. The corner is established from a photograph (Caribbean National Weekly, 2026): the row of red awnings that
follows the building on one street stands on Duke Street, east of the north-east corner, in Esri's aerial view.
Measured: the plan and the roofs, from Esri World Imagery (the Clarity set), moved 3.6 m west and 4 m north to agree with OpenStreetMap's
neighbours: 28 m on Duke Street, 24 m on Charlotte Street. Estimated: heights, from the corner door: stone ground floor
4.2 m, parapet 8.6 m. The yard side has been seen only from above.
`along` runs east on Duke Street, `out` runs south, both from the pin.
"""


def draw(h):
    s = h.site(90)
    p = []

    def add(ring, base, top, roof=0, shape='', down=None):
        p.append([[ring], base, top, roof, shape, down, 0])

    b = lambda x0, x1, y0, y1: s.box(x0, x1, -y1, -y0)
    r = lambda pts: s.ring([(x, -y) for x, y in pts])
    W, E, S, N, C = 2.6, 30.8, 4.9, 29.0, 1.9                      # the four walls; C cuts the corner

    def shell(d):
        return r([(W - d, S + C - d * .4), (W + C - d * .4, S - d), (E + d, S - d), (E + d, 21.6), (27.3, 21.6), (27.3, N), (W - d, N)])
    add(shell(0.12), 0, 4.2)                                       # stone ground floor
    add(shell(0.22), 4.2, 4.5)                                     # band
    add(shell(0), 4.5, 7.5)                                        # rendered upper floor
    # The parapet along both streets, with the cut corner.
    add(r([(W, N), (W, S + C), (W + C, S), (E, S), (E, S + .35), (W + C + .15, S + .35), (W + .35, S + C + .15), (W + .35, N)]), 7.5, 8.6)
    # Roofs behind it: falling to each street, a flat one in the angle, a low one at the north end.
    add(b(W + .4, 9.6, S + 2.2, 22.0), 7.5, 8.4, 0.9, 'skillion', 270)
    add(b(9.6, E - .3, S + .4, 13.2), 7.5, 8.4, 0.9, 'skillion', 180)
    add(b(9.6, E - .3, 13.2, 21.4), 7.5, 8.1)
    add(b(W + .4, 27.2, 22.0, N), 7.5, 8.3, 0.8, 'gabled')
    # Door in the cut corner under its arch, and the canopies over the side doors.
    add(r([(W + .2, S + C - .5), (W + C - .5, S + .2), (W + C - .75, S - .1), (W - .1, S + C - .75)]), 3.3, 4.2)
    add(b(24.6, 27.4, S - 1.1, S), 2.9, 3.1)
    add(b(W - 1.1, W, 20.6, 23.2), 2.9, 3.1)
    # Its mark: the cut corner with the bank door, plain windows above, larger ones in the stone below.
    mark = ['###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '####.#.####',
            '####.#.####']
    return {'o': [shell(0)], 'p': p, 'v': 45, 'g': mark}
