"""Nakamura Keith Haring Collection, in the woods at Kobuchizawa, Hokuto, by Atsushi Kitagawara: white and grey concrete walls
round a walled court, a tall painted hall with a sagging roof, a roof terrace, and the newer exhibition wing with its black
lantern and pierced light tower. The gallery Spa and Hotel Key Forest are separate.

Plan and section: the architect's drawings as printed in the magazine Shinkenchiku, December 2015 (structuredenvironment.jp),
with written dimensions; they fix the scale. They are laid on the aerial picture of Japan's mapping agency, which shows the
2007 building at the same size (Esri's picture of the finished museum lies about 3 m from it, so the place is good to 2 or 3 m).
Heights read from the dimensioned section: wing 5.4 m, its parapet 6.6, lantern roof 7.7 and rim 9.5, light tower 11.5; to
scale from its drawn elevation: the painted hall 12 m at the north corner falling to 8.4 at the west, lobby 4.5, the long
walls falling to 3.7, the boxes on the terrace 5.4, stores 2.1. The folded court front is captioned
4.4 to 7.7 m.
Estimated from photographs: how far the painted roof sags, cafe 2.9, terrace 3.1 and platform 3.7, the court's leaning wall
3 to 5 m, drawn upright. Zero is the court and entrance; the ground drops about 4 m to the south-west, so the foot of
the walls there is below the drawing. The black cone at that corner stands on its point down there and would show only as a
stump, so it is left out.
`along` runs north-east (35.5 degrees), from the terrace to the court; `out` runs south-east, to the entrance.
"""
import math


def draw(h):
    s = h.site(35.5, 35.88756, 138.31863)
    K = .0752                                              # metres to one pixel of the printed plan
    P = lambda x, y: ((522 - x) * K, (320 - y) * K)        # a point of the printed plan in the drawing's frame
    R = lambda *q: s.ring([P(*a) for a in q])
    B = lambda x0, x1, y0, y1: R((x0, y0), (x1, y0), (x1, y1), (x0, y1))
    def wall(a, b, t):
        """A wall t pixels thick from a to b."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** .5
        u, v = -dy / d * t / 2, dx / d * t / 2
        return R((a[0] + u, a[1] + v), (b[0] + u, b[1] + v), (b[0] - u, b[1] - v), (a[0] - u, a[1] - v))
    def tilted(pts, base, top):
        """A piece with corners pts on the plan whose flat top tilts to pass through the heights `top` at its first three corners."""
        q = [P(*a) for a in pts]
        (a0, o0), (a1, o1), (a2, o2) = q[:3]
        z0, z1, z2 = top
        d = (a1 - a0) * (o2 - o0) - (a2 - a0) * (o1 - o0)
        ga = ((z1 - z0) * (o2 - o0) - (z2 - z0) * (o1 - o0)) / d
        go = ((a1 - a0) * (z2 - z0) - (a2 - a0) * (z1 - z0)) / d
        z = [z0 + ga * (a - a0) + go * (o - o0) for a, o in q]
        r = h.part(s.ring(q), base, round(max(z), 3), round(max(z) - min(z), 3), 'skillion')
        east, north = -ga * s.u[0] - go * s.v[0], -ga * s.u[1] - go * s.v[1]
        r[5] = round(math.degrees(math.atan2(east, north)) % 360, 1)                     # the bearing it falls towards
        return r
    def falling(a, b, t, za, zb, base=0):
        """A wall t pixels thick from a to b, its top going evenly from za to zb."""
        if za == zb:
            return h.part(wall(a, b, t), base, za)
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** .5
        u, v = -dy / d * t / 2, dx / d * t / 2
        return tilted([(a[0] + u, a[1] + v), (b[0] + u, b[1] + v), (b[0] - u, b[1] - v), (a[0] - u, a[1] - v)], base, (za, zb, zb))
    p = []

    # The house of 2007: lobby, painted hall and the curved hall under the terrace.
    lobby = R((468, 440), (473, 293), (483, 188), (487, 133), (800, 151), (800, 440))
    p.append(h.part(lobby, 0, 4.45))
    hall = R((800, 151), (933, 160), (990, 162), (992, 168), (970, 207), (952, 413), (944, 430), (930, 438), (800, 440))
    p.append(h.part(hall, 0, 3.1))
    p.append(h.part(B(806, 905, 160, 345), 3.1, 3.7))                                   # platform on the terrace
    for a, b in ((800, 153), (988, 164)), ((989, 166), (968, 208)), ((968, 208), (951, 412)):
        p.append(h.part(wall(a, b, 4), 3.1, 4))                                          # its parapet
    for x0, x1, y0, y1 in (888, 936, 196, 248), (808, 846, 186, 240):
        p.append(h.part(B(x0, x1, y0, y1), 3.1, 5.4))

    # The painted hall: straight from north-east to south-west, hanging between its two long sides.
    p.append(h.part(B(620, 800, 175, 405), 3, 4.5))
    N = 8                                                                                # strips, each one flat slope; both long sides sag alike, so they meet
    y = [175 + 230 * j / N for j in range(N + 1)]
    sag = [2.5 * (1 - (2 * j / N - 1) ** 2) for j in range(N + 1)]
    for j in range(N):
        k = j + 1
        p.append(tilted([(620, y[j]), (620, y[k]), (800, y[k]), (800, y[j])], 4.5, (12 - sag[j], 12 - sag[k], 8.4 - sag[k])))

    # Plant room in its walled yard.
    p.append(h.part(B(565, 745, 442, 525), 0, 3))
    p.append(falling((468, 546), (800, 546), 8, 3.3, 1))

    # The wing of 2015.
    wing = R((115, 430), (150, 424), (210, 420), (290, 416), (450, 409), (468, 440), (468, 558), (115, 558))
    p.append(h.part(wing, 0, 5.36))
    p.append(h.part(B(115, 468, 552, 558), 5.36, 6.62))
    p.append(h.part(B(462, 468, 440, 552), 5.36, 6.62))
    p.append(h.part(B(115, 121, 430, 552), 5.36, 6.62))
    top = lambda x: 7.5 - 2.1 * (x - 115) / 335                                          # the court front falls towards the cafe
    for a, b in ((115, 433), (200, 424)), ((200, 424), (290, 419)), ((290, 419), (370, 416)), ((370, 416), (450, 412)):
        p.append(falling(a, b, 6, top(a[0]), top(b[0]), 5.36))
    for q in [(118, 428), (142, 411), (165, 423)], [(180, 422), (206, 408), (232, 419)], [(255, 417), (292, 406), (350, 412)]:
        p.append(tilted(q, 0, [top(a[0]) for a in q]))                                   # its folds
    # The black lantern, wider at its rim.
    p.append(h.part(B(210, 322, 440, 550), 5.36, 7.69))
    for k in range(2):
        g = 4 + 6 * k
        x0, x1, y0, y1 = 210 - g, 322 + g, 440 - g, 550 + g
        for q in B(x0, x1, y0, y0 + 4), B(x0, x1, y1 - 4, y1), B(x0, x0 + 4, y0 + 4, y1 - 4), B(x1 - 4, x1, y0 + 4, y1 - 4):
            p.append(h.part(q, 7.69 + .9 * k, 7.69 + .9 * (k + 1)))
    p.append(h.part(B(246, 292, 472, 518), 7.69, 9.1))
    # The pierced light tower, narrowing upwards.
    for k in range(5):
        p.append(h.part(B(109 - 1.5 * k, 146 - 5 * k, 500, 542), 6.62 + .976 * k if k else 0, 6.62 + .976 * (k + 1)))

    # Cafe, and the wall round the court.
    p.append(h.part(R((412, 240), (472, 246), (468, 410), (412, 412)), 0, 2.7))
    p.append(h.part(R((388, 222), (473, 236), (468, 410), (388, 413)), 2.7, 2.95))
    for a, b, za, zb in ((474, 229), (370, 211), 2.95, 3), ((370, 211), (266, 132), 3, 3.6), ((266, 132), (79, 68), 3.6, 4.2), \
                        ((79, 68), (113, 314), 4.2, 4.3), ((113, 314), (67, 481), 4.3, 5), ((67, 481), (76, 529), 5, 5), ((76, 529), (114, 562), 5, 5):
        p.append(falling(a, b, 5, za, zb))

    # Stores, mostly below the level of the court.
    p.append(h.part(R((801, 440), (855, 440), (855, 480), (1020, 480), (1026, 558), (801, 558)), 0, 2.1))

    o = [R((115, 562), (76, 529), (67, 481), (113, 314), (79, 68), (266, 132), (370, 211), (474, 229), (483, 188), (487, 133),
           (960, 161), (992, 168), (970, 207), (952, 413), (930, 438), (855, 440), (855, 480), (1020, 480), (1026, 558), (468, 558))]
    mark = ['#######....',
            '#########..',
            '#######.#..',
            '######...#.',
            '######...#.',
            '######..##.',
            '.........##']
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
