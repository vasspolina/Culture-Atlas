"""Museo Archeologico Nazionale, Palazzo Vitelleschi, Tarquinia: the cardinal's palace of the 1430s on Piazza Cavour. A stone front in two halves,
the left under a low hipped roof with a band of windows, the right higher, with a heavy bracketed cornice; behind it a court walled off from the
street, with two storeys of pointed arches on two sides; a long hall wing running back along the lane; and an old square tower at the back.

Measured: outline of the front, court and hall wing, OpenStreetMap (way 1086026803). The rest of the plan and nearly all heights come from the old
survey drawings of the palace (plan of the top floor, section through the court, side elevation, kept by the Lombardy photo archive, records
4t060-02664 and 4t060-02669, seen as small copies), scaled on the 30.2 m front: right within about 0.7 m. Court wing eaves 19.0 m, front cornice
22.8 m, hall ridge 23.8 m, terrace over the north arcade 15.3 m.
Worked out from photographs: the tower (about 29.5 m, within 3 m) and the roofs of the block round it.
Estimated: the low north end of the hall wing, the depth of the entrance arch, thickness of columns and slabs. The windows' tracery is left out.

`along` runs with the front (bearing 69.6), `out` to the piazza. The street is drawn level; in truth it rises to the east.
"""
import math


def draw(h):
    B = 69.6
    s = h.site(B, 42.253839, 11.755729)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), round(lo, 2), round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    F, S = 22.6, 13.4                    # the front; the court side of the front block
    G1, G2, E = 7.4, 15.3, 19.0          # floors of the galleries, eaves over the court
    p = []
    # front, left half: over the entrance arch, with its hipped roof
    p += [part(b(-15.8, -3.2, 19.0, F), 0, E), part(b(-15.8, -3.2, S, 19.0), 6.2, E),
          part(b(-15.8, -12.4, S, 19.0), 0, 6.2), part(b(-5.6, -3.2, S, 19.0), 0, 6.2)]
    w, e, n, f, m = -16.5, -3.2, S - .6, F + .7, 18.0
    p += [face((w, f, E), (e, f, E), (e, m, 21.7), (-11.0, m, 21.7)), face((w, n, E), (e, n, E), (e, m, 21.7), (-11.0, m, 21.7)),
          face((w, f, E), (w, n, E), (-11.0, m, 21.7))]
    # front, right half: stair and hall behind the high front with its cornice
    p += [part(b(-3.2, 14.7, 21.4, F), 0, 22.8), part(b(-3.3, 14.7, F, F + .5), 21.3, 22.8), part(b(14.2, 14.9, 14.2, F + .5), 21.3, 22.8),
          part(b(-3.2, 1.5, S, 21.4), 0, 20.2)]
    # the doorway and its pediment
    q = part(b(-6.0, -2.4, F, F + .6), 6.2, 7.9, 1.7, 'gabled')
    q[6] = 1
    p += [part(b(-6.0, -5.2, F, F + .5), 0, 6.2), part(b(-3.2, -2.4, F, F + .5), 0, 6.2), q]
    # hall wing along the lane, bent once, and its roof
    N = [(.8, -12.3), (-5.6, -28.0), (4.1, -29.8), (5.1, -28.7), (14.0, -2.6)]
    p += [part(r([(1.5, S), (1.5, 21.4), (14.7, 21.4), (14.0, -2.6), (.8, -12.3)]), 0, 20.9), part(r(N), 0, 20.9)]
    R, R0, R1 = 23.8, (7.8, -5.0), (-.6, -29.0)
    p += [face((1.5, 21.4, 20.9), (7.9, 21.4, R), (*R0, R), (.9, -7.5, 20.9)), face((14.6, 21.4, 20.9), (7.9, 21.4, R), (*R0, R), (14.0, -2.6, 20.9)),
          face((.9, -7.5, 20.9), (*R0, R), (*R1, R), (-5.6, -28.0, 20.9)), face((14.0, -2.6, 20.9), (*R0, R), (*R1, R), (4.6, -29.4, 20.9))]
    p.append(part(r([(-5.6, -28.0), (4.1, -29.8), (1.4, -36.4), (-7.9, -34.0)]), 0, 15.5))
    # east gallery of the court: two tiers of arches under a closed top floor
    p += [part(b(-2.9, 1.5, -7.0, S), G1 - .8, G1), part(b(-2.9, 1.5, -7.0, S), G2 - 1.0, E), part(b(-2.9, -2.6, -4.8, S), G1, G1 + .9)]
    p += [part(b(-3.6, 1.5, -7.0, S), E, 20.4, 1.4, 'skillion')]
    p[-1][5] = round(B + 180) % 360
    # the gallery's passage on, past the block round the tower
    p.append(part(r([(1.4, -7.0), (-3.2, -7.0), (-3.5, -13.2), (-8.9, -29.0), (-5.6, -28.0), (.8, -12.3)]), 0, 20.2))
    # north gallery, with a terrace on it
    d = r([(-19.2, -4.8), (-2.9, -4.8), (-2.9, -8.0), (-3.5, -13.2), (-19.4, -8.0)])
    p += [part(d, G1 - .8, G1), part(d, 13.6, G2), part(b(-19.2, -2.9, -5.1, -4.8), G1, G1 + .9),
          part(b(-19.3, -18.7, -8.0, -4.8), 0, G2)]
    # columns of both, and the springing of the arches between them
    C = [(-2.6, S - .5 - 4.55 * i) for i in range(5)] + [(-19.0 + 4.1 * i, -5.2) for i in range(5)]
    for a, o in C:
        p += [part(s.circle(a, o, .28, 8), 0, G1 - .8), part(s.circle(a, o, .28, 8), G1, 13.8)]
    # the wall between court and street, with its walk
    W = lambda x, y: r([(-18.9 + x, -4.8), (-16.3 + x, S), (-16.3 + y, S), (-18.9 + y, -4.8)])
    p += [part(W(0, 2.0), 0, G1), part(W(0, .5), G1, G1 + 1.0)]
    # block round the tower: one roof falling to the north, one short slope to the court
    k = [(-19.4, -8.0), (-3.5, -13.2), (-8.0, -26.2), (-24.1, -21.0)]
    p += [part(r(k), 0, 16.8), face((-19.4, -8.0, 18.4), (-3.5, -13.2, 18.4), (-4.7, -16.9, 19.8), (-20.7, -11.7, 19.8)),
          part(r([k[0], k[1], (-4.7, -16.9), (-20.7, -11.7)]), 16.8, 18.4),
          face((-20.7, -11.7, 19.8), (-4.7, -16.9, 19.8), (-8.0, -26.2, 16.8), (-24.1, -21.0, 16.8)),
          part(r([k[3], k[2], (-9.7, -31.2), (-25.6, -25.5)]), 0, 14.5)]
    p.append(part(r([(-23.8, -21.0), (-17.2, -22.8), (-15.6, -16.4), (-22.0, -14.6)]), 0, 29.5))
    mark = ['......#####',
            '#####.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.###.#',
            '##.##.#####',
            '##.####.#.#',
            '#####.#.#.#',
            '##.########',
            '##.###.#.##',
            '##.########']
    o = [(-15.8, F), (14.7, F), (14.0, -2.6), (5.1, -28.7), (4.1, -29.8), (1.4, -36.4), (-7.9, -34.0), (-9.7, -31.2), (-25.6, -25.5), (-16.3, S), (-15.8, S)]
    # From the piazza, at the corner by the street wall.
    return {'o': [r(o)], 'p': p, 'v': 12, 'g': mark}
