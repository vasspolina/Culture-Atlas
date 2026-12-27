"""Musée national des Comores (CNDRS), Boulevard Karthala, Moroni: a long two-storey house with a veranda all round.

Measured: the footprint, 15.7 by 40.8 m, is OpenStreetMap's block at the museum's own node; Esri's aerial view agrees.
Seen: Flickr, "Musee des Comores" (2013; one short side and the yard side, with the pillared recess at ground level, the
balustrade, the pillars and the gable over the veranda roof) and a second photograph of the steps and the museum's sign,
with the veranda above, on the boulevard. The short side in the first photograph is taken as the southern one, because
the steps are on the boulevard and the yard lies on the other side.
Estimated: all heights, from the doors and people in the photograph (veranda floor 3.6 m, veranda roof 6.5 m, ridge
8.9 m); the veranda's depth, 2.5 m; the pillars on the north end, which no photograph shows. The terrace the house
stands on, above the boulevard, is not drawn.
`along` runs up the boulevard from the south end, `out` towards the yard to the east.
"""


def draw(h):
    s = h.site(335.2, h.pin[0] - 4.2 / 111320, h.pin[1] + 4.3 / 109006)
    part = h.part
    L, W, d = 20.4, 7.85, 2.5

    def slope(pts, base, top, roof, bearing):
        q = part(s.ring(pts), base, top, roof, 'skillion')
        q[5] = bearing % 360
        return q

    # The ground floor, with the pillared recess on the yard side.
    p = [part(s.ring([(-L, -W), (L, -W), (L, W), (10.6, W), (10.6, W - d), (-10.4, W - d), (-10.4, W), (-L, W)]), 0, 3.3),
         part(s.box(-L, L, -W, W), 3.3, 3.6)]
    for i in range(1, 7):
        a = -10.4 + 3 * i
        p.append(part(s.box(a - 0.17, a + 0.17, W - 0.4, W - 0.06), 0, 3.3))
    # The balustrade.
    for a0, a1, o0, o1 in ((-L, L, W - 0.2, W), (-L, L, -W, 0.2 - W), (-L, 0.2 - L, 0.2 - W, W - 0.2), (L - 0.2, L, 0.2 - W, W - 0.2)):
        p.append(part(s.box(a0, a1, o0, o1), 3.6, 4.5))
    # The rooms, under a gabled roof whose end walls show above the veranda.
    ca, co = L - d, W - d
    p.append(part(s.box(-ca, ca, -co, co), 3.6, 8.9, 1.8, 'gabled'))
    # The pillars.
    e = 0.17
    posts = [(-L + 2 * L * i / 14, o) for i in range(15) for o in (-W, W)] + [(a, -W + 2 * W * i / 5) for i in range(1, 5) for a in (-L, L)]
    for a, o in posts:
        a, o = max(e - L, min(L - e, a)), max(e - W, min(W - e, o))
        p.append(part(s.box(a - e, a + e, o - e, o + e), 4.5, 6.4))
    # The veranda roof, falling outwards on each side.
    r, t = 0.3, (6.4, 7.1, 0.55)
    A, B = L + r, W + r
    p.append(slope([(-A, B), (A, B), (ca, co), (-ca, co)], *t, 335.2 + 90))
    p.append(slope([(-A, -B), (A, -B), (ca, -co), (-ca, -co)], *t, 335.2 - 90))
    p.append(slope([(A, -B), (A, B), (ca, co), (ca, -co)], *t, 335.2))
    p.append(slope([(-A, -B), (-A, B), (-ca, co), (-ca, -co)], *t, 335.2 + 180))
    mark = ['....#......',
            '..#####....',
            '###########',
            '#..#..#..##',
            '#..#..#..##',
            '###########',
            '###########',
            '#.##.##.###',
            '#.##.##.###',
            '###########']
    # From the yard, off the southern corner, as in the photograph.
    return {'o': [s.box(-L, L, -W, W)], 'p': p, 'v': 300, 'g': mark}
