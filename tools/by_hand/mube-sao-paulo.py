"""Museu Brasileiro da Escultura e Ecologia (MuBE), Avenida Europa and Rua Alemanha, São Paulo (Paulo Mendes da Rocha;
architect and the beam's size, about 60 m by 12 to 13 m, as given on archiweb.cz).

The museum is a paved terrace with its galleries under it, and one long concrete beam that crosses the terrace on two
walls. From Flickr photographs of the beam from its north-west end, the lower court on Rua Alemanha, the raised
triangular pool and the slot of water under the north-west wall, and from a satellite picture.

Measured: the plan of the beam (60.8 by 12 m), the terrace and the lower court, from OpenStreetMap's city survey, which
also gives the top of the beam (7.4 m) and the terrace (3 m) above the lower court. Estimated from the photographs: the
depth of the beam (2.3 m), its two supporting walls, the parapets, the pool's rim. The land rises to Avenida Europa,
where the terrace is almost level with the pavement; the drawing stands on flat ground at the level of the lower court.
The seating steps cut into the terrace are left out.

`along` runs with the beam to the south-east, towards Avenida Europa; `out` runs to the south-west.
"""


def draw(h):
    s = h.site(134, -23.573272, -46.676711)
    part = h.part

    def en(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = []
    # The terrace north-east of the beam, under it, and south-west of it, round the lower court.
    p.append(part(s.box(-23.8, 38.0, -29.9, -5.4), 0, 3.0))
    p.append(part(s.box(-23.8, 38.0, -5.4, 6.6), 0, 3.0))
    p.append(part(s.ring([(12.3, 6.6), (38.0, 6.6), (38.0, 24.7), (31.3, 24.6), (1.1, 25.6), (12.3, 19.0)]), 0, 3.0))
    p.append(part(en([(-17.6, -20.0), (-21.6, -5.5), (-4.4, -22.2), (-8.0, -27.3)]), 0, 3.0))
    # The raised pool, a triangle: its water and its rim.
    p.append(part(en([(-16.6, -20.5), (4.6, -39.6), (-8.0, -51.6)]), 0, 2.9))
    for a, b in (((-17.4, -20.0), (-8.6, -52.6)), ((-8.6, -52.6), (5.4, -39.4)), ((-17.4, -20.0), (5.4, -39.4))):
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** 0.5
        nx, ny = -dy / d * 0.3, dx / d * 0.3
        p.append(part(en([(a[0] - nx, a[1] - ny), (b[0] - nx, b[1] - ny), (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny)]), 0, 3.4))
    # The wall that crosses the north-east terrace, and the parapet over the lower court.
    p.append(part(en([(12.8, -4.9), (22.8, 5.5), (21.5, 6.8), (11.5, -3.7)]), 3.0, 3.6))
    # The outer wall of the slot of water along the north-west edge.
    p.append(part(s.box(-29.2, -28.6, -30, 6.6), 0, 1.0))
    # The beam and the two walls that carry it: one stands in the water, the other on the terrace by the avenue.
    p.append(part(s.box(-26.6, -25.4, -5.0, 6.2), 0, 5.1))
    p.append(part(s.box(31.6, 32.8, -3.4, 4.6), 3.0, 5.1))
    p.append(part(s.box(-26.8, 34.0, -5.4, 6.6), 5.1, 7.4))
    o = en([(-23.8, 13.8), (-13.4, 24.4), (0.5, 40.8), (48.1, -5.1), (10.4, -44.4), (5.0, -39.1), (-8.6, -52.8), (-17.6, -20.0),
            (-21.6, -5.5), (-27.0, 3.0)])
    # Its mark: the beam across the terrace on its two walls.
    mark = ['###########',
            '###########',
            '.#.......#.',
            '.#.......#.',
            '.##########',
            '.#.########',
            '###########']
    return {'o': [o], 'p': p, 'v': 62, 'g': mark}
