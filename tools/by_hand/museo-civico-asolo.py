"""Museo Civico di Asolo: the two joined buildings its own site names as its seat, the bishop's palace (Palazzo del Vescovado) and the Loggia
della Ragione, a frescoed hall raised over an open arcade (15th century). The town's tourist office has a room in the Loggia.

`along` runs north (bearing -7 degrees) with the fronts, `out` runs east to Piazza Garibaldi. Ground = the piazza in front of the Loggia.
South of the palace's front the ground drops about 4 m to the cathedral square, so the palace shows one more storey there.

Plan: two aerial pictures (the Veneto region's and Esri's), which lean different ways, with OpenStreetMap's and the region's outlines; good to about 1 m.
Heights: no survey is open. The eaves are read from two street photographs whose cameras were fitted to the plan with the eye
at 1.6 m: palace 9.6 m, Loggia 7.9 m (they agree within half a metre; the palace has three storeys). The south wing's eaves are about
0.9 m lower in the same photograph. Estimated: the ridges, from the slope the photographs show; the number and place of the arcade's columns.
"""


def draw(h):
    s = h.site(-7, 45.802, 11.91314)
    part = h.part
    pal = [(-20.7, 16.6), (0, 16.6), (0, .4), (-9.5, .6), (-13.5, 2), (-20.7, 1.9)]
    x0, x1, o0, o1 = .1, 8.7, -2.3, 13.7
    up = 3.4                                                   # the hall's floor over the arcade
    p = [
        part(s.ring(pal), 0, 9.6),
        part(s.box(-21.5, .9, .2, 17.5), 9.6, 11.8, 2.2, 'hipped'),
        # the south wing
        part(s.box(-28, -20.7, 2, 15.6), 0, 8.7),
        part(s.box(-28.9, -20.7, 1.1, 16.5), 8.7, 10.7, 2, 'hipped'),
        # the Loggia: the hall above, the arcade below
        part(s.box(x0, x1, o0, o1), up, 7.9),
        part(s.box(x0, x1 + 1, o0 - .5, o1 + 1), 7.9, 10.2, 2.3, 'hipped'),
        part(s.box(x0, x1, o0, .2), 0, up),
        part(s.box(x0, 3, o1 - .7, o1), 0, up),
        part(s.box(5.8, x1, o1 - .7, o1), 0, up),
    ]
    for i in range(5):
        p.append(part(s.circle(x1 - .35, 11.2 - 2.2 * i, .28, 12), 0, up))
    o = [(-28, 15.6), (-20.7, 15.6), (-20.7, 16.6), (0, 16.6), (0, o1), (x1, o1), (x1, o0), (x0, o0), (0, .4), (-9.5, .6), (-13.5, 2), (-28, 2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 240, 'g': [
        '###########',
        '.#########.',
        '.######....',
        '.######....',
        '.#.#.######',
        '.######.##.',
        '.#.#.#.####',
        '.######.##.',
        '.#.#.#.#..#',
        '.#######..#',
        '.###.###..#']}
