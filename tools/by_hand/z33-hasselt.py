"""Z33, house for contemporary art, design and architecture, Bonnefantenstraat 1, Hasselt, on the site of the old
beguinage (Begijnhof, houses from 1707 on).

Three buildings stand for it here, end to end along the west edge of the beguinage and its east row:
- Vleugel 19, Francesca Torzo's wing (competition 2012, opened 2019 to 2020): a long, nearly blind wall of red
  diamond-shaped hand-made bricks along the street, flat-topped, with an arm turning east at its north end towards the
  garden; three floors inside over a basement.
- Vleugel 58, the 1958 exhibition building (Paul Schellekens) north of it: brick, a cornice a little above the new
  wing's top, a long glazed roof light on its north half, a barrel roof light where it meets the new wing, a chimney
  at its north end, and a low one-storey wing beyond.
- The east row of the beguinage houses, two storeys under a pitched roof, in a long chevron across the court (the
  other rows were lost in 1944; the church is a ruin).
The city's panorama tower and the church ruin in the court are not drawn: they are not Z33's.

Sources: OpenStreetMap outlines (ways 1085901189 "Z33", 820180631 "Z33 Kunstcentrum", 820180646 "Begijnhof"), the
architect's street and garden elevations and long sections (published on metalocus.es, 2020), Gion von Albertini's
photograph of the red wall beside Vleugel 58, and a Commons photograph of the east row (Begijnhof_Hasselt_3.jpg).
Published: the volumes, 12,600 m3 for Vleugel 19 and 11,935 m3 for Vleugel 58. Estimated from the elevations scaled
on the mapped lengths and from those volumes: the red wing 12.5 m, Vleugel 58's cornice 13 m, its roof light 14.3 m,
the barrel 14.8 m, the chimney 16.5 m, the low north wing 6 m; the beguinage row 7.5 m to the eaves, 12 m to the ridge.
Positions are the mapped outlines, which match the elevations' sequence (red wing, Vleugel 58, low wing).

The frame is set at the pin with bearing 0: `along` runs north, `out` runs east, in metres. The street (Bonnefantenstraat)
runs along out = -10; the pin stands inside the red wing.
"""

TORZO = 12.5
W58 = 13.0

RED = [(32.2, -8.8), (17.0, -9.4), (13.9, -9.5), (14.0, -8.5), (-13.3, -7.1), (-26.7, -4.8), (-22.6, 0.6), (-22.0, 2.0), (-14.1, 1.6), (-13.5, 8.4), (13.3, 7.1), (13.4, 11.1), (20.9, 11.3), (20.7, 27.5), (32.2, 27.7), (32.2, 25.6), (31.3, 25.6), (31.7, 11.9), (31.8, 7.4)]
W58_MAIN = [(32.2, -8.8), (31.8, 7.4), (31.7, 11.9), (48.6, 12.2), (62.7, 15.4), (64.4, 15.8), (71.0, 17.5),
            (71.0, -9.5), (65.5, -9.7), (52.8, -10.1), (34.7, -9.0)]
W58_LOW = [(71.0, -9.5), (71.0, 17.5), (74.2, 18.3), (74.7, 16.3), (77.3, 6.5), (79.4, -1.6), (81.7, -1.1),
           (81.8, -9.1), (73.6, -9.4)]
# The beguinage's east row, as mapped: two arms meeting at a point in the east.
ROW = [(28.2, 125.9), (24.1, 125.1), (-13.9, 69.8), (-8.5, 66.2), (22.8, 111.9), (21.9, 112.6), (26.4, 116.4),
       (50.7, 80.6), (66.3, 57.6), (71.5, 61.0)]


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # Vleugel 19: the red wing, flat to its top.
    p.append(part(s.ring(RED), 0, TORZO))
    # Vleugel 58: the main block, its low north wing, the roof light, the barrel and the chimney.
    p.append(part(s.ring(W58_MAIN), 0, W58))
    p.append(part(s.ring(W58_LOW), 0, 6.0))
    p.append(part(s.box(48, 68, -7, 12), W58, 14.3))
    p.append(part(s.box(33.5, 43, -3, 8), W58, 14.8, 1.8, 'round'))
    p.append(part(s.box(69, 71, -9.4, -7.4), 0, 16.5))
    # The beguinage row: each arm a long house under a pitched roof, from the mapped corners.
    for a, b, c in (((-8.5, 66.2), (-13.9, 69.8), (24.6, 125.5)), ((71.5, 61.0), (66.3, 57.6), (24.6, 125.5))):
        p.append(row_arm(h, s, a, b, c))
    o = [s.ring(RED), s.ring(W58_MAIN), s.ring(W58_LOW), s.ring(ROW)]
    g = [
        '...........',
        '......#####',
        '......#...#',
        '#######...#',
        '#.....#...#',
        '#.....#####',
        '#.....##.##',
        '#.....#####',
        '#.##..#####',
        '#.##..#####',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 70, 'g': g}


def row_arm(h, s, a, b, apex):
    """A long two-storey house from its two near corners (along, out) to the apex of the chevron."""
    import math
    # direction of the arm, from the middle of the near end to the apex
    ma, mo = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    da, do = apex[0] - ma, apex[1] - mo
    length = math.hypot(da, do)
    ua, uo = da / length, do / length          # along the arm
    va, vo = -uo, ua                           # across it
    half = math.hypot(a[0] - b[0], a[1] - b[1]) / 2
    pts = [(ma + va * half, mo + vo * half), (ma - va * half, mo - vo * half),
           (ma - va * half + ua * length, mo - vo * half + uo * length),
           (ma + va * half + ua * length, mo + vo * half + uo * length)]
    return h.part(s.ring(pts), 0, 12.0, 4.5, 'gabled')
