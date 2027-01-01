"""Cedar Rapids Museum of Art, 410 Third Avenue SE, Cedar Rapids, Iowa.

Two buildings joined by a glass hall. On the corner of Fifth Street stands the city's Carnegie library of 1905, two storeys
of brick and stone over a raised basement. West of it is the museum building of 1989 by Charles Moore with Centerbrook:
four flat-roofed blocks that step back from Third Avenue one after another, fronted by a pergola on pairs of blue columns.
Between the two is the glass winter garden, its gable turned to the street over the entrance steps.

Sources: OpenStreetMap way 180634136 (named for the museum) for every wall line, checked on the Esri aerial; photographs
of the Third Avenue front (kdat.com, hellocedarrapids.com, Alamy, amanacolonies.com) and of the library door.
Heights are read from the photographs by storeys, none is published or measured: library 12 (basement and two storeys),
museum blocks 12, winter garden ridge 13.5 with eaves at 9, entrance gable 8.5, pergola 5.5.
Estimated: how far the walls stand behind the pergola line (3 m, from the aerial).
Left out: the entrance steps and planters, roof machinery, the fire stair.

`along` runs north-east along Third Avenue (bearing 52), `out` runs south-east, towards the avenue.
"""


def draw(h):
    s = h.site(52, 41.9789, -91.6643)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        p.append(q)
        return q

    # Carnegie library on the corner, and its rear addition
    box(1, 34.2, -12.1, 12.7, 12)
    box(12.1, 26.5, -14.4, -12.1, 12)
    # the 1989 building: four blocks stepping back to the west
    steps = [(-26.8, -16.2, -14.0, 10.9), (-36.7, -26.8, -16.6, 8.3), (-49.6, -36.7, -19.1, 5.7), (-54.7, -49.6, -21.7, 2.8)]
    for a0, a1, o0, o1 in steps:
        box(a0, a1, o0, o1 - 3, 12)
        # pergola along the front of each block, on a pair of columns
        box(a0, a1, o1 - 3, o1, 5.5, base=4.7)
        for a in ((a0 + a1) / 2 - 1.4, (a0 + a1) / 2 + 1.4):
            p.append(h.part(s.circle(a, o1 - 0.8, 0.5, 10), 0, 4.7))
    # winter garden: gable to the street
    q = box(-16.2, 1, -10.5, 6.3, 13.5, 4.5, 'gabled')
    q[6] = 1
    # entrance gable and the pergola across it
    q = box(-12.5, -2.5, 6.3, 9.2, 8.5, 2.8, 'gabled')
    q[6] = 1
    box(-16.2, -12.5, 6.3, 9.2, 5.5, base=4.7)
    box(-2.5, 1, 6.3, 9.2, 5.5, base=4.7)
    for a in (-14.8, -11.8, -3.2, -0.2):
        p.append(h.part(s.circle(a, 8.6, 0.5, 10), 0, 4.7))
    o = [(1, -12.1), (12.1, -12.1), (12.1, -14.4), (26.5, -14.4), (26.5, -12.1), (34.2, -12.1), (34.2, 12.7), (1, 12.7), (1, 9.2),
         (-16.2, 9.2), (-16.2, 10.9), (-26.8, 10.9), (-26.8, 8.3), (-36.7, 8.3), (-36.7, 5.7), (-49.6, 5.7), (-49.6, 2.8), (-54.7, 2.8),
         (-54.7, -21.7), (-49.6, -21.7), (-49.6, -19.1), (-36.7, -19.1), (-36.7, -16.6), (-26.8, -16.6), (-26.8, -14.0), (-16.2, -14.0),
         (-16.2, -10.5), (1, -10.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 322, 'g': [
        '.....#.....',
        '....###....',
        '####.#.####',
        '####.#.####',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
