"""Annantalo, Annankatu 30, Helsinki: the arts centre for children in the former Swedish folk school (Annegatans svenska
folkskola) by Gustaf Nyström, completed in 1886; rebuilt 1984 to 1985, open as Annantalo since 1987 (annantalo.fi).

A long two-storey rendered school, 55 by 22 m, facing the small park on Annankatu, under a low hipped roof with wide
eaves. A slightly projecting middle bay of five windows rises a third storey over the wings; behind it the middle runs
through the house to a wider bay on the yard, under one higher cross roof hipped at both ends, whose sides come
down to the wings' roof over the stair bays.
Sources: OpenStreetMap's outline (way 122887001), the same as the city's own; three photographs of the front and the
south-east end (dreamstime.com, sttinfo.fi), solved together for the heights: wing eaves 12.4 to 12.8 m, third storey's
eaves 15.9 to 16.3 m; the city's measured 16.0 m for the building (EUBUCCO set); dated Esri aerials of 2020 to 2026 for
the ridges, hips and valleys (they lie about 5 m south-west of the outline). No photograph from the ground shows the
yard side: its bay is drawn from the aerials. Estimated: the ridges (wings 15.9 m, middle 18.7 m, to about 1 m), from
where the slopes meet in the aerials.

`along` runs south-east (bearing 145.7) down the front; `out` runs away from Annankatu, to the yard.
"""

B = 145.7
A0, A1, O0, O1 = -21.9, 33.5, -9.3, 12.3       # the wings' walls
EAVE, WING, TOP = 12.5, 15.9, 18.7
MID, C = 1.5, 5.8                              # the wings' ridge (out), the middle's ridge (along)
OV = .7                                        # the eaves
K = .36                                        # fall of the middle's side slopes
S0, S1 = -8.5, 20.1                            # the stair bays' outer ends
R0, R1 = -5.1, 8.0                             # ends of the middle's ridge


def draw(h):
    import math
    s = h.site(B, 60.16785, 24.93458)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, round(top, 2)))

    def plane(pts, base=None):
        """A roof slope over corners (along, out, height); the first three set the plane."""
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = pts[:3]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        gx = ((z1 - z0) * (y2 - y0) - (z2 - z0) * (y1 - y0)) / d
        gy = ((x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0)) / d
        lo, hi = min(c[2] for c in pts), max(c[2] for c in pts)
        q = h.part(s.ring([c[:2] for c in pts]), round(lo if base is None else base, 2), round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        p.append(q)

    def side(a):
        return TOP - K * abs(a - C)

    # wings: walls, eaves, hipped roof
    box(A0, A1, O0, O1, EAVE)
    e = (A0 - OV, A1 + OV, O0 - OV, O1 + OV)
    box(*e, EAVE, EAVE - .4)
    n = MID - e[2]
    a, b = (e[0] + n, MID, WING), (e[1] - n, MID, WING)
    plane([(e[0], e[2], EAVE), (e[1], e[2], EAVE), b, a])
    plane([(e[0], e[3], EAVE), (e[1], e[3], EAVE), b, a])
    plane([(e[0], e[2], EAVE), (e[0], e[3], EAVE), a])
    plane([(e[1], e[2], EAVE), (e[1], e[3], EAVE), b])

    # the middle: front bay with its third storey, yard bay
    F0, F1, G0, G1 = -.9, 12.3, -2.6, 14.7
    f0, f1, g0, g1 = C - (F1 - F0) / 2 - OV, C + (F1 - F0) / 2 + OV, G0 - OV, G1 + OV + .2
    g1 = 2 * C - g0 if abs(g1 - (2 * C - g0)) < .7 else g1
    zf, zg = side(f0), side(g0)
    of, og = -10.1 - OV, 15.7 + OV
    box(F0, F1, -10.1, MID, zf)
    box(G0, G1, MID, 15.7, zg)
    # its side slopes, down over the stair bays, which rise as raked walls above the wings' eaves
    for t, f, g, S in ((-1, f0, g0, S0), (1, f1, g1, S1)):
        v = MID + (WING - side(S)) * (e[3] - MID) / (WING - EAVE)      # where the slope meets the wings' roof
        plane([(C, R0, TOP), (C, R1, TOP), (g, og, zg), (g, MID, side(g)), (f, MID, zf), (f, of, zf)])
        w = G0 if t < 0 else G1
        plane([(w, MID, side(w)), (w, O1, side(w)), (S, O1, side(S)), (S, v, side(S))], EAVE)
    plane([(f0, of, zf), (f1, of, zf), (C, R0, TOP)])
    plane([(g0, og, zg), (g1, og, zg), (C, R1, TOP)])

    # the two doors' steps
    for a in (1.1, 10.3):
        box(a - 1.6, a + 1.6, -11.6, -10.1, .3)
        box(a - 1.3, a + 1.3, -11.1, -10.1, .6)
    ring = [(A0, O0), (F0, O0), (F0, -10.1), (F1, -10.1), (F1, O0), (A1, O0), (A1, O1), (G1, O1), (G1, 15.7), (G0, 15.7), (G0, O1), (A0, O1)]
    return {'o': [s.ring(ring)], 'p': p, 'v': 210,
            'g': ['...#####...',
                  '...#.#.#...',
                  '...#####...',
                  '###########',
                  '#.##.#.##.#',
                  '#.##.#.##.#',
                  '###########',
                  '#.##.#.##.#',
                  '#.##.#.##.#',
                  '###########']}
