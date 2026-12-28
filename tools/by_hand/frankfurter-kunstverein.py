"""Frankfurter Kunstverein, Markt 44, Frankfurt am Main: the Steinernes Haus, a stone patrician house of the 1460s with battlements, corner
turrets and a steep slate roof, burnt out in 1944 and rebuilt, and the plain stone-clad wing joined to its east side after the war, which
holds the entrance; the art society moved in in 1962 (hmdb.org, e-flux.com; the wing's date is given as the 1950s or about 1960).

Measured: plans, ridge and flat roof, Hesse's open LoD2 building model as served by basemap.de; heights, Hesse's open lidar: ridge 25 m, wing 12.5 m. OpenStreetMap's
outlines agree with it to about 0.3 m.
From the lidar, within about 0.5 m: foot of the battlements 13.5 m, their top 16, turrets 20.
Seen: the south front with the wing (artmap.com), the entrance side from the east and the south side (fkv.de, Frankfurt's tourist board),
the roofs on dated aerials. The west and north sides were seen only from above.
Estimated: width of the turrets. The battlements are drawn as a plain parapet; dormers, tracery and lamps are left out. A cafe uses the
ground-floor arcade. The small flat-roofed link to the houses in the west is left out: nothing says whose it is.

`along` runs east with the south front (bearing 66), `out` runs south to the open square.
"""
import math


def draw(h):
    B = 66
    s = h.site(B, 50.1107, 8.6828)
    r, part = s.ring, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = round(min(p[2] for p in pts), 2), round(max(p[2] for p in pts), 2)
        q = part(r([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    C, T, R, E = 13.5, 16.0, 25.0, 14.6       # foot and top of the battlements, ridge, eaves behind them
    house = [(-5.7, 2.3), (10.6, 2.7), (10.1, -1.4), (10.3, -13.7), (10.5, -17.7), (-5.2, -17.1)]
    outer = [(-6.1, 2.7), (11.0, 3.1), (10.7, -1.4), (10.9, -13.7), (11.0, -18.1), (-5.6, -17.5)]
    inner = [(-5.3, 1.9), (10.1, 2.3), (9.7, -1.4), (9.9, -13.7), (10.0, -17.3), (-4.8, -16.7)]
    p = [part(r(house), 0, C)]
    p += [part(r([outer[i], outer[(i + 1) % 6], inner[(i + 1) % 6], inner[i]]), C, T) for i in range(6)]
    p.append(part(r(inner), C, E))
    # the steep roof, hipped at both ends
    a, d, c, q = (-5.0, 1.6), (9.8, 2.0), (9.7, -17.0), (-4.5, -16.4)
    n, m = (2.3, -0.5, R), (2.5, -14.8, R)
    e = lambda x: x + (E,)
    p += [face(e(a), e(d), n), face(e(d), e(c), m, n), face(e(c), e(q), m), face(e(q), e(a), n, m)]
    # the turrets on the front corners
    p += [part(s.circle(-5.3, 1.9, 1.3, 8), C - 1.0, 19.6), part(s.circle(10.1, 2.2, 1.5, 8), C - 1.0, 20.1)]
    # the post-war wing
    wing = [(10.1, -1.4), (24.2, 0.5), (25.4, -11.5), (26.3, -20.3), (19.1, -20.4), (18.3, -12.6), (17.5, -12.7), (16.7, -13.9),
            (12.2, -14.7), (10.3, -13.7)]
    p.append(part(r(wing), 0, 12.5))
    mark = ['...#.......',
            '..###......',
            '#.###.#....',
            '#######....',
            '#######....',
            '#.#.#.#####',
            '#######...#',
            '#.#.#.##.##',
            '#######...#',
            '#.#.#.##.##',
            '#.#.#.##.##']
    o = r(house[:2] + wing[:-1] + [(10.3, -13.7), (10.5, -17.7), (-5.2, -17.1)])
    # From the open square in the south-east: the battlemented front, the wing on the right.
    return {'o': [o], 'p': p, 'v': 310, 'g': mark}
