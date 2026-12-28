"""Nagi Museum of Contemporary Art, Nagi: a red box, a long low brick hall, a crescent and a cylinder on a mound.

By Arata Isozaki's office, 1994, reinforced concrete and steel (Agency for Cultural Affairs survey). The cylinder is the
gallery called Sun, set on a north-south axis; the crescent is Moon, its flat wall facing the harvest moon; the water
court in the hall is Earth. The red box is the town library. The outline is OpenStreetMap's, moved onto the national
aerial photograph where the two differ (the red box is shorter than mapped). No dimension is published. Estimated from photographs of the east side
and from the shadows in the aerial: the red box 13 m, the hall 5.5 m, the crescent 10.5 m, the cylinder 9.4 m across
with its top 13 m up on the mound. The cylinder is drawn level; the mound under it is drawn in three steps because it carries
it. The sculptures on the lawn and the low walls behind the hall are left out.
`along` runs east (93 degrees) towards the lawn and the road; `out` runs south.
"""
import math


def draw(h):
    s = h.site(93, 35.123944, 134.174944)
    moon = [(-18.1, -51.2), (-43, -72.5), (-39.2, -72.7), (-34.8, -72.2), (-30.5, -70.9), (-26.6, -68.9), (-23, -66.2),
            (-19.9, -63), (-17.5, -59.2), (-15.4, -54.5), (-14.6, -51.6)]
    r0, r1, w = -2, 18, 5.5
    p = [
        h.part(s.box(-26.4, -2.5, r0, r1), 0, 13),                       # the library
        h.part(s.box(-16, -9, 5, 12), 13, 16),                           # its roof light
        # The brick hall, open over two courts.
        h.part(s.box(-10.8, 0.1, -72.3, -29), 0, w),
        h.part(s.box(-10.8, 0.1, -21.5, -10), 0, w),
        h.part(s.box(-10.8, -9.3, -29, -21.5), 0, w),
        h.part(s.box(-1.2, 0.1, -29, -21.5), 0, w),
        h.part(s.box(-10.8, -9.8, -10, r0), 0, w),
        h.part(s.box(-1.2, 0.1, -10, r0), 0, w),
        h.part(s.box(-2.5, 0.5, r0, 15), 0, w),
        h.part(s.box(0.1, 3.4, -13.5, 4.5), 0, 3.4),                     # the glass entrance
        h.part(s.box(0.1, 4.2, -14.6, 5.7), 3.4, 3.8),
        h.part(s.ring(moon), 0, 10.5),
        h.part(s.ring([(-17, -57.3), (-10.8, -57.3), (-10.8, -52), (-15, -52)]), 0, 4),
        h.part(s.box(0.1, 4.6, -62.5, -56.5), 0, 4.2),                   # the way into the cylinder
    ]
    ca, y0, y1, r, base = 8.8, -65.5, -45.8, 4.7, 3.6
    for i, (ra, ro) in enumerate([(10.5, 17), (8, 14), (5.6, 11.4)]):
        ring = [(ca + ra * math.cos(math.pi * k / 14), -55.6 + ro * math.sin(math.pi * k / 14)) for k in range(28)]
        ring = [(max(a, .1), o) for a, o in ring]
        p.append(h.part(s.ring(ring), round(1.3 * i, 2), round(1.3 * (i + 1), 2)))
    n = 14
    for i in range(n):                                                   # the cylinder, in level slices
        z = -1 + 2 * (i + .5) / n
        c = r * math.sqrt(1 - z * z)
        p.append(h.part(s.box(ca - c, ca + c, y0, y1), round(base + 2 * r * i / n, 2), round(base + 2 * r * (i + 1) / n, 2)))
    o = [s.ring([(-26.4, r0), (-10.8, r0), (-10.8, -52), (-14.6, -51.6), (-18.1, -51.2)] + moon[1:9] + [(-10.8, -57.3), (-10.8, -72.3),
                (0.1, -72.3), (0.1, -62.5), (4.1, -62.5), (4.1, y0), (13.5, y0), (13.5, y1), (4.1, y1), (4.1, -56.5), (0.1, -56.5), (0.1, -14.6),
                (4.2, -14.6), (4.2, 5.7), (0.5, 5.7), (0.5, 15), (-2.5, 15), (-2.5, r1), (-26.4, r1)])]
    mark = ['####.......',
            '####.......',
            '####....##.',
            '####...####',
            '####...####',
            '########.##',
            '###########']
    return {'o': o, 'p': p, 'v': 295, 'g': mark}
