"""National Museum of Art, Osaka (Cesar Pelli & Associates, 2004): the entrance on Nakanoshima; the galleries are underground.

All that stands above the plaza is the entrance hall: a glass dome in a cage of stainless steel tubes that runs down to a
point at the south-east and throws up two great leaning sails, after bamboo in the wind.
Sources: OpenStreetMap's footprint (the dome and its tail, 30 by 65 m), the GSI aerial, and photographs from the plaza and
from a tower (Wikimedia Commons, "NMAO 2026.jpg", "The National Museum of Art, Osaka 2026.jpg", "National Museum of Art Osaka
in 201407.JPG"; pcparch.com/work/national-museum-of-art-osaka). Measured: the footprint. No height was found published; they
are estimated in the photographs against the dome's 30 m: tall sail about 50 m, small sail 29 m, dome 15 m, the loop beside
it 17 m. The sails are open lattices of tube; they are drawn here as thin sheets in level bands, and their place over the
dome from front to back is estimated.
`along` runs north-east, `out` south-east toward the tail, from the pin, which is on the dome.
"""


def draw(h):
    s = h.site(60, 34.691786, 135.492024)
    part = h.part
    p = []
    # The glass dome: the round head of the mapped outline, drawn in as it rises.
    head = [(3.6, -16.5), (5.5, -8.9), (8.4, 2.6), (9.3, 11.8), (6, 16.5), (0.5, 15.5), (-7.9, 7.8), (-11.9, 4.7), (-17.1, -0.8), (-20.3, -6.1),
            (-18, -8.6), (-13.8, -10.8), (-6.4, -14.2)]
    ca, co = -3.5, -1.0
    for z0, z1, f in ((0, 4.5, 1.0), (4.5, 8, 0.96), (8, 11, 0.86), (11, 13.4, 0.68), (13.4, 15, 0.42)):
        p.append(part(s.ring([(ca + (a - ca) * f, co + (o - co) * f) for a, o in head]), z0, z1))
    # The tail: the cage narrowing and falling to its point.
    for ring, z in (([(0.2, 11.2), (9.3, 11.2), (10, 20), (2.5, 20)], 10.5), ([(2.5, 20), (10, 20), (10.4, 28), (4.7, 28)], 7.8),
                    ([(4.7, 28), (10.4, 28), (10.4, 36), (6.8, 36)], 5.2), ([(6.8, 36), (10.4, 36), (9.8, 48.2), (9.2, 48.2)], 2.6)):
        p.append(part(s.ring(ring), 0, z))
    # The loop of tubes that stands up on the street side.
    for o0, o1, z in ((8, 11, 14.5), (11, 17, 17.0), (17, 21, 14.0), (21, 25, 10.5)):
        p.append(part(s.box(9.2, 10.2, o0, o1), 0, z))

    def at(table, z):
        for (z0, x0), (z1, x1) in zip(table, table[1:]):
            if z <= z1:
                return x0 + (x1 - x0) * (z - z0) / (z1 - z0)
        return table[-1][1]

    # The two sails: a nearly straight edge on the south-west, a bowed edge on the other side, meeting at the tip.
    for left, right, z0, z1, n, o in (([(12, -15.5), (50, -34)], [(12, -1.8), (21, -4.8), (32, -11.5), (43, -21), (50, -33.4)], 12, 50, 19, -4.0),
                                      ([(11, -16.5), (29, -28)], [(11, -3), (15, -5), (20, -10.5), (25, -18), (29, -27.4)], 11, 29, 9, 3.0)):
        d = (z1 - z0) / n
        for k in range(n):
            z = z0 + d * k
            p.append(part(s.box(at(left, z + d / 2), at(right, z + d / 2), o - 0.4, o + 0.4), round(z, 2), round(z + d, 2)))
    outline = s.ring([(3.6, -16.5), (5.5, -8.9), (8.4, 2.6), (9.3, 11.8), (10.5, 29.7), (10.3, 41.6), (9.4, 48.2), (6.4, 34.5), (3, 22.4), (-0.2, 11.2),
                      (-7.9, 7.8), (-11.9, 4.7), (-17.1, -0.8), (-20.3, -6.1), (-13.8, -10.4), (-6.4, -14.2)])
    # From the plaza: the tall sail and the small one leaning over the dome.
    mark = ['##.........',
            '.###.......',
            '.#####.....',
            '..#####....',
            '#..#####...',
            '###.####...',
            '.###.###...',
            '..######.##',
            '..#########',
            '.##########',
            '.##########']
    return {'o': [outline], 'p': p, 'v': 330, 'g': mark}
