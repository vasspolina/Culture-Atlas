"""Dadong Arts Center, Fengshan, Kaohsiung (MAYU architects with de Architekten Cie., 2012): a concrete theatre, exhibition
hall, library and arts-education block round an open square, roofed between them by eleven white membrane funnels that
hang from a flat frame down to open rings.

Plan: OpenStreetMap has only rough shapes here, so everything is measured on the Esri picture of 14 February 2026 and moved
back for the lean of the roofs there (about 0.55 m west and 0.25 m north for each metre of height); good to about 2 m. No
height is published: the frame and the halls under it at 17 m are four storeys of the library, and the rings at 7 m are
scaled on the people beneath them; the raised part of the theatre (23 m) and the education block (12 m) are from their
shadows. The funnels' curve is drawn in steps. The covered walk to the station and the houses to the south are left out.
`along` runs east, `out` runs south.
"""
import math


def draw(h):
    s = h.site(90, 22.6246, 120.3634)
    p = []

    def true(pts, z):
        """From where the picture shows a point at height z to where it stands, as (along, out)."""
        return [(e + .55 * z, -(n - .25 * z)) for e, n in pts]

    def add(pts, base, top):
        p.append(h.part(s.ring(true(pts, top)), base, top))

    # The theatre and its raised middle, the education block, the library with its roof terrace, the exhibition hall.
    add([(-79, 39), (-7, 25.5), (-15.5, -17), (-88, -3)], 0, 17)
    add([(-69, 33), (-31, 26), (-25, 19), (-28, 0), (-33, -8), (-38, -9.5), (-77, -3)], 17, 23)
    add([(-90, -13), (-18, -27), (-21, -40), (-92, -29)], 0, 12)
    add([(-12, -28), (3, -30), (62, -64), (55, -82), (2, -54), (-14, -43)], 0, 13)
    add([(-12, -28), (3, -30), (31, -46), (24, -65), (2, -54), (-14, -43)], 13, 17)
    add([(41, -52), (62, -64), (55, -82), (33, -70)], 13, 17)
    add([(13, -6), (33, 33), (75, 10), (54, -29)], 0, 17)
    # The eleven funnels: the four corners of the frame, then the ring's middle and radius.
    cells = [((-79, 54), (-52.5, 48.5), (-54, 36), (-80, 39), -61, 43, 4),
             ((-52.5, 48.5), (-27, 43.5), (-29, 31), (-54, 36), -35.5, 37.5, 4),
             ((-27, 43.5), (-3, 39), (-5, 26), (-29, 31), -12.5, 33.5, 4),
             ((-3, 39), (34.5, 33), (21.5, 11), (-5, 26), 16.5, 25, 4.8),
             ((-5, 26), (21.5, 11), (13, -6), (-8.5, 6), 11, 6.5, 4.8),
             ((-8.5, 6), (13, -6), (3, -29), (-15, -25), 4.5, -15.5, 3.8),
             ((13, -6), (33, -18), (21, -40), (3, -29), 22, -26, 4),
             ((33, -18), (54, -29.5), (43, -51), (21, -40), 41.5, -37, 4),
             ((54, -29.5), (73, -40), (62, -63), (43, -51), 60.5, -47.5, 4.2),
             ((65, -11), (84, -19), (73, -40), (54, -29.5), 73.5, -27, 4.4),
             ((75, 9), (95, -1), (84, -19), (65, -11), 84.5, -7.5, 4.4)]
    n = 5
    for *q, e, m, r in cells:
        q = true(q, 17)
        c = true([(e, m)], 7)[0]
        rim = [(q[i][0] + (q[(i + 1) % 4][0] - q[i][0]) * k / n, q[i][1] + (q[(i + 1) % 4][1] - q[i][1]) * k / n) for i in range(4) for k in range(n)]
        mid = (sum(x for x, _ in q) / 4, sum(y for _, y in q) / 4)
        ring = []
        for x, y in rim:
            t = math.atan2(y - mid[1], x - mid[0])
            ring.append((c[0] + r * math.cos(t), c[1] + r * math.sin(t)))
        # Each step is hollow down to the next one, so the funnel is open from above as well.
        for f, g, base, top in ((1, .62, 16.2, 17), (.62, .36, 14, 16.2), (.36, .17, 11, 14), (.17, .02, 7, 11)):
            line = [[(a + (d - a) * k, b + (e2 - b) * k) for (a, b), (d, e2) in zip(ring, rim)] for k in (f, g)]
            x = h.part(s.ring(line[0]), base, top)
            x[0].append(s.ring(line[1]))
            p.append(x)
    # The slim posts along the open edges of the frame.
    for e, m in ((-79, 54), (-52.5, 48.5), (-27, 43.5), (-3, 39), (15, 36), (34, 33), (95, -1), (84, -19), (73, -40), (62, -63)):
        a, o = true([(e, m)], 17)[0]
        p.append(h.part(s.box(a - .3, a + .3, o - .3, o + .3), 0, 16.2))
    mark = ['###########',
            '.###...###.',
            '..#.....#..',
            '..#.....#..',
            '..#.....#..',
            '..#.....#..',
            '...........',
            '###########']
    o = [true([(-79, 54), (34.5, 33), (75, 9), (95, -1), (62, -63), (55, -82), (2, -54), (-14, -43), (-15.5, -17), (-88, -3)], 17),
         true([(-90, -13), (-18, -27), (-21, -40), (-92, -29)], 12)]
    return {'o': [s.ring(x) for x in o], 'p': p, 'v': 300, 'g': mark}
