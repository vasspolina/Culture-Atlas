"""Taunusanlage 12, Frankfurt: the twin towers of Deutsche Bank (Walter Hanig, Heinz Scheid and Johannes Schmidt, 1984).

Plan: OpenStreetMap's two towers and the base they stand on. Heights: both towers 155 m, 40 and 38 storeys (Wikipedia); the
base 22 m, four storeys (OpenStreetMap, Wikipedia).
From photographs taken from the Main Tower (Commons, "Zwillingstuerme" and "Deutsche Bank Twin Towers"): the base's two
sloping bands of glass towards the park, the garden of rings on one arm and of crossing paths on the other, the bank's square
sign near the top of the north tower, the machinery on the roofs.
Estimated from those photographs: how steep the glass bands are, the gardens' lines, the size of the sign and of the machinery.
Drawn at one line for every five storeys. `along` is metres east of the point, `out` metres south of it.
"""

A = [(11.9, -17.5), (17.9, -8.4), (13.4, 12.2), (10.8, 13.9), (10.5, 15.0), (6.0, 18.0), (5.0, 17.8), (2.4, 19.6), (-25.5, 13.6),
     (-29.0, 8.2), (-32.1, 8.3), (-34.0, 5.5), (-31.5, -6.3), (-28.9, -8.0), (-15.7, -5.4), (-14.1, -6.1), (-8.4, -5.7), (-8.1, -6.9),
     (-10.7, -9.9), (-10.6, -10.9), (-6.0, -13.8), (-5.3, -13.6), (-3.3, -10.6), (-0.8, -9.2)]
B = [(19.6, 54.1), (13.7, 44.9), (18.1, 24.4), (20.8, 22.7), (21.1, 21.6), (25.6, 18.6), (26.7, 18.8), (29.3, 17.1), (57.0, 23.2),
     (62.9, 32.2), (61.2, 39.9), (46.4, 36.7), (40.3, 40.6), (39.7, 43.3), (42.4, 46.5), (42.3, 47.4), (37.7, 50.3), (36.8, 50.1),
     (34.9, 47.1), (35.0, 46.4), (32.3, 45.8)]


def draw(h):
    s = h.site(90, 50.113747, 8.667996)
    part = h.part
    def south(pts):
        return [(x, -y) for x, y in pts]
    def ring(pts):
        return s.ring(south(pts))
    p = []
    for tower in (A, B):
        cuts = [0, 22, 41, 60, 79, 98, 117, 136, 155]
        for a, b in zip(cuts, cuts[1:]):
            p.append(part(ring(tower), a, b))
    # The base towards the park: a wall, then two bands of glass leaning back, one above the other.
    arm = [(-11.6, -29.8), (-6.0, -54.9), (18.9, -49.6), (35.2, -24.3), (30.9, -3.3), (35.5, 4.4), (48.0, 4.2), (75.4, 8.8), (94.9, 39.2),
           (73.4, 53.1), (51.0, 48.1), (42, 30), (24, 12), (6, -2)]
    glass, steps = 11, [(0, 6), (3.6, 13.6), (4.2, 14.2), (7.8, 21.6)]
    line = [s.inset(south(arm), d) if d else south(arm) for d, z in steps]
    p.append(part(s.ring(line[0]), 0, 6))
    p.append(part(s.ring(line[1]), 6, 13.6))
    p.append(part(s.ring(line[3]), 13.6, 21.6))
    for i in range(glass - 1):
        p.append(s.slope((line[0][i], line[0][i + 1]), (line[1][i], line[1][i + 1]), 6, 13.6))
        p.append(s.slope((line[2][i], line[2][i + 1]), (line[3][i], line[3][i + 1]), 13.6, 21.6))
    p.append(part(ring([(7.6, 38.8), (-19.1, 56.1), (-44.1, 50.5), (-37.9, 21.1), (-34.4, 18.8), (-28, 4), (6, 4), (27, 4), (28, 26), (20, 42)]), 0, 21.6))
    # The gardens on it.
    for r in (3.0, 5.2, 7.4, 9.6):
        q = part(s.circle(11.5, 33.0, r, 32), 21.6, 22)
        q[0].append(s.circle(11.5, 33.0, r - 0.7, 32))
        p.append(q)
    def path(x0, y0, x1, y1):
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        dx, dy = (y1 - y0) / n * 0.25, -(x1 - x0) / n * 0.25
        return part(ring([(x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy)]), 21.6, 22)
    for line in ((54, 20, 75, 42), (61, 16, 81, 36), (54, 32, 67, 44), (71, 17, 55, 33), (77, 27, 58, 42)):
        p.append(path(*line))
    # The machinery on the roofs.
    for x, y, w, d, t in ((-20, 3, 9, 5, 3.2), (-6, 6, 7, 6, 2.4), (6, 2, 4, 7, 2.8), (30, 34, 7, 6, 2.4), (43, 28, 9, 5, 3.2), (26, 40, 4, 5, 2.8)):
        p.append(part(ring([(x, y), (x + w, y + w * 0.21), (x + w - d * 0.21, y + w * 0.21 + d), (x - d * 0.21, y + d)]), 155, 155 + t))
    # The sign: a square with a stroke through it.
    ux, uy, nx, ny = 0.548, 0.836, 0.836, -0.548
    def sign(a, b, low, high):
        return part(ring([(57.0 + ux * t + nx * d, 23.2 + uy * t + ny * d) for t, d in ((a, 0), (b, 0), (b, 0.6), (a, 0.6))]), low, high)
    lo, hi, l, r = 141, 148, 1.9, 8.9
    p += [sign(l, r, lo, lo + 1), sign(l, r, hi - 1, hi), sign(l, l + 1, lo + 1, hi - 1), sign(r - 1, r, lo + 1, hi - 1)]
    for i in range(6):
        p.append(sign(l + 2 + i * 0.4, l + 3.1 + i * 0.4, lo + 1.3 + i * 0.73, lo + 2.03 + i * 0.73))
    mark = ['.###..###..',
            '.###..###..',
            '.###..#.#..',
            '.###..###..',
            '.###..###..',
            '.###..###..',
            '.###..###..',
            '.###..###..',
            '.########..',
            '###########',
            '###########']
    whole = [(-11.6, -29.8), (-6.0, -54.9), (18.9, -49.6), (35.2, -24.3), (30.9, -3.3), (35.5, 4.4), (48.0, 4.2), (75.4, 8.8), (94.9, 39.2),
             (73.4, 53.1), (51.0, 48.1), (42.4, 46.5), (37.7, 50.3), (32.3, 45.8), (19.6, 54.1), (13.7, 44.9), (14.6, 40.5), (7.6, 38.8),
             (-19.1, 56.1), (-44.1, 50.5), (-37.9, 21.1), (-34.4, 18.8), (-32.1, 8.3), (-34.0, 5.5), (-31.5, -6.3), (-28.9, -8.0), (-15.7, -5.4),
             (-8.4, -5.7), (-10.6, -10.9), (-6.0, -13.8), (-0.2, -12.5)]
    return {'o': [ring(whole)], 'p': p, 'v': 318, 'g': mark}
