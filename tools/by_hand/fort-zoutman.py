"""Fort Zoutman and the Willem III Tower, the Historical Museum of Aruba, Oranjestad. The fort dates from 1798, the tower
from 1866-1868, and the present walls from 1936 (English Wikipedia). A square tower of five storeys, blue, red and white, stands
at the corner of a low walled court; in the court a tiled house with a gallery, and two gabled wings behind it.

Sources: OpenStreetMap ways 39046193 (tower), 39046190 (the houses) and 769698096 (the fort); Esri aerial view; Flickr
photographs from the court (south) and from Oranjestraat (west).

From the map: the plans of the tower and houses. No height is published ("five storeys"); 16.2 m for the tower comes from its
proportions in both photographs against its mapped 5 m width, and may be a metre out. Estimated: the houses 2.6 m to the eaves
and 5.8 m to the ridge, the walls 3.3 to 3.8 m and their thickness. The walls are drawn from the mapped edge of the fort
where a photograph or the aerial view bears it out; the south end, past the court, is left open, since its roofed building was
not seen from the ground.

Frame: h.site(123.5) at the point below: `along` runs east-south-east, `out` runs south-south-west to the court, in metres.
"""


def draw(h):
    s = h.site(123.5, 12.517803, -70.035627)
    part = h.part

    def gab(a0, a1, o0, o1, base, top, roof):
        return [[s.box(a0, a1, o0, o1)], base, top, roof, 'gabled', None, 0]

    def sq(m, z0, z1):
        return part(s.box(-13.3 + m, -8.2 - m, -.3 + m, 4.6 - m), z0, z1)
    p = [
        # the tower, in its three colours, with the bands between
        sq(0, 0, 3.8), sq(-.12, 3.8, 4.0), sq(.05, 4.0, 9.8), sq(-.1, 9.8, 10.05), sq(.12, 10.05, 13.0), sq(0, 13.0, 13.25),
        sq(.25, 13.25, 16.0), sq(.1, 16.0, 16.2),
        part(s.box(-11.1, -10.4, 1.8, 2.5), 16.2, 16.9),
        # the tiled house on the court, its gallery in front
        part(s.box(.7, 15, 5.4, 12), 0, 3.4),
        gab(.7, 15, 5.4, 12, 3.4, 5.8, 2.4),
        part(s.box(.5, .9, 5.4, 14.2), 0, 3.6),
        part(s.box(14.8, 15.2, 5.4, 14.2), 0, 3.6),
        # the two wings behind it
        part(s.box(-1.5, 5.3, -5.7, 5.4), 0, 3.4),
        gab(-1.5, 5.3, -5.7, 5.4, 3.4, 6.2, 2.8),
        part(s.box(10.5, 17.2, -5.6, 5.4), 0, 3.4),
        gab(10.5, 17.2, -5.6, 5.4, 3.4, 6.2, 2.8),
    ]
    p.append([[s.box(.9, 14.8, 12, 14.2)], 2.6, 3.5, .8, 'skillion', 213.5, 0])      # gallery roof
    for a in (3.6, 6.4, 9.2, 12):
        p.append(part(s.box(a - .1, a + .1, 13.8, 14.0), 0, 2.6))
    p.append([[s.box(-8.2, -4.6, .2, 4.2)], 0, 7.0, 1.5, 'skillion', 123.5, 0])      # the lean-to on the tower

    def wall(pts, z, t=.35):
        """A wall along a line of points, t metres to either side."""
        import math
        for (a, b), (c, d) in zip(pts, pts[1:]):
            n = math.hypot(c - a, d - b)
            x, y = (c - a) / n * t, (d - b) / n * t
            p.append(part(s.ring([(a - x - y, b - y + x), (c + x - y, d + y + x), (c + x + y, d + y - x), (a - x + y, b - y - x)]), 0, z))
    wall([(-8.1, -.6), (-3.9, -2.3), (-4, -7.1), (3.2, -7.9), (5.8, -12.2), (8.7, -8.4), (18.4, -8.2)], 3.3)
    wall([(18.4, -8.2), (18.4, 27)], 3.3)
    wall([(-3.7, 13.6), (-3.1, 22.1), (-2.7, 27)], 3.8)
    p.append(part(s.ring([(-8.1, 9.6), (-7.2, 5.4), (-3.7, 5.4), (-3.7, 13.6), (-5.3, 13.1)]), 0, 3.4))   # the corner work
    o = [s.ring([(-13.3, -.3), (-8.2, -.3), (-3.9, -2.3), (-4, -7.1), (3.2, -7.9), (5.8, -12.2), (8.7, -8.4), (18.7, -8.2),
                 (18.7, 27), (-2.7, 27), (-3.7, 13.6), (-5.3, 13.1), (-8.1, 9.6), (-7.2, 5.4), (-8.2, 4.6), (-13.3, 4.6)])]
    # Its mark: the clock tower with its arched windows, the fort wall and a gable beside it.
    mark = ['####.......',
            '#..#.......',
            '#..#.......',
            '####.......',
            '####.......',
            '#..#.......',
            '#..#....#..',
            '####...###.',
            '#..#######.',
            '#..########',
            '#..########']
    return {'o': o, 'p': p, 'v': 80, 'g': mark}
