"""Akademie Schloss Solitude, Stuttgart: the Officenbau (Solitude 3), the north-west of the two curved service wings
that close the court behind Schloss Solitude (Duke Carl Eugen's hunting and pleasure palace, Johann Friedrich Weyhing
and Philippe de La Guepiere, 1763 to 1769). The academy, founded in 1990, has its studios and flats in the two wings,
the Officenbau and the Kavaliersbau, not in the palace itself. The record's address and pin are on the Officenbau, so
that wing is the one drawn; the Kavaliersbau to the south and the palace on its terrace are left to the street map.

OpenStreetMap outlines the wing well (way 16349209, "Officenbau", 3 levels, orange-red roof): a quarter-circle range
about 10 m deep, curving round the court from the passage to the Kavaliersbau (an 8 m gap at its south-east end) to a
straight head block 13 m by 37 m at its north-west end. The massing was read from the aerial view from the north-east
(Wikimedia Commons, "Aerial image of Solitude Palace (view from the northeast).jpg") and the view across the court
("3 Schloss Solitude (Stuttgart) Innenhof von Osten.jpg"): the curved range is a low ground floor under a tall red
mansard roof with a row of dormers; the head block stands about a storey higher, with its own hipped mansard roof.

Published: nothing beyond the plan, which is the mapped outline. Estimated from the photographs: the range's eaves at
6 m, its roof break at 10.5 m and its ridge at 12 m; the head block's eaves at 9.5 m and its ridge at 16 m; the chimneys left out.

`along` runs east and `out` runs south (bearing 90), from the pin, which stands in the curved range near its middle.
The palace stands about 70 m east of the pin, in front of the court the wing encloses.
"""

# The mapped outline, in metres east (x) and north (y) of the pin.
OUTER = [(41.5, -57.5), (35.7, -66.0), (31.9, -62.9), (28.9, -60.1), (25.7, -57.0), (22.7, -53.6), (19.4, -49.5),
         (16.6, -45.7), (13.8, -41.2), (11.4, -37.0), (9.7, -33.7), (8.3, -30.5), (6.7, -26.7), (5.5, -23.2),
         (4.4, -19.8), (3.3, -15.8), (2.4, -11.6), (1.8, -8.1)]
INNER = [(12.8, -1.6), (13.1, -7.0), (13.7, -11.3), (14.6, -16.0), (15.8, -20.6), (17.7, -26.1), (20.0, -31.3),
         (22.3, -35.7), (25.4, -40.7), (27.7, -43.8), (30.1, -46.8), (32.6, -49.5), (35.5, -52.4), (38.5, -55.1)]
HEAD = [(-4.6, -3.8), (-18.9, -25.2), (-29.8, -17.9), (-9.1, 13.0), (-3.9, 9.6)]


def cut(line, f0, f1):
    """The piece of a polyline between two fractions of its length, with its corners."""
    import math
    seg = [math.dist(line[i], line[i + 1]) for i in range(len(line) - 1)]
    total = sum(seg)

    def at(f):
        d = f * total
        for i, l in enumerate(seg):
            if d <= l or i == len(seg) - 1:
                t = min(1.0, d / l)
                return (line[i][0] + (line[i + 1][0] - line[i][0]) * t, line[i][1] + (line[i + 1][1] - line[i][1]) * t), i
            d -= l

    (p0, i0), (p1, i1) = at(f0), at(f1)
    return [p0] + [line[k] for k in range(i0 + 1, i1 + 1)] + [p1]


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(x, -y) for x, y in pts])

    outline = ring(OUTER + HEAD + INNER)
    p = []
    # The curved range, from the passage to the head block. Its mansard roof is drawn as stepped bands that follow
    # the curve (a sloped roof on a curved plan would slope to the middle of the arc): the walls to the eaves at 6 m,
    # the steep lower slope to the break at 10.5 m, the low upper slope to the ridge at 12 m.
    outer = [cut(OUTER[1:], i / 24, i / 24)[0] for i in range(25)]
    inner = [cut(OUTER[:1] + list(reversed(INNER)), i / 24, i / 24)[0] for i in range(25)]

    def band(f):
        """The range narrowed by a fraction f of its depth on both sides."""
        o = [(x + (u - x) * f, y + (v - y) * f) for (x, y), (u, v) in zip(outer, inner)]
        i = [(u + (x - u) * f, v + (y - v) * f) for (x, y), (u, v) in zip(outer, inner)]
        return ring(o + list(reversed(i)))
    p.append(part(band(0.0), 0, 6.0))
    for k, (f, lo, hi) in enumerate(((0.04, 6.0, 7.5), (0.09, 7.5, 9.0), (0.14, 9.0, 10.5), (0.27, 10.5, 11.3),
                                     (0.40, 11.3, 12.0))):
        p.append(part(band(f), lo, hi))
    # The short straight piece where the range runs into the head block.
    p.append(part(ring([(1.8, -8.1), (-4.6, -3.8), (1.8, 5.7), (12.8, -1.6)]), 0, 12.0, 6.0, 'mansard'))
    # The head block at the north-west end, a storey higher.
    head = ring([(-18.9, -25.2), (-29.8, -17.9), (-9.1, 13.0), (1.8, 5.7)])
    p.append(part(head, 0, 16.0, 6.5, 'mansard'))
    g = ['...........',
         '.###.......',
         '#####......',
         '#####......',
         '#####.#####',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [outline], 'p': p, 'v': 225, 'g': g}
