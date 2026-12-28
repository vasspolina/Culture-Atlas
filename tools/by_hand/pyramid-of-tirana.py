"""Pyramid of Tirana (opened 1988 as the Enver Hoxha museum; reworked by MVRDV, reopened 2023): fourteen sloping concrete wings round a round roof
terrace. Six of them come down to the forecourt as stairs, with a glazed slope between the middle two; the eight at the sides and back end in high walls.

Published: levels on MVRDV's sections (roof 19.2 m, end walls 13.9, 14.1 and 17.3 m, roof boxes' floors), roof terrace 20.2 m and highest box 24.5 m
above the forecourt. Plan from a photograph taken straight down (designboom), scaled on ground lines of the aerial and corrected for height; both halves
agree to about a metre and are drawn alike. The satellite picture leans about 9 m at the top, so the centre was solved from the ground lines.
Estimated: the end wall of the second side wing (16 m), the level of the glazing between the wings (about 1.3 m below them). The steps are drawn as slopes.
Left out: the coloured boxes that stand free in the park, railings, the low outer steps at the two ends.

`along` runs south with the front (bearing 169.7), `out` west, towards the forecourt; (0, 0) is the middle of the roof terrace.
"""
import math

B = 169.7


def draw(h):
    s = h.site(B, 41.323059, 19.821506)
    p = []

    def plane(ring, low, high, a, o, base=0):
        """A block whose roof falls towards (a, o), from `high` to `low`."""
        q = h.part(s.ring(ring), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def mix(u, v, t):
        return (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t)

    def near(c, m):
        """The inner end of a wing's edge, on the rim of the terrace; the edges draw together there."""
        t, tm = math.atan2(c[1], c[0]), math.atan2(m[1], m[0])
        t = tm + (t - tm) * .75
        return (4.6 * math.cos(t), 4.6 * math.sin(t))

    # each wing: its two outer corners, front to back on the right-hand side, and the top of its end wall
    wings = [((18, 35.5), (24.5, 30), 0), ((30.2, 30.3), (36, 24.1), 0), ((44.2, 22.5), (47.6, 13.3), 0), ((41.8, 2.4), (41.3, -8.3), 13.9),
             ((35.3, -11.1), (30.3, -18.7), 16), ((26.2, -20.5), (18.1, -27.6), 17.3), ((10.6, -32.2), (1.3, -32.2), 14.1)]
    for m in (1, -1):
        def f(c):
            return (c[0] * m, c[1])

        edges = []
        for c, d, z in wings:
            mid = mix(c, d, .5)
            ic, id_ = near(c, mid), near(d, mid)
            edges.append((c, d, ic, id_, z))
            n = (c[1] - d[1], d[0] - c[0])
            if n[0] * mid[0] + n[1] * mid[1] < 0:
                n = (-n[0], -n[1])
            if z:     # the last 5 m are level, up to the end wall
                e, g = mix(c, ic, 5 / math.dist(c, ic)), mix(d, id_, 5 / math.dist(d, id_))
                p.append(h.part(s.ring([f(x) for x in (e, c, d, g)]), 0, z))
                plane([f(x) for x in (ic, e, g, id_)], z, 19.4, *f(n))
            else:
                plane([f(x) for x in (ic, c, d, id_)], 0, 19.4, *f(n))
        # glazing between neighbours, set lower than both and ending short of them
        for (_, d, _, i, z), (c, _, j, _, y), t, low in zip(edges, edges[1:], (.93, .93, .72, .86, .9, .9), (0, 0, 4, 11.5, 13, 13)):
            u, v = mix(i, d, t), mix(j, c, t)
            q = mix(u, v, .5)
            plane([f(x) for x in (i, u, v, j)], low, 18.1, *f(q))
        # the cheek between the front glazing and the first stair
        c, ic = edges[0][0], edges[0][2]
        plane([f(x) for x in (ic, c, (11, 28.6), (2.4, 4.6))], 0, 18.7, 0, 1)
    plane([(-1, -4.4), (-1.3, -30), (1.3, -30), (1, -4.4)], 13, 18.1, 0, -1)
    plane([(-2.4, 4.6), (-11, 28.6), (11, 28.6), (2.4, 4.6)], 4.2, 18.1, 0, 1)
    # the roof terrace
    p.append(h.part(s.circle(0, 0, 5.2), 0, 20.2))
    # the four boxes on the back wings
    p.append(h.part(s.ring([(1.7, -36.4), (9.6, -35.6), (8.8, -28.2), (1, -29)]), 14.1, 18.3))
    p.append(h.part(s.ring([(23.2, -27.1), (28.3, -22.6), (22.8, -16.6), (17.9, -21.4)]), 17.3, 22))
    p.append(h.part(s.ring([(-27.8, -23), (-22, -27.1), (-17.6, -20.9), (-23.4, -16.7)]), 17.3, 22))
    p.append(h.part(s.ring([(-16.4, -22.1), (-10.4, -23.1), (-9.5, -17.2), (-15.4, -16.2)]), 17.3, 24.5))
    r = [x for c, d, _ in wings for x in (c, d)]
    o = [(-a, b) for a, b in reversed(r)] + [(-11, 28.6), (11, 28.6)]
    return {'o': [s.ring(r + o[:-2] + o[-2:])], 'p': p, 'v': 95,
            'g': ['.....#.....',
                  '....###....',
                  '...#.#.#...',
                  '..##.#.##..',
                  '..#.###.#..',
                  '.##.###.##.',
                  '.#.##.##.#.',
                  '##.##.##.##']}
