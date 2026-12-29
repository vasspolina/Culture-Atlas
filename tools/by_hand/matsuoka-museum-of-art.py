"""Matsuoka Museum of Art, Shirokanedai, Tokyo (opened here 2000): a low grey-brick box with a sloped metal roof edge,
one wing pushed forward to the street and an oval canopy over the door.

The museum moved to this site, its founder's own house plot, in 2000 (enjoytokyo.jp, museum site). Measured: outline
and 9.9 m middle height from the city's 3D model (Project PLATEAU, 2025). The sloped roof edges, the sunk strip along
the wing and the flat deck are placed from two aerial pictures (Japan's mapping agency, Esri). Only the street side is
shown in photographs. Estimated from those: eaves 8.8 m, top of the slopes 10.8 m, canopy 3.7 to 4.9 m, 7 m wide.
`along` runs south-east with the street front (125.2 degrees), `out` runs south-west, away from the street.
"""


def draw(h):
    s = h.site(125.2, 35.63994444, 139.72172222)
    ring = [(-5.4, -28), (5.4, -28), (5.4, -22.3), (22.5, -22.3), (22.5, 5.9), (5.4, 5.9), (5.4, 20.3), (-5.4, 20.3)]
    E = 8.8

    def slope(pts, faces):
        q = h.part(s.ring(pts), E, 10.8, 2, 'skillion')
        q[5] = faces % 360
        return q

    street, garden, right, left = 35.2, 215.2, 305.2, 125.2      # the ways the slopes face
    p = [
        h.part(s.ring(ring), 0, E),
        slope([(-5.4, -28), (-1.8, -23.5), (-1.8, 17), (-5.4, 20.3)], right),
        slope([(-5.4, -28), (5.4, -28), (1.8, -23.5), (-1.8, -23.5)], street),
        slope([(5.4, -28), (5.4, -22.3), (1.8, -17.5), (1.8, -23.5)], left),
        slope([(5.4, -22.3), (22.5, -22.3), (19.5, -17.5), (1.8, -17.5)], street),
        slope([(22.5, -22.3), (22.5, -13.5), (19.5, -13.5), (19.5, -17.5)], left),
        slope([(5.4, 5.9), (5.4, 20.3), (1.8, 17), (1.8, 5.9)], left),
        slope([(-5.4, 20.3), (-1.8, 17), (1.8, 17), (5.4, 20.3)], garden),
        h.part(s.box(-1.8, 1.8, -23.5, 17), E, 10.2),
        h.part(s.ring([(1.8, -17.5), (19.5, -17.5), (19.5, -13.5), (22.5, -13.5), (22.5, 5.9), (1.8, 5.9)]), E, 10.0),
    ]
    def oval(a, o, ra, ro):
        import math
        return s.ring([(a + ra * math.cos(math.pi * i / 16), o - ro * math.sin(math.pi * i / 16)) for i in range(17)])
    p += [
        h.part(oval(12.6, -22.3, 3.5, 3.0), 3.7, 4.3),
        h.part(oval(12.6, -22.3, 2.8, 2.4), 4.3, 4.9),
        h.part(s.box(9.9, 10.6, -24, -23.3), 0, 3.7),
        h.part(s.box(14.6, 15.3, -24, -23.3), 0, 3.7),
    ]
    mark = ['.........##',
            '.#######.##',
            '###########',
            '###########',
            '##.....####',
            '#.......###',
            '###...#####',
            '###...#####']
    return {'o': [s.ring(ring)], 'p': p, 'v': 228, 'g': mark}
