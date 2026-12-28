"""The Australian National Maritime Museum, Darling Harbour, Sydney: white curved roofs in three steps, like sails, from over 25 m
on the street side down to the water, with a low vaulted aisle on the west and, on the wharf, the dark Waterfront Pavilion.

Architects (published): Philip Cox, Richardson Taylor & Partners, opened 1991; the pavilion by FJMT.
Published: the west side stands over 25 m high and the roof falls a long way to the east. Plan: OpenStreetMap's outline; the joints
between the three roofs, the cut-off ends and the pavilion's plan are off the aerial (Esri, six dates, which lean differently
and so show how the steps compare in height). Estimated, from those pictures and photographs from the north, the
south-west and the east: middle roof 17 m, lower roof 11.5 m, its low edge 4.5 m, west aisle 10.5 m, the depth of the open porch
at the south end, the pavilion's floor at 3.2 m and roof at 8 m. Each curve is drawn in sloping strips.
Left out: the ships, the lighthouse and lifeboat, the wharves, awnings, the plant and the trusses of the porch.
`along` runs east, `out` runs south, from 33.8692 S, 151.199 E. The pavilion has its own frame, along the wharf (north-east).
"""
import math

EAST, WEST = 90, 270


def line(pts):
    def f(x):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x <= x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return pts[-1][1]
    return f


def draw(h):
    s = h.site(90, -33.8692, 151.199)
    p = []

    def curve(x0, x1, n, top, north, south, thin=0):
        """A roof in n strips between the lines north(x) and south(x); thin: only the roof, that thick, for a porch."""
        for i in range(n):
            a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
            za, zb = top(a), top(b)
            lo, hi = round(min(za, zb), 2), round(max(za, zb), 2)
            q = h.part(s.ring([(a, north(a)), (b, north(b)), (b, south(b)), (a, south(a))]),
                       round(lo - thin, 2) if thin else 0, hi, round(hi - lo, 2), 'skillion')
            q[5] = EAST if za > zb else WEST
            p.append(q)

    def sail(x0, z0, x1, z1, bend=1.6):
        """High at x0, falling ever more steeply to x1."""
        return lambda x: z1 + (z0 - z1) * (1 - ((x - x0) / (x1 - x0)) ** bend)

    flat = lambda y: (lambda x: y)
    # The high roof on the street side, its south end cut off at a slant
    curve(-50.5, -30, 6, sail(-50.5, 26, -30, 17), flat(-34), line([(-50.5, 43), (-30, 61)]))
    # The middle roof: the hall, and the porch its south end makes over the entrance
    mid = sail(-30, 17, -16.5, 11.5)
    glass, edge = line([(-30, 69), (-6.5, 91)]), line([(-30, 79), (-6.2, 102.9)])
    curve(-30, -16.5, 4, mid, flat(-50), glass)
    curve(-30, -16.5, 4, mid, glass, edge, 0.8)
    # The lower roof, and its two wings down to the water
    low = sail(-16.5, 11.5, 16.2, 4.5, 1.9)
    curve(-16.5, -7, 3, low, flat(-63.5), glass)
    curve(-16.5, -6.2, 3, low, glass, edge, 0.8)
    curve(-7, 16.2, 6, low, flat(-63.7), line([(-7, -25.7), (16.2, -49)]))
    curve(-7, 16.2, 6, low, line([(-7, 40.5), (0.7, 50.6), (16.2, 64.3)]), line([(-7, 74.5), (16.2, 97)]))
    curve(-6.2, 16.2, 6, low, line([(-7, 74.5), (16.2, 97)]), line([(-6.2, 79.3), (16.2, 101.4)]), 0.8)
    # The vaulted aisle on the west
    curve(-64, -50.5, 4, lambda x: 3 + 7.5 * math.sqrt(1 - ((-50.5 - x) / 13.5) ** 2), flat(-41.5), flat(3.3))
    # Low rooms: the north-west and north plant, the entrance and shop front on the street
    p += [h.part(s.box(-60, -47.5, -53.5, -41.5), 0, 4.5), h.part(s.box(-50.5, -33, -36, -34), 0, 5),
          h.part(s.box(-30, -16.5, -59.8, -50), 0, 5.5), h.part(s.box(-60.2, -50.5, 22.2, 43), 0, 5),
          h.part(s.box(-52.6, -50.5, 3.3, 22.2), 0, 5),
          h.part(s.ring([(-55.7, 43), (-50.5, 43), (-30, 61), (-30, 69.4), (-35.5, 69.3), (-55.7, 48.9)]), 0, 5)]
    # The Waterfront Pavilion between the destroyer and the submarine: a dark box raised on the wharf, pinched in the middle
    w = h.site(45, -33.8692, 151.1996)
    hull = [(-34.5, -4), (-17, -3.2), (-8, -2.2), (-3, -0.2), (5, -0.2), (10, -2.6), (30, -3.5), (30, 4.8), (9, 5), (4, 3.6),
            (-1, 3), (-6, 4), (-12, 5.4), (-34.5, 5.2)]
    p += [h.part(w.ring(hull), 3.2, 8), h.part(w.box(-22, 28, 0.2, 2.8), 0, 3.2)]

    o = [(-55.7, 48.9), (-55.7, 43), (-60.2, 43), (-60.2, 22.2), (-52.6, 22.2), (-52.6, 3.3), (-64, 3.3), (-64, -41.5), (-60, -41.5), (-60, -53.5),
         (-47.5, -53.5), (-47.5, -36), (-33, -36), (-33, -34), (-30, -34), (-30, -59.8), (-16.5, -59.8), (-16.5, -63.6), (16.2, -63.7), (16.2, -49), (-7, -25.7),
         (-7, 40.5), (0.7, 50.6), (16.2, 64.3), (16.2, 101.4), (-6.2, 79.3), (-6.2, 102.9), (-30, 79), (-30, 69.4), (-35.5, 69.3)]
    # The stepped roofs from the north, high on the street side.
    mark = ['........##.',
            '......####.',
            '....######.',
            '...######..',
            '.....#####.',
            '...#######.',
            '.#########.',
            '...#######.',
            '.#########.',
            '###########',
            '#.#########']
    return {'o': [s.ring(o), w.ring(hull)], 'p': p, 'v': 205, 'g': mark}
