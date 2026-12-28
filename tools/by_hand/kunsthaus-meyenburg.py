"""Kunsthaus Meyenburg, Alexander-Puschkin-Strasse 31, Nordhausen: a plastered villa in its garden, with a columned porch and a curved gable to the
south, a round lookout tower with an open gallery under a pointed roof behind, and a square tower-like block over the entrance to the north.

Measured: plan and roofs, Thuringia's open LoD2 building model as served by basemap.de, checked on the state's 20 cm aerial (they agree to about 1 m):
eaves 10.9 m, flat roof top 15.1, square block 16.1 and 19.3, round tower 25.1 and 31.6 above the lowest ground at the building.
Worked out from photographs of both sides, within about 0.7 m: the round tower (the model has a square one) with its ledge and gallery, the curved
gable (17.4 m), corner turret, porch, low entrance storey and terrace.
Estimated: the garden terrace stands about 2.5 m above the entrance side, shown here as the foot of the porch. The west wall was seen only from
above. The state's measured surface was not to be had (its server was down). Dormers, balustrades, railings and carved ornament are left out.

`along` runs east (bearing 90), `out` runs south to the garden.
"""
import math


def draw(h):
    B = 90
    s = h.site(B, 51.509166, 10.799166)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    E, F = 10.9, 15.1
    p = [part(b(-1.6, 15.1, 3.5, 14.0), 0, E), part(b(1.5, 11.5, 3.4, 10.4), E, F),
         face((-1.9, 14.3, E), (15.4, 14.3, E), (11.5, 10.4, F), (1.5, 10.4, F)),
         face((15.4, 14.3, E), (15.4, 3.2, E), (11.5, 3.4, F), (11.5, 10.4, F)),
         face((-1.9, 14.3, E), (-1.9, 3.7, E), (1.5, 3.4, F), (1.5, 10.4, F))]
    # the part between the two towers, with the terrace before it
    p += [part(b(4.2, 8.6, -0.1, 3.5), 0, 11.3), face((4.2, -0.1, 11.3), (9.0, -0.1, 11.3), (9.0, 3.5, F), (4.2, 3.5, F)),
          part(b(4.2, 10.1, -3.5, -0.1), 0, 6.3)]
    # the square block, its low front storey with a skirt of roof
    p += [part(b(-2.1, 4.2, -2.2, 3.7), 0, 15.5), part(b(-2.6, 4.7, -2.7, 4.2), 15.5, 16.1)]
    c = [(-2.6, -2.7, 16.1), (4.7, -2.7, 16.1), (4.7, 4.2, 16.1), (-2.6, 4.2, 16.1)]
    u, w = (0.0, 0.7, 19.3), (2.1, 0.7, 19.3)
    p += [face(c[0], c[1], w, u), face(c[1], c[2], w), face(c[2], c[3], u, w), face(c[3], c[0], u),
          part(b(-2.6, 4.2, -3.5, -2.2), 0, 5.3), face((-2.9, -3.8, 5.3), (4.4, -3.8, 5.3), (4.4, -2.2, 6.3), (-2.9, -2.2, 6.3))]
    # the round tower: foot, shaft, ledge, open gallery, pointed roof ringed by small gables
    t = (11.4, 0.6)
    p += [part(s.circle(*t, 3.0, 8), 0, 9.5), part(s.circle(*t, 2.4, 24), 9.5, 20.4), part(s.circle(*t, 2.95, 24), 20.4, 21.3),
          part(s.circle(*t, 1.3, 12), 21.3, 24.1), part(s.circle(*t, 2.7, 24), 24.1, 25.1), part(s.circle(*t, 2.55, 16), 25.1, 31.6, 6.5, 'cone')]
    for i in range(8):
        x = math.radians(22.5 + 45 * i)
        p.append(part(s.circle(t[0] + 2.4 * math.cos(x), t[1] + 2.4 * math.sin(x), 0.3, 8), 21.3, 24.1))
        x += math.radians(22.5)
        q = part(s.circle(t[0] + 2.1 * math.cos(x), t[1] + 2.1 * math.sin(x), 0.75, 4), 25.1, 26.8, 1.7, 'pyramidal')
        p.append(q)
    # the turret at the south-west corner
    p += [part(s.circle(-0.6, 12.7, 1.6, 8), 0, 12.2), part(s.circle(-0.6, 12.7, 1.75, 8), 12.2, 16.2, 4.0, 'cone')]
    # the curved gable, cut in steps, and the roof behind it
    m = 6.8
    for k, z0, z1 in ((2.9, 0, 13.0), (2.3, 13.0, 14.2), (1.5, 14.2, 15.4), (0.95, 15.4, 16.6), (0.45, 16.6, 17.4)):
        p.append(part(b(m - k, m + k, 13.9, 14.6), z0, z1))
    for d in (-1, 1):
        p.append(face((m + d * 2.7, 14.0, 11.8), (m, 14.0, 15.3), (m, 10.2, 15.3), (m + d * 2.7, 10.2, 11.8)))
    # the porch with the balcony on it, the low bay beside it
    p += [part(b(3.9, 9.5, 14.0, 18.3), 0, 2.9), part(b(3.9, 9.5, 14.0, 18.3), 6.0, 7.4), part(b(9.5, 12.5, 14.0, 15.5), 0, 7.0)]
    p += [part(s.circle(a, o, 0.32, 12), 2.9, 6.0) for a in (4.4, 5.3, 8.1, 9.0) for o in (17.8,)]
    p += [part(s.circle(a, 14.9, 0.32, 12), 2.9, 6.0) for a in (4.4, 9.0)]
    # the gabled bay on the east side
    p += [part(b(15.1, 16.1, 2.1, 7.7), 0, E), part(b(15.1, 16.1, 7.7, 11.5), 0, 7.2)]
    for o in (2.1, 7.7):
        p.append(face((16.1, o, E), (16.1, 4.9, 14.6), (12.2, 4.9, 14.6), (12.2, o, E)))
    mark = ['........#..',
            '.......###.',
            '.......###.',
            '.......#.#.',
            '....#..###.',
            '#..###.###.',
            '##########.',
            '###########',
            '#.##...##.#',
            '#####.#####',
            '#.#.#.#.#.#']
    o = [(-2.6, -3.5), (10.1, -3.5), (10.1, -2.1), (12.6, -2.1), (14.2, -0.6), (14.2, 1.8), (15.1, 2.1), (16.1, 2.1), (16.1, 11.5), (15.1, 11.5), (15.1, 14.0),
         (12.5, 14.0), (12.5, 15.5), (9.5, 15.5), (9.5, 18.3), (3.9, 18.3), (3.9, 14.0), (0.3, 14.0), (-1.2, 14.2), (-2.1, 13.3), (-2.1, 3.7),
         (-2.1, -2.2), (-2.6, -2.2)]
    # The garden front, a little from the left.
    return {'o': [r(o)], 'p': p, 'v': 12, 'g': mark}
