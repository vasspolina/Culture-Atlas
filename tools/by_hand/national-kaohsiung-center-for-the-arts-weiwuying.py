"""National Kaohsiung Center for the Arts, Weiwuying (Mecanoo, opened 2018): one white roof, 225 x 160 m, that swells over
the opera house, the concert hall and the playhouse, comes down to the ground on the park side round an open-air theatre and
dips once more on the street side; under it an open plaza stands on a glazed ground storey, between the rounded walls of
the halls.

Plan: OpenStreetMap's rectangle, 223.5 x 157.7 m; the halls, the open-air theatre and the dip from the architects' plan
(ArchDaily), the three square openings from the Esri picture of 14 February 2026. DETAIL gives the size and a highest point
of 38 m, which the sections show is counted from the basement; over the street the sections and the shadows give about 30 m
for the opera's crest, 27 and 26.5 for the other two and 16 for the roof's edge, good to about 2 m. The swelling is drawn in
steps of 2 m from those crests, so the slopes between them are estimates.
`along` runs 109.7 degrees, down the long side; `out` runs to its right, towards the park.
"""
import math

A, O = 111.7, 78.8                      # half the length, half the depth
CA, RA, RO = -21, 44, 46                # the open-air theatre: middle, half its width, its depth
DA = 73                                 # the dip on the street side
CRESTS = ((-2, -27, 14, 34, 27), (75, 18, 11, 30, 30), (-75, -10, 10.5, 28, 32))   # along, out, rise, half-widths


def rise(a, o):
    """Height of the roof over its edge."""
    d = min(A - abs(a), O - abs(o))
    k = math.hypot((a - CA) / RA, (o - O) / RO)
    d = min(d, (k - 1) * 45, math.hypot(a - DA, o + O) - 16)
    if d <= 0:
        return 0
    e = min(1, d / 30)
    e = e * (2 - e)
    s = sum((r * math.exp(-(((a - x) / w) ** 2 + ((o - y) / t) ** 2) / 1.6)) ** 2 for x, y, r, w, t in CRESTS)
    return math.sqrt(s) * e


def contour(x, y, z, n=40):
    """The line at height z round (x, y): the last point along each ray that is still as high."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 0
        while rise(x + (r + 1) * math.cos(t), y + (r + 1) * math.sin(t)) >= z:
            r += 1
        pts.append((x + r * math.cos(t), y + r * math.sin(t)))
    return pts


def inside(q, pts):
    c = False
    for (a, b), (d, e) in zip(pts, pts[1:] + pts[:1]):
        if (b > q[1]) != (e > q[1]) and q[0] < (d - a) * (q[1] - b) / (e - b) + a:
            c = not c
    return c


def draw(h):
    s = h.site(109.7, 22.622917, 120.342393)
    p = []
    openings = [(-62, -52, -51, -41), (35, 48, -62, -52), (78, 96, -25, -11)]

    def add(pts, base, top):
        q = h.part(s.ring(pts), base, top)
        for a0, a1, o0, o1 in openings:
            c = [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
            if base >= 9 and all(inside(x, pts) for x in c):
                q[0].append(s.ring(c))
        p.append(q)

    def half(c, edge, ra, ro, sign, n=16):
        """Half an oval standing on an edge, from its left end to its right (sign -1: reaching in from the park side)."""
        return [(c - ra * math.cos(math.pi * i / n), edge + sign * ro * math.sin(math.pi * i / n)) for i in range(n + 1)]

    # The glazed ground storey, and the halls' rounded walls on the plaza over it.
    add([(-A, -O), (A, -O), (A, O), (-A, O)], 0, 4)
    for a, o, ra, ro in ((-2, -21, 38, 46), (75, 27, 31, 36), (-77, -1, 28, 36), (77, -46, 26, 22), (-79, -61, 19, 15), (-86, 55, 17, 13)):
        t = [2 * math.pi * i / 28 for i in range(28)]
        add([(a + ra * math.copysign(abs(math.cos(x)) ** .85, math.cos(x)), o + ro * math.copysign(abs(math.sin(x)) ** .85, math.sin(x))) for x in t], 4, 9.6)
    # The roof's edge, a storey deep, cut back in steps where it comes down to the ground on either long side.
    for base, top, w, d in ((9.5, 11.7, 8, 5), (11.7, 13.9, 16, 9), (13.9, 16, 25, 14)):
        bay = half(CA, O, RA, RO, -1)
        bay = [(a + math.copysign(w * max(0, 1 - (O - o) / 32) ** 2, a - CA) if abs(a - CA) > 1 else a, o) for a, o in bay]
        dip = half(DA, -O, w * .75, d, 1)
        add([(-A, -O)] + dip + [(A, -O), (A, O)] + bay[::-1] + [(-A, O)], base, top)
    add(half(DA, -O, 12, 9, 1), 4, 9.5)
    # The swelling of the roof: two broad steps, then each crest on its own.
    for z in (2, 4):
        add(contour(0, -18, z, 72), 14 + z, 16 + z)
    for x, y, r, w, t in CRESTS:
        z = 6
        while z < r - 1:
            add(contour(x, y, z), 14 + z, 16 + z)
            z += 2
        add(contour(x, y, r - .7), 14 + z, 16 + r)
    # The open-air theatre, its seats rising from the park's edge to the roof.
    add(half(CA, O, RA, RO, -1), 4, 4.8)
    bowl = half(CA, O, RA, RO, -1, 60)
    for i in range(1, 7):
        d = 6 * i
        back = [(a, o) for a, o in bowl if O - o > d * math.sqrt(max(0, 1 - ((a - CA) / 62) ** 2))]
        front = [back[-1][0] + (back[0][0] - back[-1][0]) * k / 14 for k in range(1, 14)]
        add(back + [(a, O - d * math.sqrt(1 - ((a - CA) / 62) ** 2)) for a in front], 3.2 + 1.6 * i, 4.8 + 1.6 * i)
    mark = ['....###....',
            '..#######..',
            '###########',
            '###########',
            '##.......##',
            '.#.#####.#.',
            '.#.#####.#.',
            '###########']
    return {'o': [s.box(-A, A, -O, O)], 'p': p, 'v': 330, 'g': mark}
