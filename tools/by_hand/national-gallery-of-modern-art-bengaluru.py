"""National Gallery of Modern Art, Bengaluru (opened 2009): the Manikyavelu Mansion, a two-storey stuccoed house with raised
corner pavilions, open galleries between them and a wide carriage porch, extended by Venkataramanan Associates with a new
gallery block to the south, joined by a passage, and a two-storey block across the pool to the north.

The outlines are OpenStreetMap's, with the mansion's west side corrected on Esri's satellite pictures (trees hide much of
the grounds). No height is published. The mansion's are scaled on a photograph of its north front from its width of about
21.5 m: gallery floor 5.9 m, balustrade 10.6, corner pavilions 12.4. Photographs show the north and south fronts and the
porch. The new blocks (about 8 m) are estimates: the north one is seen in part, the south one only from above and inside.
`along` runs 90 degrees, to the east; `out` runs south.
"""


def draw(h):
    s = h.site(90, 12.989747, 77.58815)
    box = lambda e0, e1, n0, n1: s.box(e0, e1, -n1, -n0)
    p = []

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    E0, E1, N0, N1 = -24, -2.5, -54.5, -28.5      # the mansion
    P, D = 5.3, 3                                 # corner pavilions, depth of the open galleries
    F, B, T = 5.9, 10.6, 12.4
    add(box(E0, E1, N0, N1), 0, .9)
    add(box(E0 + D, E1 - D, N0 + D, N1 - D), 0, 10)
    for e in (E0, E1 - P):
        for n in (N0, N1 - P):
            add(box(e, e + P, n, n + P), 0, T - .9)
            add(box(e - .3, e + P + .3, n - .3, n + P + .3), T - .9, T)
    # The galleries between the pavilions: an upper floor and a roof edge on columns.
    for n0, n1, col in ((N0 + .2, N0 + D, N0 + .5), (N1 - D, N1 - .2, N1 - .5)):
        add(box(E0 + P, E1 - P, n0, n1), F - .6, F)
        add(box(E0 + P, E1 - P, n0, n1), 9.4, B)
        for t in (.36, .64):
            e = E0 + P + (E1 - E0 - 2 * P) * t
            add(s.circle(e, -col, .3, 10), .9, F - .6)
            add(s.circle(e, -col, .24, 10), F, 9.4)
    for e0, e1, col in ((E0 + .2, E0 + D, E0 + .5), (E1 - D, E1 + 1.2, E1 + .8)):
        add(box(e0, e1, N0 + P, N1 - P), F - .6, F)
        add(box(e0, e1, N0 + P, N1 - P), 9.4, B)
        for t in (.2, .4, .6, .8):
            n = N0 + P + (N1 - N0 - 2 * P) * t
            add(s.circle(col, -n, .3, 10), .9, F - .6)
            add(s.circle(col, -n, .24, 10), F, 9.4)
    # Two tiled roofs side by side behind the balustrade.
    for n0, n1 in ((-51.8, -41.5), (-41.5, -31.2)):
        add(box(E0 + D - .3, E1 - D + .3, n0, n1), 10, 13.4, 3.4, 'hipped')
    # The carriage porch: a flat terrace on eight columns, with a railing.
    add(box(E1, 7.6, -52.2, -31), F - .8, F)
    for q in ((7.2, 7.6, -52.2, -31), (E1, 7.6, -31.4, -31), (E1, 7.6, -52.2, -51.8)):
        add(box(*q), F, F + 1)
    for i in range(8):
        n = -51.5 + 19.8 * i / 7
        add(box(6.6, 7.4, n - .4, n + .4), 0, F - .8)
    for n in (-51.5, -31.7):
        add(box(1.2, 2, n - .4, n + .4), 0, F - .8)
    # The passage and the new gallery to the south, with its strip of high windows.
    add(box(-26.4, -19.8, -70, N0), 0, 6)
    add(box(-42, .6, -94.2, -70), 0, 8)
    add(box(-38, -9, -75, -71.5), 8, 9.8)
    # The block across the pool and the open frame at its end; the low buildings on the west edge.
    add(box(-28, -3, -5.8, 14.4), 0, 8)
    for n in (-.5, 3.3, 7.1, 10.9):
        add(box(-3, 6.4, n - .25, n + .25), 7.3, 8)
        add(box(5.7, 6.4, n - .35, n + .35), 0, 7.3)
    add(box(5.7, 6.4, -.8, 11.2), 7.3, 8)
    add(box(-49.5, -43, -35.2, -8), 0, 5)
    add(box(-40.5, -31.5, -50, -42), 0, 6)
    outlines = [[(E0, N1), (E1, N1), (E1, -31), (7.6, -31), (7.6, -52.2), (E1, -52.2), (E1, N0), (-19.8, N0), (-19.8, -70), (.6, -70), (.6, -94.2),
                 (-42, -94.2), (-42, -70), (-26.4, -70), (-26.4, N0), (E0, N0)],
                [(-28, 14.4), (-3, 14.4), (-3, -5.8), (-28, -5.8)], [(-49.5, -8), (-43, -8), (-43, -35.2), (-49.5, -35.2)],
                [(-40.5, -42), (-31.5, -42), (-31.5, -50), (-40.5, -50)]]
    # The front over the pool: two pavilions and the galleries between them.
    mark = ['....###....',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring([(e, -n) for e, n in q]) for q in outlines], 'p': p, 'v': 222, 'g': mark}
