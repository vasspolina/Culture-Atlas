"""Museo dell'Opera del Duomo di Orvieto (MODO), beside the cathedral: Palazzo Soliano (begun 1297 for Boniface VIII, restored 1887-98 by Paolo Zampi)
with its battlements, its loggia of three arches and its outside stair, and the Papal Palaces behind: of Urban IV on the square, with three arches, of
Nicholas IV and of Martin IV with the tower called the chapel, and the wall of the open loggia. The national archaeological museum has the ground floor
of the Papal Palaces. The bishop's palace between the two groups, the cathedral, and the museum's other site at Sant'Agostino are left out.

Measured: the plan, from OpenStreetMap (ways 88522242, 88522223, 253363044) and four dated Esri aerials (2020 to 2026), corrected for their lean.
Worked out: Palazzo Soliano's heights, from the cameras of two photographs (battlements 25.5 and 27.5 m) and the shadow of 7 October 2025 (27 m), so
26.5 m here, terrace 9.6 m; the front of Urban IV 15 m, from photographs and the aerials' lean, within 1.5 m. No open height data was reachable.
Estimated: heights of the palaces behind, from small photographs of their north and east sides, measured from the square (the garden there is lower);
the stair to the Papal Palaces; the loggia's closed south end.

`along` runs east-north-east by the cathedral's flank (bearing 62), `out` south-south-east.
"""
import math


def draw(h):
    B = 62
    s = h.site(B, 42.71675, 12.1138)
    r, b, part = s.ring, s.box, h.part

    def face(*pts, base=None):
        """One roof plane from its corners (along, out, height); with a base, the solid under it down to there."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), round(lo if base is None else base, 2), round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    # Palazzo Soliano: the hall, a parapet on three sides, merlons, and the gabled roof inside them
    W, E, N, S = -23.4, 17.3, 17.3, 35.6
    c, k, m, M = 24.0, 25.2, 26.5, (N + S) / 2
    p = [part(b(W, E, N, S), 0, c), part(b(W, E, N, N + .8), c, k), part(b(W, E, S - .8, S), c, k), part(b(W, W + .8, N + .8, S - .8), c, k),
         face((W + .3, N + .8, 24.8), (E, N + .8, 24.8), (E, M, 28.3), (W + .3, M, 28.3), base=c),
         face((W + .3, M, 28.3), (E, M, 28.3), (E, S - .8, 24.8), (W + .3, S - .8, 24.8), base=c)]
    n, w = 14, 1.6
    for i in range(n):
        x = W + (E - W - w) * i / (n - 1)
        p += [part(b(x, x + w, N, N + .8), k, m), part(b(x, x + w, S - .8, S), k, m)]
    for i in range(1, 6):
        y = N + (S - N - w) * i / 6
        p.append(part(b(W, W + .8, y, y + w), k, m))
    # loggia under the terrace: piers and three arches to the square
    L, l0, l1, t = -31.0, 11.8, 35.2, 9.6
    p += [part(b(L, W, l0, l1), 8.3, t), part(b(L, W, l0, l0 + 1.2), 0, 8.3), part(b(L, W, l1 - 1.0, l1), 0, 8.3)]
    O = [l0, 13.9, 17.3, 19.2, 25.5, 27.3, 32.9, l1]
    for i in range(0, 8, 2):
        p.append(part(b(L, L + 1.4, O[i], O[i + 1]), 0, 8.3))
    for i in (1, 3, 5):
        u, v = O[i], O[i + 1]
        d = (v - u) / 2
        for g, lo in ((.16, 6.4), (.5, 7.6)):
            p += [part(b(L, L + 1.4, u, u + g * d), lo, 8.3), part(b(L, L + 1.4, v - g * d, v), lo, 8.3)]
    # the stair down along the north wall, over a large and a small arch
    a0, a1, a2, a3, a4, a5 = W, -22.0, -16.8, -16.1, -10.3, -5.0
    z = lambda a: round(t * (a5 - a) / (a5 - a1), 2)
    p += [part(b(a0, a1, l0, N), 6.4, t), face((a1, l0, t), (a2, l0, z(a2)), (a2, N, z(a2)), (a1, N, t), base=6.0),
          face((a2, l0, z(a2)), (a3, l0, z(a3)), (a3, N, z(a3)), (a2, N, z(a2)), base=0),
          face((a3, l0, z(a3)), (a4, l0, z(a4)), (a4, N, z(a4)), (a3, N, z(a3)), base=2.6),
          face((a4, l0, z(a4)), (a5, l0, 0.05), (a5, N, 0.05), (a4, N, z(a4)), base=0)]

    # palace of Urban IV: four piers and three arches on the front, a gabled roof
    def u4(a, o):
        return a + (o + 4.3) * .08, o
    U, V, un, us, e, rd = 37.8, 53.3, -4.3, 17.0, 15.0, 17.6
    q = lambda x0, x1, o0, o1: r([u4(x0, o0), u4(x1, o0), u4(x1, o1), u4(x0, o1)])
    p += [part(q(U + 1.2, V, un, us), 0, e), part(q(U, U + 1.2, un, us), 6.0, e)]
    bay = (us - un - 1.6) / 3
    for i in range(4):
        y = un + bay * i
        p.append(part(q(U - .5, U + 1.2, y, y + 1.6), 0, e - .3))
    for i in range(3):
        y, y1 = un + bay * i + 1.6, un + bay * (i + 1)
        for g, lo in ((.5, 3.6), (1.4, 4.9)):
            p += [part(q(U, U + 1.2, y, y + g), lo, 6.0), part(q(U, U + 1.2, y1 - g, y1), lo, 6.0)]
    A = lambda x, o, zz: u4(x, o) + (zz,)
    x = (U + V) / 2
    p += [face(A(U - .8, un - .4, e), A(U - .8, us + .4, e), A(x, us + .4, rd), A(x, un - .4, rd)),
          face(A(x, un - .4, rd), A(x, us + .4, rd), A(V + .5, us + .4, e), A(V + .5, un - .4, e))]
    # stair up to the first floor along its north wall
    p += [part(b(30.5 + 2.6 * i, 46.2, -8.6, un), .9 * i, .9 * (i + 1)) for i in range(6)]
    # palaces of Nicholas IV (west, reaching north) and Martin IV (east), under one large roof with a step in its east slope
    a, d, f, g, n0, n1, s0 = 46.8, 57.8, 62.8, 69.3, -33.5, -24.0, -6.5
    p += [part(b(a, d, n0, s0), 0, 12.6), part(b(49.5, 59.0, s0, -2.5), 0, 12.6), part(b(d, g, n1, s0), 0, 11.6),
          face((a, n0, 12.6), (a, n1, 12.6), (52.3, n1, 14.5), (52.3, n0, 14.5)), face((52.3, n0, 14.5), (52.3, n1, 14.5), (d, n1, 12.6), (d, n0, 12.6)),
          face((a, n1, 12.6), (a, s0, 12.6), (d, s0, 16.4), (d, n1, 16.4)),
          face((49.5, s0, 13.5), (49.5, -2.5, 13.5), (d, -2.5, 16.4), (d, s0, 16.4), base=12.6),
          face((d, n1, 16.4), (d, s0, 16.4), (f, s0, 14.7), (f, n1, 14.7), base=11.6),
          face((f, n1, 13.8), (f, s0 - .6, 13.8), (g, s0 - 2, 11.6), (g, n1, 11.6))]
    # the open loggia north of Martin IV: an outer wall with two arches, and its return
    p += [part(b(d, g, n0, n0 + 1.5), 0, 5.6), part(b(d, g, n0, n0 + 1.5), 9.4, 10.6), part(b(g - 1.6, g, n0 + 1.5, n1), 0, 10.6)]
    p += [part(b(x0, x1, n0, n0 + 1.5), 5.6, 9.4) for x0, x1 in ((d, 58.7), (62.8, 64.2), (68.3, g))]
    # the tower called the chapel, and the low block beside it
    p += [part(b(63.3, 76.0, -5.5, 4.8), 0, 15.8), face((63.3, -5.5, 15.8), (76.0, -5.5, 15.8), (76.0, 4.8, 16.8), (63.3, 4.8, 16.8)),
          part(b(57.5, 63.3, -2.5, 5.4), 0, 9.0)]
    mark = ['.....#.....',
            '#.#.###.#.#',
            '###########',
            '#####.#####',
            '###########',
            '##.#####.##',
            '##.#####.##',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#']
    sol = [(L, l0), (a5, l0), (a5, N), (E, N), (E, S), (W, S), (W, l1), (L, l1)]
    pap = [(a, n0), (g, n0), (g, -5.5), (76.0, -5.5), (76.0, 4.8), (63.3, 5.4), (54.4, 5.4), u4(V, us), u4(U, us), u4(U, un), (a, un)]
    # From the square, the cathedral's steps on the left.
    return {'o': [r(sol), r(pap)], 'p': p, 'v': 100, 'g': mark}
