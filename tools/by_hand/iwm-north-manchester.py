"""Imperial War Museum North, Trafford (Daniel Libeskind, 2002): three pieces of a broken globe, for earth, air and water.

Measured: the outlines of the earth and water pieces are OpenStreetMap's, checked against the Environment Agency's 1 m
lidar surface model, which gives every height (ground 24 m above datum). The earth piece's roof fits part of a ball to
within 0.3 m: h = 20.96 - 0.00219 r^2, with r from a point 30 m west and 21 m south of the pin; it is drawn as steps cut
along that curve. The air piece is placed from the lidar, not from OpenStreetMap, whose outline of it was traced from a
leaning image and lies about 7 m too far west; its top rises from 32 m to 54 m. Shapes are from photographs on Wikimedia
Commons (from the north-west across the canal, from the quay, from the east) and a satellite view. Estimated: how far the
dark walls under the shells are set back, and where each shell's lower edge hangs. `x` is metres east, `y` metres north
of the pin.
"""
import math


def clip(poly, cx, cy, r, n=72):
    """The part of an outline inside a circle."""
    for i in range(n):
        t0, t1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        tm = (t0 + t1) / 2
        nx, ny, lim = math.cos(tm), math.sin(tm), r * math.cos((t1 - t0) / 2)
        out = []
        for j in range(len(poly)):
            a, b = poly[j], poly[(j + 1) % len(poly)]
            da, db = (a[0] - cx) * nx + (a[1] - cy) * ny - lim, (b[0] - cx) * nx + (b[1] - cy) * ny - lim
            if da <= 0:
                out.append(a)
            if da * db < 0:
                f = da / (da - db)
                out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        poly = out
        if len(poly) < 3:
            return None
    return poly


def draw(h):
    s = h.site(90, 53.4697, -2.29889)
    part = h.part

    def ring(pts):
        return s.ring([(x, -y) for x, y in pts])
    p = []
    earth = [(26.8, -68.8), (49.2, -3.3), (18.4, -5.6), (25.5, 18.3), (12.0, 29.1), (-4.2, 42.1), (-24.1, 57.1), (-51.3, 41.8),
             (-34.8, 18.7), (-20.7, -3.5), (13.4, -51.6)]
    # The dark walls the shell rests on, set back from its edge.
    inner = [(25.0, -60.0), (42.0, -7.0), (20.0, -9.0), (20.0, 17.0), (9.0, 25.0), (-6.5, 37.5), (-23.5, 51.0), (-44.5, 39.5),
             (-30.5, 19.5), (-17.0, -2.0), (14.0, -46.0)]
    p.append(part(ring(inner), 0, 4.5))
    # The earth piece: the great shell over the galleries, stepped along its measured curve.
    cx, cy = -29.7, -21.2
    z, step = 4.5, 0.9
    level = 7.2
    while level < 20.9:
        r = math.sqrt((20.96 - (level - step / 2)) / 0.00219)
        poly = clip(earth, cx, cy, r)
        if poly:
            p.append(part(ring(poly), z, round(level, 1)))
        z, level = round(level, 1), level + step
    # The water piece, on the canal side: one tilted slab, high at the south-west corner, low at the north-east.
    water = [(25.5, 18.3), (18.4, -5.6), (61.7, -2.2), (56.6, 16.0), (26.1, 20.2)]
    p.append([[ring(water)], 1.0, 21.5, 14.0, 'skillion', 41, 0])
    # The air piece: the tower, a thin curved blade that climbs from its north end to its south end.
    outer = [(-32.0, -4.5), (-35.0, 1.0), (-34.5, 8.0), (-31.0, 15.0), (-26.0, 21.5), (-20.0, 27.5), (-14.0, 32.0), (-7.5, 35.5)]
    inside = [(-27.5, -4.0), (-25.5, 1.0), (-23.0, 6.0), (-20.0, 11.0), (-16.5, 15.5), (-12.5, 19.5), (-9.5, 22.0), (-6.5, 24.5)]
    tops = [54.0, 51.0, 47.0, 43.5, 40.5, 37.0, 33.5]
    for i, top in enumerate(tops):
        for k in range(2):      # two steps in each length
            def mid(q, f):
                return (q[i][0] + (q[i + 1][0] - q[i][0]) * f, q[i][1] + (q[i + 1][1] - q[i][1]) * f)
            f0, f1 = k / 2, (k + 1) / 2
            nxt = tops[i + 1] if i + 1 < len(tops) else top - 3
            p.append(part(ring([mid(outer, f0), mid(outer, f1), mid(inside, f1), mid(inside, f0)]), 0, round(top + (nxt - top) * f0, 1)))
    outline = [(26.8, -68.8), (49.2, -3.3), (61.7, -2.2), (56.6, 16.0), (26.1, 20.2), (12.0, 29.1), (-4.2, 42.1), (-24.1, 57.1),
               (-51.3, 41.8), (-36, 20.4), (-35.0, 1.0), (-32, -4.5), (-20.7, -3.5), (13.4, -51.6)]
    # Its mark: the blade of the tower over the curved shell, with the tilted piece to its left, as from the canal.
    mark = ['.......#...',
            '......##...',
            '.....###...',
            '....####...',
            '....####...',
            '.#..####...',
            '###.#####..',
            '###########',
            '.##########']
    # Seen from across the canal: the camera looks south-south-east.
    return {'o': [ring(outline)], 'p': p, 'v': 165, 'g': mark}
