"""Camp de la Transportation, Saint-Laurent-du-Maroni: the walled convict camp by the Maroni river. A brick gate opens on a yard
with two administration buildings, the kitchen and chapel range on the river side, twelve prison blocks in two rows down
the central avenue (six of two storeys, six of one: the tourist office's leaflet), and along the south-east side the
disciplinary quarters, with their maritime court at the gate end and rows of cells.

The enclosure (235 by 120 m in the leaflet) and the footprints are OpenStreetMap's, from the French cadastre; the cell
rows, roofs and the buildings missing there were placed on the IGN's aerial photograph. Heights are estimates: the
blocks and the kitchen were scaled from photographs on Wikimedia Commons against their mapped lengths. That the three
pairs of blocks nearest the gate are the two-storey ones comes from those photographs and the length of their shadows. The
administration buildings, seen only from above and over the gate, are the least certain. Many cells have lost their
roofs and are drawn flat. Tents, sheds and the buildings outside the wall are left out.
Points are written (east, north) in metres from the anchor.
"""
import math


def draw(h):
    s = h.site(0, 5.5038165, -54.031974)
    part = h.part
    r = lambda pts: s.ring([(n, e) for e, n in pts])

    def bar(a, b, w0, w1, grow=0.0):
        """A strip along the line a to b, from w0 to w1 metres to its right."""
        d = math.hypot(b[0] - a[0], b[1] - a[1]); u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); v = (u[1], -u[0])
        q = lambda t, w: (a[0] + u[0] * t + v[0] * w, a[1] + u[1] * t + v[1] * w)
        return r([q(-grow, w0), q(d + grow, w0), q(d + grow, w1), q(-grow, w1)])

    p = []
    # The enclosure wall, open at the gate.
    N, E, S1, S, W = (48.4, 124.3), (149.2, 51.4), (66.7, -62.7), (0.6, -143.5), (-98.4, -71.3)
    for a, b in ((N, (86.4, 96.8)), ((91.4, 93.2), E), (E, S1), (S1, S), (S, W), (W, N)):
        p.append(part(bar(a, b, 0, 0.8), 0, 4.2))
    # The wall that shuts off the disciplinary quarters, and the one between their two yards.
    p.append(part(bar((110.8, 55.0), (80.9, 13.7), 0, 0.7), 0, 4.2))
    p.append(part(bar((57.2, -19.1), (-22.1, -127.2), 0, 0.7), 0, 4.2))
    p.append(part(bar((123.5, 53.5), (92.0, 9.5), 0, 0.6), 0, 3.6))
    # The gate: two brick piers and the arch between them.
    p += [part(bar((85.4, 97.4), (86.8, 96.4), -0.5, 1.3), 0, 6.2),
          part(bar((91.0, 93.4), (92.4, 92.4), -0.5, 1.3), 0, 6.2),
          part(bar((86.8, 96.4), (91.0, 93.4), -0.1, 0.9), 3.9, 5.4)]
    # The prison blocks: each a long room (or two, one above the other) under a wide roof on posts.
    double = [((1.2, 23.5), (22.0, 7.7)), ((29.9, 1.7), (50.6, -14.2)), ((-13.0, 4.7), (7.8, -11.2)),
              ((15.7, -17.2), (36.4, -33.0)), ((-27.7, -14.9), (-6.9, -30.8)), ((1.1, -36.8), (21.7, -52.6))]
    single = [((-45.5, -38.6), (-24.7, -54.5)), ((-16.7, -60.6), (3.9, -76.3)), ((-59.1, -56.6), (-38.2, -72.5)),
              ((-30.2, -78.6), (-9.6, -94.2)), ((-72.4, -74.3), (-51.5, -90.3)), ((-43.5, -96.4), (-23.0, -112.0))]
    for blocks, eave, top in ((double, 6.6, 9.6), (single, 3.8, 6.8)):
        for a, b in blocks:
            p.append(part(bar(a, b, -9.0, 0), 0, eave))
            p.append(part(bar(a, b, -10.6, 1.6, 1.4), eave, top, top - eave - 0.2, 'half-hipped'))
    # The administration buildings either side of the avenue, inside the gate.
    p += [part(r([(68.1, 69.2), (60.0, 75.3), (75.9, 96.1), (83.7, 90.0)]), 0, 9.4, 3.0, 'gabled'),
          part(r([(99.2, 78.3), (91.5, 84.1), (75.9, 63.3), (83.4, 57.7)]), 0, 9.4, 3.0, 'half-hipped')]
    # The kitchen and chapel range on the river side: a taller middle with a vented ridge and a chimney.
    a, b = (13.7, 52.2), (34.8, 81.0)
    mid = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    p += [part(bar(a, mid(0.27), -8.6, 0), 0, 7.0, 3.0, 'gabled'),
          part(bar(mid(0.27), mid(0.73), -9.6, 0.4), 0, 8.4, 3.8, 'gabled'),
          part(bar(mid(0.73), b, -8.6, 0), 0, 7.0, 3.0, 'gabled'),
          part(bar(mid(0.39), mid(0.61), -6.0, -3.2), 7.4, 9.4, 0.7, 'gabled'),
          part(bar(mid(0.70), mid(0.72), -3.2, -2.4), 5.0, 10.9)]
    # Wash-houses and latrines along the river wall.
    p += [part(r([(-12.1, 39.6), (-17.8, 31.8), (-13.8, 28.8), (-8.0, 36.5)]), 0, 3.8, 1.0, 'gabled'),
          part(r([(-62.6, -33.8), (-58.2, -37.2), (-50.6, -27.0), (-55.0, -23.6)]), 0, 3.8, 1.0, 'gabled')]
    # The disciplinary quarters: the court at the gate end, the ranges between the yards, the rows of cells.
    p += [part(r([(140.5, 41.3), (145.1, 47.8), (114.8, 70.8), (110.0, 64.2)]), 0, 7.2, 2.6, 'gabled'),
          part(r([(57.2, -19.1), (62.1, -22.8), (80.6, 2.6), (75.6, 6.2)]), 0, 5.8, 1.6, 'gabled'),
          part(r([(80.9, 13.7), (101.7, -2.0), (96.3, -9.3), (75.6, 6.2)]), 0, 6.4, 2.0, 'gabled'),
          part(r([(77.9, -34.8), (83.1, -38.7), (106.7, -5.8), (101.7, -2.0)]), 0, 5.8, 1.6, 'gabled'),
          part(bar((106.0, 49.0), (80.9, 14.4), -4.0, 0), 0, 3.6),
          part(bar((128.0, 23.2), (107.5, -5.0), 0.8, 4.4), 0, 3.6),
          part(bar((44.0, -37.4), (-13.0, -114.8), -4.6, 0), 0, 3.8),
          part(bar((62.6, -67.7), (13.0, -128.4), 0, 4.0), 0, 3.8),
          part(r([(-16.0, -127.0), (-1.0, -138.4), (3.2, -132.6), (-11.6, -121.6)]), 0, 4.6)]
    outline = r([N, E, S1, S, W])
    # The gate: two piers and the arch, the prison blocks beyond.
    mark = ['.##.....##.',
            '.#########.',
            '.#########.',
            '.##.....##.',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###']
    return {'o': [outline], 'p': p, 'v': 217, 'g': mark}
