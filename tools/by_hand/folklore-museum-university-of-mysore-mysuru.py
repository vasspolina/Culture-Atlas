"""Folklore Museum, University of Mysore: Jayalakshmi Vilas, a two-storey stuccoed mansion of the 1900s with a balustrade all
round, a pedimented bay and an arched carriage porch on the north and on the east, two wings that spread out behind it,
joined to it by a bridge, and a low yard building at the far end.

OpenStreetMap maps it all as one outline. The mansion's steps, the bays, the wings, the bridge, the light wells and the
rooflight terrace are measured on Esri's satellite pictures, one of 2020 before the repairs and the present one, and fitted
to that outline; the pictures lean, so a side may be a metre or two out. The sheet-metal shelters that cover the roofs
during the repairs are left out. No height is published: 14.5 m to the balustrade and about 17 m for the pediments are
estimates from doors, people and cars in photographs. The photographs show one of the porches; the other is drawn alike from
above. The wings (12.5 m) and the yard (5 m) are known only from above.
`along` runs 90 degrees, to the east; `out` runs south.
"""


def draw(h):
    s = h.site(90, 12.313651, 76.622322)
    ring = lambda pts: s.ring([(e, -n) for e, n in pts])
    box = lambda e0, e1, n0, n1: s.box(e0, e1, -n1, -n0)
    p = []

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    F, R, T = 7.3, 13.5, 14.5     # first-floor cornice, roof, top of the balustrade
    C = 13                        # the middle line

    def rail(e0, e1, n0, n1, base, top, w=.5):
        for q in ((e0, e1, n0, n0 + w), (e0, e1, n1 - w, n1), (e0, e0 + w, n0, n1), (e1 - w, e1, n0, n1)):
            add(box(*q), base, top)

    # The mansion, round a small light well; a narrower part and a bay step back on the south.
    W0, W1, N0, N1 = C - 22.7, C + 22.7, -4.2, 35.4
    add(box(W0, C - 3.5, N0, N1), 0, R)
    add(box(C + 3.5, W1, N0, N1), 0, R)
    add(box(C - 3.5, C + 3.5, 13, N1), 0, R)
    add(box(C - 3.5, C + 3.5, N0, 5), 0, R)
    rail(W0, W1, N0, N1, R, T)
    add(box(C - 17.8, C + 17.8, -14.4, N0), 0, R)
    rail(C - 17.8, C + 17.8, -14.4, N0, R, T)
    add(box(C - 6.5, C + 6.5, -19.6, -14.4), 0, T)
    # The corner pavilions stand a little forward.
    for e in (W0 - .8, W1 - 5.2):
        add(box(e, e + 6, N1 - 5.2, N1 + .8), 0, T + .6)
    # On the roof: the ballroom's terrace of round rooflights, and the small dome behind it.
    rail(C - 5.5, C + 5.5, 15, 29.6, R, R + 1.7)
    for e in (C - 2.4, C + 2.4):
        for n in (18.4, 22.3, 26.2):
            add(s.circle(e, -n, 1.4, 14), R, R + 1.1, .5, 'dome')
    add(box(C - 3.2, C + 3.2, -9.2, -2.8), R, R + 1.4)
    add(s.circle(C, 6, 2.8, 24), R + 1.4, R + 4.4, 2.6, 'dome')

    # A pedimented bay with an open upper storey, and the carriage porch before it: north, then east.
    def front(q, wall):
        half, m, bay, end = q
        turn = (lambda a0, a1, d0, d1: box(m + a0, m + a1, wall + d0, wall + d1)) if wall == N1 else \
               (lambda a0, a1, d0, d1: box(wall + d0, wall + d1, m + a0, m + a1))
        add(turn(-half, half, 0, bay), 0, F)
        add(turn(-half, half, 0, bay - 3.5), F, R)
        for a in (-half + .8, -half + 2.2, half - 2.2, half - .8):
            add(turn(a - .45, a + .45, bay - 1, bay - .1), F, 12.4)
        add(turn(-half, half, bay - 3.5, bay), 12.4, R + .4)
        for i in range(4):       # the ridge runs out from the wall, so the gable is stepped by hand
            k = half * (1 - (i + .5) / 4)
            add(turn(-k, k, 0, bay), round(R + .4 + .65 * i, 2), round(R + .4 + .65 * (i + 1), 2))
        for a0, a1 in ((-half, -half + 1.7), (half - 1.7, half)):
            for d0, d1 in ((bay, bay + 1.2), (end - 1.7, end)):
                add(turn(a0, a1, d0, d1), 0, 5.6)
        for a0 in (-2.6, 1.8):
            add(turn(a0, a0 + .8, end - 1.7, end), 0, 5.6)
        add(turn(-half, half, bay, end), 5.6, F)
        add(turn(-half, half, end - .4, end), F, F + 1)
        for a in (-half, half - .4):
            add(turn(a, a + .4, bay, end), F, F + 1)

    front((5.5, C + .5, 5.6, 12.3), N1)
    front((5.4, 14.6, 6.8, 14.6), W1)
    add(box(-14.6, W0, 9.9, 21), 0, T)            # the bay on the west
    # The two wings, turned out from the middle line, each round a narrow light well.
    west, east = [(-13, -21), (9.5, -32.5), (-7, -62), (-30, -51)], [(36, -21), (13.5, -32.5), (30.5, -65), (53, -53.5)]
    for q, t0, t1 in ((west, .36, .52), (east, .34, .5)):
        a, b, c, d = q
        at = lambda u, t: tuple(round((a[i] + (b[i] - a[i]) * u) * (1 - t) + (d[i] + (c[i] - d[i]) * u) * t, 2) for i in (0, 1))
        for u0, u1, v0, v1 in ((0, 1, 0, t0), (0, 1, t1, 1), (0, .3, t0, t1), (.75, 1, t0, t1)):
            add(ring([at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]), 0, 11.6)
        for u0, u1, v0, v1 in ((0, 1, 0, .015), (0, 1, .985, 1), (0, .02, 0, 1), (.98, 1, 0, 1)):
            add(ring([at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]), 11.6, 12.5)
    add(ring([(-18.5, -27.5), (-16, -22.5), (-13.4, -21.8), (-22.6, -37.6), (-26.4, -36)]), 0, 11.6)
    add(ring([(38.6, -26), (42.6, -28.5), (47.6, -37.5), (44, -39)]), 0, 11.6)
    # The bridge from the mansion to the wings, at the upper floor.
    add(box(C - 3.2, C + 2.8, -35, -19.6), 6.3, 7.3)
    for n in (-24.5, -30):
        for e in (C - 3.2, C + 2.2):
            add(box(e, e + .6, n - .3, n + .3), 0, 6.3)
    # The low building round a yard at the south end.
    for q in ((-1, 6.5, -96, -67), (22, 29.5, -96, -67), (6.5, 22, -76, -67), (6.5, 22, -96, -91)):
        add(box(*q), 0, 5)
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########']
    whole = [(C - 5, 47.7), (C - 5, N1), (W0, N1), (W0, 21), (-14.6, 21), (-14.6, 9.9), (W0, 9.9), (W0, N0), (C - 17.8, N0), (C - 17.8, -14.4), (-13, -21),
             (-30, -51), (-7, -62), (-1, -67), (-1, -96), (29.5, -96), (30.5, -65), (53, -53.5), (36, -21), (C + 17.8, -14.4), (C + 17.8, N0), (W1, N0),
             (W1, 9.2), (50.3, 9.2), (50.3, 20), (W1, 20), (W1, N1), (C + 6, N1), (C + 6, 47.7)]
    return {'o': [ring(whole)], 'p': p, 'v': 212, 'g': mark}
