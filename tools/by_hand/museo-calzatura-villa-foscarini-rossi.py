"""Museo della Calzatura, Villa Foscarini Rossi, Via Doge Pisani 2, Stra: the main house of the villa, on the road along the Brenta. A block of three
storeys with a pedimented porch of four columns over a solid ground floor on the road, a flat pediment on the garden side, and a low terrace at each end,
the right one over an open carriage arch.

Measured: the plan, from the Veneto region's building outlines (1:5,000), which fit its 2024 and 2021 aerials; ridges and pediments from the same aerials.
Scaled from a photograph taken square to the road front (zerodelta.net), by the mapped 41.7 m between the outer ends: eaves 11.5, terraces 6.1 to the top
of their parapets, porch floor 5.3, pediment 13.6, arch 4.4. No surveyed height is open for Stra.
Estimated: the ridge (14.2), the thickness of piers and columns, the terraces' floor.
Left out: the eight obelisk-shaped chimneys and the statues, railings, balustrades, and the separate guest house (foresteria) in the garden, used for events.

Frame: `along` runs south-east with the road front (bearing 131.3), `out` south-west to the road.
"""


def draw(h):
    s = h.site(131.3, 45.40915, 12.00674)
    b, part = s.box, h.part
    E, M = 11.5, 14.2
    ps = [
        part(b(-13.6, 15.9, -3, 8.5), 0, E),
        part(b(-14.4, 16.5, -3.6, 9.1), E, M, M - E, 'hipped'),
        part(b(-3, 5.2, 8.5, 12.2), 0, 5.4),                                # porch: ground floor, columns, entablature, pediment
        part(b(-3, 5.2, 8.5, 12.2), 10.4, E - .2),
        [[b(-3.5, 5.7, 3, 12.6)], E - .2, 13.6, 2.3, 'gabled', None, 0],
        [[b(-3.2, 5, -3.5, 2.4)], E, 13.4, 1.9, 'gabled', None, 0],         # garden pediment
        part(b(-20, -13.6, -3, 8.6), 0, 5.4),                               # left terrace, its arch blind
        part(b(15.9, 17.4, -3, 8.2), 0, 5.4), part(b(20.2, 21.7, -3, 8.2), 0, 5.4), part(b(17.4, 20.2, -3, 8.2), 4.2, 5.4),   # right one
    ]
    # the slopes of both pediments fall along the front, so their ridges run square to it
    for i in (4, 5):
        ps[i][5] = 131.3
    for a in (-2.6, -.2, 2.4, 4.8):
        ps.append(part(s.circle(a, 11.7, .36, 12), 5.4, 10.4))
    for a0, a1, o1 in ((-20, -13.6, 8.6), (15.9, 21.7, 8.2)):               # parapets of the terraces
        ps += [part(b(a0, a1, o1 - .4, o1), 5.4, 6.1), part(b(a0, a1, -3, -2.6), 5.4, 6.1)]
    ps += [part(b(-20, -19.6, -2.6, 8.2), 5.4, 6.1), part(b(21.3, 21.7, -2.6, 7.8), 5.4, 6.1)]
    o = [s.ring([(-20, -3), (21.7, -3), (21.7, 8.2), (15.9, 8.2), (15.9, 8.5), (5.2, 8.5), (5.2, 12.2), (-3, 12.2), (-3, 8.5), (-20, 8.6)])]
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '###.#.#.###',
            '###########',
            '#.#######.#',
            '#.####.##.#']
    return {'o': o, 'p': ps, 'v': 20, 'g': mark}
