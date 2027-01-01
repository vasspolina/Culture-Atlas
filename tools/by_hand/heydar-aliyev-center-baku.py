"""Heydar Aliyev Center, 1 Heydar Aliyev Avenue, Baku (Zaha Hadid Architects, Zaha Hadid and Patrik Schumacher;
built 2007 to 2012).

One white skin in folds, drawn as a surface cut into level slices 3 m thick. The plan is OpenStreetMap's (relation
19380164), which fits the satellite picture. The heights along and across the building are read from the architects' own
drawings (south-west and south-east elevations, sections A-A, D-D and E-E, published on ArchDaily and in the
Architectural Review), scaled by their scale bar and by the peak, marked and published as 74.1 m:
- the peak at the north corner, 74 m, falling in a hollow curve to about 30 m along the glazed north-east wall and to
  about 18 m along the north-west side;
- the long back of the library and museum, about 29 m, sloping down to the plaza in the south;
- the second crest, about 42 m, over the glazed arch of the conference wing in the south-west (the glass drawn upright), with a saddle of about
  18 m between the two;
- the low tube, about 20 m, at the west corner, and the trough beside it, where the skin comes down to the ground.
Photographs agree: from the south, south-west and north-east, and drone pictures from the west, east and above.
Estimated: how the surface runs between those lines. Not drawn: the folds at the south-east end, and the overhang of
the skin there and over the entrance (slices cannot hang over in the page's own way of drawing a skin).
The pin (and the Wikipedia coordinate) lies on the plaza south of the building's middle.
`x` runs south-east along the glazed wall from the north corner, `y` runs south-west from it, both in metres.
"""
import math

STEP, GRID = 3.0, 2.0


def curve(pts):
    """A smooth line through (place, height) points that does not overshoot them (monotone cubic)."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(len(xs) - 1)]
    m = [d[0]] + [0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(d, d[1:])] + [d[-1]]

    def f(x):
        if x <= xs[0]:
            return ys[0]
        if x >= xs[-1]:
            return ys[-1]
        i = max(j for j in range(len(xs) - 1) if xs[j] <= x)
        w = xs[i + 1] - xs[i]
        t = (x - xs[i]) / w
        return ((2 * t**3 - 3 * t * t + 1) * ys[i] + (t**3 - 2 * t * t + t) * w * m[i]
                + (3 * t * t - 2 * t**3) * ys[i + 1] + (t**3 - t * t) * w * m[i + 1])
    return f


# The long back: its height from the glazed wall to the plaza, and how that falls off towards both ends.
back = curve([(0, 24), (12, 28), (25, 29.5), (45, 28), (66, 24), (88, 18.5), (110, 12.5), (132, 5), (147, 1.6), (152, 0)])
ends = curve([(-5, 0.8), (4, 1), (76, 1), (111, 0.97), (133, 0.88), (144, 0.74), (150, 0.55), (154, 0.3)])
# What the peak adds to it, along the north-west side and along the glazed wall.
peak = curve([(0, 50), (10, 45.6), (23, 33), (34, 21.5), (45, 13), (56, 7.5), (66, 5), (88, 1.5), (100, 0)])
thin = curve([(0, 0.78), (2.6, 0.93), (6.5, 1), (13.5, 0.68), (24, 0.34), (35, 0.135), (48, 0.035), (60, 0)])
# The south-west wing: the crest over the arch, the trough, the tube at the west corner; all change with y.
crest = curve([(90, 17), (96, 17.5), (110, 24), (125, 32), (139, 38.5), (152, 42.4), (158, 41), (163, 37.5), (166.5, 34), (168.5, 4), (181, 2)])
crest_x = curve([(90, 46), (96, 48), (125, 57), (152, 66), (181, 65)])
trough = curve([(90, 17), (130, 18), (143, 15), (155, 9), (165, 4), (173, 0)])
tube = curve([(90, 18), (130, 18), (160, 20), (172, 19.5), (176, 15), (180, 6)])


def height(x, y):
    h = back(y) * ends(x) + peak(y) * thin(x)
    if y > 90 and x < 77:
        c = crest_x(y)
        if x < c:
            w = curve([(-5, tube(y) * 0.72), (0, tube(y) * 0.92), (6, tube(y)), (13, (tube(y) * 0.8 + trough(y) * 0.2)),
                       (33, trough(y)), (c, crest(y))])(x)
        else:
            w = crest(y) * (1 - 0.5 * ((x - c) / 10) ** 2)
        h = max(h, w)
    return h


def inside(p, ring):
    """How far p lies inside the ring, in metres; negative outside."""
    best, hit = 1e9, False
    for i in range(len(ring)):
        (a, b), (c, d) = ring[i - 1], ring[i]
        t = max(0, min(1, ((p[0] - a) * (c - a) + (p[1] - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2)))
        best = min(best, math.hypot(p[0] - a - t * (c - a), p[1] - b - t * (d - b)))
        if (b > p[1]) != (d > p[1]) and p[0] < a + (p[1] - b) / (d - b) * (c - a):
            hit = not hit
    return best if hit else -best


def thinned(pts, tol):
    """The same line with fewer corners (Douglas-Peucker)."""
    if len(pts) < 3:
        return pts
    (a, b), (c, d) = pts[0], pts[-1]
    n = math.hypot(c - a, d - b)
    off = [abs((c - a) * (q - b) - (d - b) * (p - a)) / n if n > 1e-9 else math.hypot(p - a, q - b) for p, q in pts]
    i = max(range(len(pts)), key=off.__getitem__)
    return [pts[0], pts[-1]] if off[i] < tol else thinned(pts[:i + 1], tol)[:-1] + thinned(pts[i:], tol)


def level(field, nx, ny, x0, y0):
    """The closed lines where the field is zero (marching squares), as lists of (x, y)."""
    links = {}
    for i in range(nx - 1):
        for j in range(ny - 1):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            v = [field[a][b] for a, b in c]
            cut = {}
            for k in range(4):
                p, q, r, s = c[k], c[(k + 1) % 4], v[k], v[(k + 1) % 4]
                if (r > 0) != (s > 0):
                    t = r / (r - s)
                    cut[k] = ((min(p, q), max(p, q)), (x0 + GRID * (p[0] + t * (q[0] - p[0])), y0 + GRID * (p[1] + t * (q[1] - p[1]))), r > 0)
            outs, ins = [k for k in cut if cut[k][2]], [k for k in cut if not cut[k][2]]
            for k in outs:                          # leaves the inside on this edge; comes back on the next one round
                n = min(ins, key=lambda m: (m - k) % 4)
                links[cut[k][0]] = (cut[n][0], cut[k][1])
    loops = []
    while links:
        start = at = next(iter(links))
        loop = []
        while at in links:
            at, p = links.pop(at)
            loop.append(p)
        far = max(range(len(loop)), key=lambda i: math.dist(loop[i], loop[0]))
        loop = thinned(loop[:far + 1], 0.35)[:-1] + thinned(loop[far:] + loop[:1], 0.35)[:-1]
        if len(loop) > 2:
            loops.append(loop)
    return loops


def area(r):
    return sum(r[i - 1][0] * r[i][1] - r[i][0] * r[i - 1][1] for i in range(len(r))) / 2


def draw(h):
    s = h.site(90, 40.395, 49.867)
    b = math.radians(130.5)
    ux, uy = (math.sin(b), math.cos(b)), (math.cos(b), -math.sin(b))      # x and y as (east, north)

    def ring(pts):
        return s.ring([(54.3 + x * ux[0] + y * uy[0], -(216.9 + x * ux[1] + y * uy[1])) for x, y in pts])

    # OpenStreetMap's outline, and the court where the skin opens to the ground.
    foot = [(1.1, 179.1), (29.1, 175.1), (34.6, 174.0), (39.3, 174.2), (43.4, 175.1), (47.9, 176.2), (53.1, 178.1),
            (58.2, 179.8), (62.4, 180.2), (66.0, 179.5), (69.2, 178.0), (72.0, 175.6), (74.0, 172.4), (75.3, 168.4),
            (75.5, 162.9), (75.0, 157.3), (72.5, 147.6), (57.2, 103.0), (82.7, 104.1), (87.6, 105.0), (92.0, 107.1),
            (96.2, 110.5), (98.5, 116.8), (98.3, 124.6), (96.9, 133.6), (95.1, 142.3), (95.0, 145.7), (95.6, 148.5),
            (97.6, 151.2), (128.6, 92.5), (149.5, 51.6), (152.5, 42.7), (153.7, 36.6), (152.5, 31.1), (148.2, 24.8),
            (143.0, 20.0), (116.5, 7.5), (110.6, 5.6), (105.2, 4.0), (101.7, 3.3), (68.4, 2.0), (0.0, 0.0), (-0.2, 7.9),
            (-0.8, 24.2), (-1.5, 41.9), (-2.0, 67.4), (-4.7, 173.5), (-4.6, 175.0), (-1.6, 178.8)]
    court = [(23.9, 107.0), (25.0, 102.7), (26.4, 102.2), (36.7, 102.9), (36.4, 129.3), (35.1, 131.2), (32.3, 130.7)]

    x0, y0, nx, ny = -9, -5, 84, 96
    spot = [[(x0 + GRID * i, y0 + GRID * j) for j in range(ny)] for i in range(nx)]
    room = [[min(inside(p, foot), -inside(p, court)) for p in row] for row in spot]
    tall = [[height(*p) for p in row] for row in spot]
    p = [[[ring(foot), ring(court)], 0, 1.5, 0, '', None, 0]]
    z = 1.5
    while z < 74:
        top = min(z + STEP, 74.1)
        mid = (z + top) / 2
        loops = level([[min(r, (t - mid) * 0.8) for r, t in zip(a, c)] for a, c in zip(room, tall)], nx, ny, x0, y0)
        big = max((area(r) for r in loops), key=abs, default=0)
        for r in loops:
            if area(r) * big > 0 and abs(area(r)) > 12:
                holes = [q for q in loops if area(q) * big < 0 and abs(area(q)) > 12 and inside(q[0], r) > 0]
                p.append([[ring(r)] + [ring(q) for q in holes], round(z, 1), round(top, 1), 0, '', None, 0])
        z = top

    # Its mark, as seen from the plaza: the peak, the wave falling from the glazed arch, the long back.
    mark = ['#..........',
            '##.........',
            '##.........',
            '###..##....',
            '###.####...',
            '#######.#..',
            '######..###',
            '#####...###',
            '#.###...###',
            '#.###...#.#']
    # Seen from the plaza to the south-west, as in the architects' elevation: the arch in front, the peak behind it.
    return {'o': [ring(foot), ring(court)], 'p': p, 'v': 32, 'g': mark}
