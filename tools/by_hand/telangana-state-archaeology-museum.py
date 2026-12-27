"""Telangana State Archaeology Museum, Public Gardens, Hyderabad: a two-storey white block with domed corners and a porch
between two open domed pavilions on each long side, behind a ring of two curved galleries and a domed gatehouse.

Sources: a photograph of the gatehouse from outside (trawell.in), one of the main block's west front and a gallery
(holidify.com), Esri World Imagery of nine dates for the plan of the main block, the gatehouse and the domes, and OpenStreetMap ways
685491779 and 685491780 for the two galleries, which fit the imagery. OpenStreetMap's outline of the main block (way
378458224) is loose and was not used.

Measured from the imagery: the plan. Estimated: every height, from storeys and doors in the two photographs (main cornice
11 m, porch domes 17 m, galleries 8.8 m, gate towers 10.8 m with domes to 14.3 m); the towers' plans. The east front was seen
only from above, so its porch repeats the west one; the north annex's height (9.5 m) is a guess. The small domed kiosk in
the court, the low curved walls and the small blocks at the gallery ends are left out.

`along` runs south at bearing 172 and `out` west, towards the gate, from 17.39922, 78.47022.
"""
import math

# OpenStreetMap's two galleries, metres east and north of the record's pin
SOUTH = [(-36.1, -11.9), (-29.9, -20.0), (-21.0, -27.2), (-12.8, -31.0), (-3.0, -32.7), (6.4, -32.9), (18.9, -31.0),
         (19.8, -36.4), (5.7, -38.6), (-4.9, -38.6), (-15.0, -36.1), (-23.8, -32.1), (-34.1, -23.5), (-40.5, -14.3)]
NORTH = [(-45.6, 7.5), (-45.3, 15.9), (-42.2, 25.4), (-37.5, 33.0), (-29.5, 41.7), (-20.4, 48.2), (-10.3, 50.8),
         (3.0, 53.3), (3.7, 47.8), (-9.3, 45.4), (-19.1, 41.7), (-27.1, 36.2), (-35.4, 26.0), (-38.1, 19.4),
         (-39.2, 14.3), (-39.3, 7.7)]


def draw(h):
    s = h.site(172, 17.39922, 78.47022)
    part = h.part
    sn, cs = math.sin(math.radians(172)), math.cos(math.radians(172))

    def px(x, y):
        """A point of the satellite picture (0.11 m a pixel, 500, 500 the origin) in along, out."""
        e, n = (x - 500) * .11, (500 - y) * .11
        return (e * sn + n * cs, e * cs - n * sn)

    def en(pts):
        k = math.cos(math.radians(17.399167)) * 111320
        r = [[round(78.470278 + e / k, 6), round(17.399167 + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    def sq(a, o, w):
        return s.box(a - w, a + w, o - w, o + w)
    p = [
        part(s.box(-18.5, 21.8, -15.3, -1.2), 0, 11.0),
        part(s.box(-18.5, 21.8, -1.7, -1.2), 11.0, 12.0),            # parapets
        part(s.box(-18.5, 21.8, -15.3, -14.8), 11.0, 12.0),
        part(s.box(-18.5, -18.0, -14.8, -1.7), 11.0, 12.0),
        part(s.box(21.3, 21.8, -14.8, -1.7), 11.0, 12.0),
        part(s.box(-25.0, -18.5, -12.4, -3.6), 0, 9.5),              # the north annex
        part(s.box(-2.6, 7.8, -1.2, 1.6), 0, 11.6),                  # the porches
        part(s.box(-5.4, 7.6, -20.6, -15.3), 0, 11.6),
    ]
    for a, o in ((-2.6, 0.6), (7.8, 0.9), (-5.6, -20.2), (7.6, -20.4)):   # porch towers with open pavilions
        p.append(part(sq(a, o, 1.9), 0, 11.4))
        p.append(part(s.circle(a, o, 1.9, 8), 11.4, 12.2))
        for i in range(4):
            t = math.radians(45 + 90 * i)
            p.append(part(s.circle(a + 1.4 * math.cos(t), o + 1.4 * math.sin(t), 0.25, 6), 12.2, 14.6))
        p.append(part(s.circle(a, o, 2.1, 8), 14.6, 15.0))
        p.append(part(s.circle(a, o, 1.6, 16), 15.0, 17.2, 1.9, 'dome'))
    for a, o in ((-17.0, -2.0), (20.3, -2.4), (20.3, -13.8), (-19.6, -13.2)):   # corner towers
        p.append(part(sq(a, o, 2.2), 0, 11.6))
        p.append(part(s.circle(a, o, 1.9, 16), 11.6, 14.6, 2.2, 'dome'))
    # the two curved galleries
    p.append(part(en(SOUTH), 0, 8.8))
    p.append(part(en(NORTH), 0, 8.8))
    # the gatehouse: g runs along its outer face, d into the court
    t0, t1 = px(147, 476), px(177, 647)
    L = math.hypot(t1[0] - t0[0], t1[1] - t0[1])
    ua, uo = (t1[0] - t0[0]) / L, (t1[1] - t0[1]) / L
    m = ((t0[0] + t1[0]) / 2, (t0[1] + t1[1]) / 2)

    def g(x, d):
        return (m[0] + ua * x + uo * d, m[1] + uo * x - ua * d)

    def gb(x0, x1, d0, d1):
        return s.ring([g(x0, d0), g(x1, d0), g(x1, d1), g(x0, d1)])
    p.append(part(gb(-9.5, 9.5, 1.0, 13.5), 0, 8.8))
    p.append(part(gb(-2.2, 2.2, -0.6, 1.0), 7.2, 9.4))               # over the arch
    for x in (-4.4, 4.4):
        p.append(part(gb(x - 2.2, x + 2.2, -1.2, 3.2), 0, 10.4))
        p.append(part(gb(x - 2.6, x + 2.6, -1.6, 3.6), 10.4, 10.8))
        p.append(part(s.circle(*g(x, 1.0), 2.1, 20), 10.8, 14.3, 2.6, 'dome'))
    for x in (-9.5, 9.5):
        p.append(part(s.circle(*g(x, 0.4), 1.6, 8), 0, 9.2))
        p.append(part(s.circle(*g(x, 0.4), 1.1, 8), 9.2, 11.2))
        p.append(part(s.circle(*g(x, 0.4), 1.2, 16), 11.2, 12.8, 1.4, 'dome'))
    return {
        'o': [s.box(-18.5, 21.8, -15.3, -1.2), s.box(-25.0, -18.5, -12.4, -3.6), en(SOUTH), en(NORTH), gb(-9.5, 9.5, -1.2, 13.5)],
        'p': p,
        'v': 82,
        'g': [
            '...#...#...',
            '..###.###..',
            '..###.###..',
            '..#######..',
            '###.###.###',
            '#.###.###.#',
            '###.#.#.###',
            '#.##...##.#',
            '####...####',
        ],
    }

