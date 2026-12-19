"""Kunsthaus Graz, Lendkai 1 (Peter Cook and Colin Fournier, Spacelab, 2001-2003), with the Eisernes Haus (Josef Benedict
Withalm, 1848) that it takes in on the corner of Südtiroler Platz.

Sources: the museum's architecture sheet (EN_KH_Architecture.pdf: building about 23 m high, the bubble's span about
60 m, the Needle a viewing platform about 40 m long and 4 m wide, 16 nozzles); German Wikipedia (15 nozzles lean about
45 degrees to the north, the sixteenth looks east towards the Clock Tower; the BIX skin is on the east side, facing the
Mur); OpenStreetMap (relation 19757674: outline way 86174340, the blob and Needle as way 385927810, the Eisernes Haus as
way 1445223695, the glass-roofed link as way 136197828), which fits Esri's aerial picture to a metre or so; and
photographs on Wikimedia Commons: "Graz Kunsthaus vom Schlossberg.jpg" and "Kunsthaus Graz, Eisernes Haus, Mur 2012.jpg"
(the east side from the Schlossberg), "Graz Eisernes Haus Kunsthaus-4480.jpg" (the corner of Südtiroler Platz and
Lendkai) and "Kunsthaus Graz Westseite.jpg" (the blob over its glazed ground floor).
The plan of the blob, the Needle, the Eisernes Haus and the nozzles' places are from the outline and the aerial picture.
Estimated from the photographs: the glazed ground floor about 5 m high and set back under the blob; the belly at about
5 m, the widest girth at 10 to 13 m, the shell's top at about 20 m and the nozzles' mouths at about 22.6 m (inside the
published 23 m); the Eisernes Haus 12.5 m to its cornice (three storeys; OpenStreetMap says 10 m) with a glazed roof
pavilion; the Needle from 14.5 m to 18.5 m, resting on the Eisernes Haus and running north along the blob's east flank.
The blob is a stack of slices, each the footprint drawn in by an amount that follows the shell's curve.
`along` runs north and `out` runs east, from the pin, which stands on the blob's east half.
"""
import math

# The blob's widest girth, from the OpenStreetMap way, in metres east and north of the pin; on the east side under the
# Needle the shell's edge is taken as a straight line at about 9.5 m east.
BLOB = [(8.7, -15.4), (7.1, -17.7), (6.1, -19.6), (4.6, -20.8), (1.8, -21.4), (-0.9, -21.3), (-2.5, -20.6), (-3.7, -19.5),
        (-4.4, -18.0), (-4.7, -15.0), (-5.0, -12.4), (-4.6, -10.0), (-5.4, -8.0), (-7.2, -6.4), (-8.6, -5.5), (-9.4, -4.9),
        (-11.2, -2.9), (-12.8, -1.9), (-14.1, -0.6), (-14.7, 0.1), (-15.5, 2.2), (-16.1, 5.2), (-16.1, 7.7), (-16.5, 9.8),
        (-17.5, 11.3), (-19.1, 12.1), (-22.0, 12.8), (-25.4, 13.9), (-31.0, 17.4), (-32.4, 19.5), (-32.9, 21.5),
        (-32.8, 23.6), (-32.4, 25.8), (-31.5, 28.0), (-30.3, 30.0), (-27.4, 32.3), (-25.1, 33.4), (-21.6, 34.6),
        (-17.5, 35.3), (-13.2, 35.9), (-7.1, 36.2), (-2.5, 36.2), (3.7, 35.8), (6.6, 34.9), (7.5, 34.2), (8.8, 33.5),
        (10.4, 31.5), (10.9, 29.5), (10.3, 25.7), (10.0, 19.1), (10.0, 8.7), (9.9, 0.0), (9.7, -8.0), (9.4, -12.5)]
# The Needle, from the same way: a long strip with rounded ends, over the Eisernes Haus and along Lendkai.
NEEDLE = [(10.2, 8.7), (11.3, 9.4), (12.3, 9.4), (13.5, 8.9), (14.2, 8.1), (14.5, 7.0), (13.4, -24.5), (13.3, -26.4),
          (13.1, -28.2), (12.5, -29.4), (11.5, -30.1), (10.3, -30.2), (9.5, -29.9), (8.6, -29.2), (8.2, -28.2),
          (8.2, -26.7), (8.3, -23.4), (8.7, -15.4), (9.4, -12.5), (9.7, -8.0), (9.9, 0.0), (10.0, 8.7)]
EISERNES = [(-24.1, -25.4), (-10.1, -24.5), (-10.0, -26.4), (8.2, -26.7), (13.3, -26.4), (16.0, -26.3), (17.0, -35.7),
            (-1.3, -36.2), (-4.9, -36.2), (-23.2, -36.5), (-24.0, -26.6)]
LINK = [(-9.0, -20.9), (-10.1, -20.9), (-10.1, -24.5), (-10.0, -26.4), (-2.2, -26.5), (8.2, -26.7), (8.3, -23.4),
        (8.7, -15.4), (7.1, -17.7), (6.1, -19.6), (4.6, -20.8), (1.8, -21.4), (-0.9, -21.3), (-2.5, -20.6)]
OUTLINE = [(8.7, -15.4), (7.1, -17.7), (6.1, -19.6), (4.6, -20.8), (1.8, -21.4), (-0.9, -21.3), (-2.5, -20.6), (-3.7, -19.5),
           (-4.4, -18.0), (-4.7, -15.0), (-5.0, -12.4), (-4.6, -10.0), (-5.4, -8.0), (-7.2, -6.4), (-8.6, -5.5),
           (-9.4, -4.9), (-11.2, -2.9), (-12.8, -1.9), (-14.1, -0.6), (-14.7, 0.1), (-15.5, 2.2), (-16.1, 5.2),
           (-16.1, 7.7), (-16.5, 9.8), (-17.5, 11.3), (-19.1, 12.1), (-22.0, 12.8), (-25.4, 13.9), (-31.0, 17.4),
           (-32.4, 19.5), (-32.9, 21.5), (-32.8, 23.6), (-32.4, 25.8), (-31.5, 28.0), (-30.3, 30.0), (-27.4, 32.3),
           (-25.1, 33.4), (-21.6, 34.6), (-17.5, 35.3), (-13.2, 35.9), (-7.1, 36.2), (-2.5, 36.2), (3.7, 35.8),
           (6.6, 34.9), (7.5, 34.2), (8.8, 33.5), (10.4, 31.5), (10.9, 29.5), (10.3, 25.7), (10.0, 19.1), (10.2, 8.7),
           (11.3, 9.4), (12.3, 9.4), (13.5, 8.9), (14.2, 8.1), (14.5, 7.0), (13.4, -24.5), (13.3, -26.4), (16.0, -26.3),
           (17.0, -35.7), (-1.3, -36.2), (-4.9, -36.2), (-23.2, -36.5), (-24.0, -26.6), (-24.1, -25.4), (-10.1, -24.5),
           (-10.0, -26.4), (-2.2, -26.5), (8.2, -26.7), (8.3, -23.4)]
# The sixteen nozzles where they stand out of the roof in the aerial picture (east, north).
NOZZLES = [(-21.9, 27.6), (-12.7, 31.3), (-3.3, 30.3), (3.0, 32.0), (4.6, 26.0), (-13.4, 23.5), (-3.6, 22.2), (4.5, 17.8),
           (-12.4, 15.1), (-4.4, 13.0), (4.2, 9.0), (-14.4, 5.9), (-5.3, 4.6), (3.5, 0.5), (-5.6, -3.9), (4.0, -7.6)]


def _seg_dist(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / (ax * ax + ay * ay or 1)))
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * ay)


def _inside(p, pts):
    c = False
    for i in range(len(pts)):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < x0 + (p[1] - y0) * (x1 - x0) / (y1 - y0):
            c = not c
    return c


def _field(pts, cell=0.5, pad=2.0):
    """Signed distance to the ring on a grid: positive inside."""
    x0, y0 = min(x for x, _ in pts) - pad, min(y for _, y in pts) - pad
    nx = int((max(x for x, _ in pts) + pad - x0) / cell) + 1
    ny = int((max(y for _, y in pts) + pad - y0) / cell) + 1
    n = len(pts)
    f = [[0.0] * ny for _ in range(nx)]
    for i in range(nx):
        for j in range(ny):
            q = (x0 + i * cell, y0 + j * cell)
            d = min(_seg_dist(q, pts[k - 1], pts[k]) for k in range(n))
            f[i][j] = d if _inside(q, pts) else -d
    return f, x0, y0, cell


def _inset(fld, d):
    """The ring drawn in by d metres: the longest contour of the distance field at d, by marching squares."""
    f, x0, y0, cell = fld
    nx, ny = len(f), len(f[0])
    def pos(e):
        k, i, j = e
        a, b = (i, j), ((i + 1, j) if k == 'h' else (i, j + 1))
        fa, fb = f[a[0]][a[1]] - d, f[b[0]][b[1]] - d
        t = fa / (fa - fb)
        return (x0 + (a[0] + t * (b[0] - a[0])) * cell, y0 + (a[1] + t * (b[1] - a[1])) * cell)
    link = {}
    for i in range(nx - 1):
        for j in range(ny - 1):
            v = [f[i][j] >= d, f[i + 1][j] >= d, f[i + 1][j + 1] >= d, f[i][j + 1] >= d]
            edges = [('h', i, j), ('v', i + 1, j), ('h', i, j + 1), ('v', i, j)]
            cut = [e for k, e in enumerate(edges) if v[k] != v[(k + 1) % 4]]
            if len(cut) == 2:
                pairs = [cut]
            elif len(cut) == 4:
                centre = (f[i][j] + f[i + 1][j] + f[i + 1][j + 1] + f[i][j + 1]) / 4 >= d
                pairs = [[cut[0], cut[1]], [cut[2], cut[3]]] if centre != v[1] else [[cut[0], cut[3]], [cut[1], cut[2]]]
            else:
                continue
            for a, b in pairs:
                link.setdefault(a, []).append(b)
                link.setdefault(b, []).append(a)
    seen, best = set(), []
    for e0 in link:
        if e0 in seen:
            continue
        loop, prev, e = [], None, e0
        while e not in seen:
            seen.add(e)
            loop.append(e)
            nxt = [x for x in link[e] if x != prev and x not in seen]
            if not nxt:
                break
            prev, e = e, nxt[0]
        if len(loop) > len(best):
            best = loop
    return [pos(e) for e in best][::max(1, len(best) // 64)]


def draw(h):
    s = h.site(0)                      # along = north, out = east
    part = h.part

    def ring(en):
        return s.ring([(n, e) for e, n in en])

    def circ(e, n, r):
        return s.circle(n, e, r, 16)

    fld = _field(BLOB)
    p = []
    # The glazed ground floor, set back under the blob, and its foyer out under the Needle towards Lendkai.
    p.append(part(ring(_inset(fld, 2.8)), 0, 5.0))
    p.append(part(s.box(-24.5, 8.0, 6.0, 12.8), 0, 5.0))
    # The blob: slices of the footprint, drawn in at the belly and at the top as the shell curves.
    for d, z0, z1 in ((4.5, 5.0, 6.0), (2.6, 6.0, 7.0), (1.3, 7.0, 8.3), (0.4, 8.3, 10.0), (0.0, 10.0, 13.0),
                      (0.5, 13.0, 15.0), (1.4, 15.0, 16.5), (2.6, 16.5, 17.8), (4.2, 17.8, 18.9), (6.5, 18.9, 19.7),
                      (9.5, 19.7, 20.3), (12.5, 20.3, 20.7)):
        p.append(part(ring(_inset(fld, d)), z0, z1))
    # The nozzles: short tubes that lean north, their mouths at about 22.6 m.
    for e, n in NOZZLES:
        p.append(part(circ(e, n, 1.35), 16.0, 20.4))
        p.append(part(circ(e, n + 0.9, 1.2), 20.4, 22.6))
    # The Eisernes Haus: three storeys of cast iron on the corner, a glass pavilion on its roof at the west end.
    p.append(part(ring(EISERNES), 0, 12.5))
    p.append(part(s.box(-35.0, -27.5, -22.0, -6.0), 12.5, 15.0))
    # The glass-roofed link between the Eisernes Haus and the blob.
    p.append(part(ring(LINK), 0, 8.0))
    # The Needle: the long glazed platform on the Eisernes Haus, along the blob's east flank.
    p.append(part(ring(NEEDLE), 14.5, 18.5))
    o = ring(OUTLINE)
    mark = ['....#.#.#..',
            '...#######.',
            '###########',
            '...########',
            '##.########',
            '##..######.',
            '##...####..',
            '##.........',
            '###########']
    # Seen as from the Schlossberg across the Mur: the camera looks west-south-west at the BIX skin and the Needle.
    return {'o': [o], 'p': p, 'v': 255, 'g': mark}
