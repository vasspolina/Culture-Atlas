"""Museo Galería de Arte Mexiquense Torres Bicentenario, Toluca: two steel-clad towers that turn round each other over a
sunken ring of galleries (Guillermo Maya López, 2009 to 2010, by Spanish Wikipedia).

From photographs from the plaza, from the west road and from inside the ring (Flickr) and Esri World Imagery from above.
Published: 65 m (Wikipedia; OpenStreetMap has 60); the galleries lie below street level. Measured: the ring's outer circle and
its open middle are OpenStreetMap's, the stone drum with its glass roof, its opening to the east and the place of the two tops
are the aerial view's. In plan each tower is a hollow crescent: they stand north and south of the middle at the foot and
east and west of it at the top, a quarter turn. Estimated: how the towers narrow, read from the front photograph; the
drum (5.8 m), the terrace (3.4 m) and the red entrance block, scaled against the towers.
`along` runs east and `out` south, in metres from the record's pin of December 2026, 19.287567, -99.629371.
"""
import math


def draw(h):
    s = h.site(90, 19.287567, -99.629371)
    part = h.part
    C, IN, T = (20.5, -5.0), (21.4, -2.5), (21.0, -2.3)     # the outer circle, the open middle, the towers' axis

    def band(r0, c0, r1, c1, d0, d1, n=40):                 # between two circles that need not share a centre
        t = [math.radians(d0 + (d1 - d0) * i / n) for i in range(n + 1)]
        return s.ring([(c1[0] + r1 * math.cos(x), c1[1] + r1 * math.sin(x)) for x in t] +
                      [(c0[0] + r0 * math.cos(x), c0[1] + r0 * math.sin(x)) for x in reversed(t)])

    # The terrace on the ring: raised round the west, level with the plaza on the east.
    p = [part(band(22.7, C, 30.3, C, 48, 310), 0, 3.4), part(band(16.5, IN, 30.3, C, -50, 48, 16), 0, 0.6),
         part(band(29.9, C, 30.3, C, 100, 310), 3.4, 3.9)]
    # The stone drum: its outer and inner walls and the glass roof between them.
    p += [part(band(17.1, IN, 22.1, C, 48, 310), 0, 5.2), part(band(22.1, C, 22.7, C, 48, 310), 0, 5.8),
          part(band(16.5, IN, 17.1, IN, 48, 310), 0, 5.8)]
    # The red entrance block south of the towers, and the water monolith in the middle.
    p += [part(s.box(35.0, 40.0, 9.5, 19.0), 0, 4.4), part(s.circle(T[0], T[1], 0.9, 12), 0, 4.5)]

    # The towers, in level slices: the crescent turns clockwise and narrows as it climbs.
    def radius(t):
        k = ((0, 14.0), (0.14, 12.0), (0.28, 10.2), (0.43, 8.2), (0.57, 6.7), (0.75, 5.2), (1, 4.2))
        for (t0, r0), (t1, r1) in zip(k, k[1:]):
            if t <= t1:
                return r0 + (r1 - r0) * (t - t0) / (t1 - t0)
        return k[-1][1]

    N = 22
    for start, top in ((90, 61.0), (-90, 65.0)):            # the south foot, the north foot
        for i in range(N):
            z0, z1 = round(top * i / N, 2), round(top * (i + 1) / N, 2)
            t = (z0 + z1) / 2 / 65
            r = radius(t)
            mid = start + 90 * t
            p.append(part(s.arc(T[0], T[1], r * (0.70 - 0.2 * t), r, mid - 52, mid + 52, 8), z0, z1))
    o = [s.circle(C[0], C[1], 30.3, 48)]
    # Its mark: the two towers, joined above and parting to their feet, on the low ring.
    mark = ['.....##....',
            '....###....',
            '....###....',
            '....###....',
            '...##.##...',
            '...##.##...',
            '...#...#...',
            '..##...##..',
            '..##...##..',
            '.##.....##.',
            '###########']
    # Seen from the plaza on the east, where the towers read as one shaft on two legs: the camera looks west.
    return {'o': o, 'p': p, 'v': 270, 'g': mark}
