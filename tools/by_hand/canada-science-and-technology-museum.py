"""Canada Science and Technology Museum, Ottawa: a large plain hall of 1967, given a new white folded front in 2017 (dates
as the architects of the renewal, NORR, give them).

Plan: OpenStreetMap's outline, with the parts inside it read from an aerial photograph (Esri World Imagery). Photographs
on Wikimedia Commons and the page of the cladding maker, Elemex, show the front from the west and south-west: a white
wall 118 m long, highest at its north corner, dropping past the entrance and rising again to a leaning end on the south; a
deep porch whose ceiling slopes down with it; a low brown strip under the wall; and the low white pyramid of the
lobby roof. No height is published. The heights are estimated against the doors of the entrance: 14 m at the north
corner, 10 m at the lowest point, 11.5 m at the south end, 15.5 m for the point of the lobby roof. The hall behind (9.5 m)
and the raised gallery (11.5 m) are guesses held below the front. `e` runs east and `n` north of the middle of the building.
"""
import math


def draw(h):
    s = h.site(90, 45.4033, -75.6190)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    def slope(base, *c):
        """A part whose top is the plane through its first three corners, each (east, north, height)."""
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = c[:3]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        gx = ((z1 - z0) * (y2 - y0) - (z2 - z0) * (y1 - y0)) / d
        gy = ((x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0)) / d
        z = [z0 + gx * (x - x0) + gy * (y - y0) for x, y, *_ in c]
        return [[q(*[(p[0], p[1]) for p in c])], base, round(max(z), 2), round(max(z) - min(z), 2), 'skillion', round(math.degrees(math.atan2(-gx, -gy)) % 360, 1), 0]

    part = h.part
    N, M, S = (-79.6, 67.4), (-62.0, 26.0), (-31.6, -52.0)          # north corner, lowest point and south end of the front

    def wall(a, b, za, zb, t0, t1, base, thick=1.3):
        """A piece of the front between two of its points, its top sloping from za to zb over the whole length."""
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        w = (-u[1] * thick, u[0] * thick)                                    # inwards (east)
        at = lambda t, k: (a[0] + u[0] * L * t + w[0] * k, a[1] + u[1] * L * t + w[1] * k, za + (zb - za) * t)
        return slope(base, at(t0, 0), at(t1, 0), at(t1, 1), at(t0, 1))

    body = q((-46.0, 31.0), (-41.0, 34.0), (-52.0, 70.0), (-43.7, 75.3), (-2.5, 91.0), (2.1, 79.3), (46.5, 96.2), (85.6, -5.7), (63.8, -14.4), (61.0, -6.8), (-22.5, -38.0),
             (-33.0, -42.2), (-59.4, 24.0))
    p = [part(body, 0, 9.5)]
    p.append(part(q((-53.0, 68.0), (-4.6, 88.6), (7.6, 56.0), (-41.0, 36.5)), 9.5, 11.5))
    # The lobby behind the porch, and the white pyramid over it.
    p.append(part(q((-68.0, 62.0), (-52.0, 70.0), (-41.0, 34.0), (-59.4, 24.0), (-55.0, 31.0)), 0, 9.0))
    a, b, c, d, top = (*N, 14.0), (-53.0, 71.5, 11.5), (-42.5, 35.5, 11.5), (*M, 10.0), (-50.0, 48.0, 15.5)
    for x, y in ((a, b), (b, c), (c, d), (d, a)):
        p.append(slope(9.0, x, y, top))
    # The front, from the north corner: solid, then the porch with its sloping ceiling in steps, then low over the brown strip.
    p.append(wall(N, M, 14.0, 10.0, 0, .25, 0, 3.0))
    n = 8
    for i in range(n):
        p.append(wall(N, M, 14.0, 10.0, .25 + .66 * i / n, .25 + .66 * (i + 1) / n, round(9.2 - 4.4 * (i + .5) / n, 2), 2.0))
    p.append(wall(N, M, 14.0, 10.0, .91, 1, 4.6, 2.0))
    p.append(wall(M, S, 10.0, 11.5, 0, .62, 4.4, 2.4))
    p.append(wall(M, S, 10.0, 11.5, .62, .90, 0, 2.4))
    for i, t in enumerate((.925, .95, .975, 1.0)):                             # the leaning south end
        p.append(wall(M, S, 10.0, 11.5, t - .025, t, 2.6 * (i + 1) - 1.0, 1.4))
    # The return of the front along the north side.
    p.append(slope(0, (*N, 14.0), (-68.0, 70.0, 12.8), (-68.6, 67.6, 12.8), (-78.6, 65.2, 14.0)))
    p.append(slope(5.0, (-68.0, 70.0, 12.8), (-44.0, 75.2, 11.5), (-43.6, 73.0, 11.5), (-68.6, 67.6, 12.8)))
    # The loading bay on the south, and plant on the roof.
    p.append(part(q((-4.4, -33.6), (-0.6, -43.5), (27.9, -32.7), (24.2, -22.8)), 0, 5.0))
    p.append(part(q((-26.8, -39.7), (-24.4, -46.2), (-20.1, -44.7), (-22.5, -38.0)), 0, 4.0))
    p.append(part(q((40.6, 42.0), (46.4, 44.4), (47.4, 41.8), (41.6, 39.4)), 9.5, 12.5))
    p.append(part(q((52.0, 32.0), (58.0, 34.4), (60.4, 28.4), (54.4, 26.0)), 9.5, 11.5))
    outline = q((-79.9, 67.9), (-43.7, 75.3), (-2.5, 91.0), (2.1, 79.3), (46.5, 96.2), (85.6, -5.7), (63.8, -14.4), (61.0, -6.8), (24.2, -22.8), (27.9, -32.7), (-0.6, -43.5), (-4.4, -33.6),
                (-22.5, -38.0), (-20.1, -44.7), (-24.4, -46.2), (-26.8, -39.7), (-30.6, -41.6), (-29.8, -51.4), (-31.6, -52.0), (-62.0, 26.0))
    # The front from the west: the high corner, the porch under its falling line, the low strip.
    mark = ['#..........',
            '###..#.....',
            '#####.###..',
            '###########',
            '##.########',
            '##...######',
            '##.....####',
            '##.....#...',
            '##.....#...']
    return {'o': [outline], 'p': p, 'v': 80, 'g': mark}
