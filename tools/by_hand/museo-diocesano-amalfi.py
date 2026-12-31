"""Museo Diocesano di Amalfi: the Basilica of the Crucifix, beside the cathedral, and the Cloister of Paradise on its north side.

The museum opened in the basilica in 1995 and its ticket takes in the cloister and the crypt (napolike.it, museionline.info).
The cathedral, its porch and stair and the bell tower are other buildings of the same group and are left out.
The plan is OpenStreetMap's (way 254643204, the basilica; relation 18856362, the cloister with its garden).
Measured on photographs: the basilica's eaves, 15.6 m, and ridge, 18.8 m, both within 0.8 m, and the place of its south wall, from
four views of the west front (two from the square, two from the air) whose cameras were solved together against the plan of
the cathedral, the porch and the bell tower. From inside the cloister, two more photographs give the eaves as 15.5 m,
so the cloister floor and the porch floor lie at about the same level, which is the ground here; the square is a long stair lower.
The cloister: its parapet (0.9 m) and capitals (2.5 m) against people of ordinary height standing by them; the scalloped
top of the garden walls, 7.9 m, and the dips between, 6.8 m, by the same two cameras, within 0.6 m (those views also put the
garden 1 to 2 m farther north and a little longer than OpenStreetMap, which is kept).
Seen: three scallops to a side, the flat roof behind them, tall crossed arches on slim paired columns.
Estimated: the width of the walks, the exact number of columns (each pair is drawn as one), the height of the flat roof
(level with the dips). OpenStreetMap rounds off the east end; no photograph shows an apse, so the end is drawn straight.
`along` runs east along the nave, `out` south towards the cathedral; both start at the record's pin.
"""


def draw(h):
    s = h.site(79, 40.63463977, 14.603138391)
    p = []

    # the basilica: one tall hall under a gabled roof
    W, E, N, S, R = -11.8, 22.6, -2.7, 7.2, 2.25
    p.append(h.part(s.box(W, E, N, S), 0, 15.6))
    p.append(s.slope([(W - .3, N - .3), (E + .3, N - .3)], [(W - .3, R), (E + .3, R)], 15.6, 18.8))
    p.append(s.slope([(W - .3, S + .3), (E + .3, S + .3)], [(W - .3, R), (E + .3, R)], 15.6, 18.8))

    # the cloister: closed walls outside, open walks round the garden, one flat roof
    outer = [(6.0, -27.2), (10.0, -27.5), (12.8, -26.4), (17.7, -2.7), (-12.0, -2.7), (-16.1, -11.2)]
    garden = [(8.9, -20.4), (13.3, -12.5), (4.2, -7.5), (-0.2, -15.3)]
    walk = [(8.3, -24.1), (15.9, -10.1), (2.9, -2.9), (-4.9, -16.7)]
    ranges = h.part(s.ring(outer), 0, 6.4)
    ranges[0].append(s.ring(walk))
    roof = h.part(s.ring(outer), 6.4, 6.8)
    roof[0].append(s.ring(garden))
    c = (sum(a for a, _ in garden) / 4, sum(o for _, o in garden) / 4)
    rim = [(a + (a - c[0]) * .07, o + (o - c[1]) * .07) for a, o in garden]
    wall = h.part(s.ring(rim), 0, 0.9)
    wall[0].append(s.ring(garden))
    arches = h.part(s.ring(rim), 3.4, 6.4)
    arches[0].append(s.ring(garden))
    p += [ranges, roof, wall, arches]
    for k in range(4):
        a, b, u, v = garden[k], garden[(k + 1) % 4], rim[k], rim[(k + 1) % 4]

        def at(t, q, r):
            return q[0] + (r[0] - q[0]) * t, q[1] + (r[1] - q[1]) * t

        for i in range(9):
            (x, y), (m, n) = at(i / 9, a, b), at(i / 9, u, v)
            x, y = (x + m) / 2, (y + n) / 2
            p.append(h.part(s.box(x - .17, x + .17, y - .17, y + .17), 0.9, 3.4))
        for i in range(3):
            for w, z0, z1 in ((.15, 6.8, 7.25), (.115, 7.25, 7.6), (.065, 7.6, 7.9)):
                t = (i + .5) / 3
                p.append(h.part(s.ring([at(t - w, a, b), at(t + w, a, b), at(t + w, u, v), at(t - w, u, v)]), z0, z1))
    outline = [(W, S), (E, S), (E, N), (17.7, -2.7), (12.8, -26.4), (10.0, -27.5), (6.0, -27.2), (-16.1, -11.2), (-12.0, -2.7)]
    # Its mark: the cloister's crossed arches on their columns.
    mark = ['###########',
            '##.###.####',
            '#...#...#..',
            '.#.#.#.#.#.',
            '..#...#...#',
            '.#.#.#.#.#.',
            '#...#...#..',
            '#...#...#..',
            '#...#...#..',
            '###########']
    # From the north-west, over the cloister towards the nave.
    return {'o': [s.ring(outline)], 'p': p, 'v': 165, 'g': mark}
