"""House of Music Hungary (Magyar Zene Háza), City Park, Budapest (Sou Fujimoto Architects, opened January 2022).

One round, gently domed white roof, about 80 m across, pierced by nearly a hundred openings and scalloped at the edge where
trees stand; under it a glass-walled hall to the east and north, and an open terrace on columns to the west and south-west.

Sources: OpenStreetMap way 759007872 for the place and the size (74 x 77 m); an Esri World Imagery view from above, from
which the roof's edge, its raised middle and its 27 largest openings are traced (moved 4 m south to sit on the mapped
outline); three aerial photographs published by Metropolis magazine (from the south-west, the south-east and the
north-west). Published: the roof's diameter (about 80 m) and the tallest glass panels (almost 12 m).
Estimated: the roof's edge at 10.8 to 12.3 m and its crown at 15.4 m, the line of the glass wall, the columns' places.
The small skylights are left out. `along` runs north and `out` runs east from the pin.
"""
import math


def smooth(pts, n=3):
    """A closed curve through the points."""
    out, m = [], len(pts)
    for i in range(m):
        a, b, c, d = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                                    + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out


def draw(h):
    s = h.site(0)
    part = h.part

    def m(px, py):      # a point of the aerial view (900 px = 120 m) as (north, east) of the pin
        return ((450 - py) * 0.13333 - 4, (px - 450) * 0.13333 + 0.5)

    edge = [m(*q) for q in (
        (460, 127), (530, 135), (600, 168), (660, 222), (700, 280), (730, 340), (744, 400), (738, 460), (722, 520), (690, 580),
        (645, 640), (590, 685), (545, 711), (522, 712), (522, 682), (505, 655), (475, 641), (447, 652), (434, 690), (410, 686),
        (380, 680), (354, 692), (344, 712), (310, 697), (255, 660), (249, 635), (236, 612), (212, 603), (195, 592), (185, 570),
        (165, 515), (152, 455), (148, 390), (156, 330), (166, 292), (195, 288), (213, 268), (213, 240), (240, 210), (300, 167),
        (380, 136))]
    holes = [(327, 275, 24, 32), (249, 375, 24, 33), (270, 273, 27, 24), (422, 236, 21, 18), (493, 240, 20, 16),
             (343, 594, 22, 25), (243, 460, 20, 26), (238, 533, 14, 22), (202, 350, 14, 16), (189, 438, 13, 18),
             (667, 434, 30, 20), (647, 490, 27, 19), (616, 549, 18, 20), (637, 305, 15, 18), (696, 397, 13, 14),
             (612, 285, 11, 14), (281, 537, 13, 18), (262, 322, 17, 13), (325, 667, 17, 13), (291, 631, 16, 14),
             (540, 620, 15, 13), (296, 210, 17, 12), (438, 181, 13, 11), (503, 199, 11, 10), (680, 314, 8, 12), (393, 655, 11, 17)]
    cut = [s.ring([m(x + a * math.cos(i * math.pi / 7), y + b * math.sin(i * math.pi / 7)) for i in range(14)])
           for x, y, a, b in holes]
    cut.append(s.ring(smooth([m(*q) for q in ((378, 590), (400, 568), (430, 562), (465, 568), (480, 595), (465, 622), (435, 627),
                                              (405, 612), (385, 612))], 2)))
    crown = [m(*q) for q in ((365, 262), (450, 264), (540, 266), (610, 305), (636, 370), (628, 450), (605, 535), (570, 580),
                             (515, 582), (478, 556), (420, 555), (350, 545), (310, 490), (285, 410), (305, 360), (345, 300))]

    def scaled(ring, f):
        return [(-4 + (a + 4) * f + 4 * (1 - f), o * f) for a, o in ring]

    p = []
    # The glass hall, east and north of the middle, and the round-ended rooms that reach west behind it.
    glass = [(33, 3), (31, 14), (24, 24), (13, 31), (1, 33), (-12, 31), (-22, 24), (-29, 14), (-27, 8), (-18, 3), (-15, -8),
             (-10, -17), (0, -20), (10, -18), (18, -14), (27, -8)]
    p.append(part(s.ring(smooth(glass)), 0, 10.8))
    # The columns of the open side.
    for a, o in ((22, -21), (12, -28), (1, -31), (-10, -29), (-19, -22), (-25, -13), (-24, -3), (-31, -13)):
        p.append(part(s.circle(a, o, 0.45, 8), 0, 10.8))
    # The roof: the pierced sheet, a second one a little smaller, and the unpierced crown over the hall in two steps.
    p.append([[s.ring(smooth(edge, 2))] + cut, 10.8, 12.3, 0, '', None, 0])
    p.append([[s.ring(smooth(scaled(edge, 0.94), 2))] + cut, 12.3, 13.4, 0, '', None, 0])
    p.append(part(s.ring(smooth(crown)), 13.4, 14.5))
    p.append(part(s.ring(smooth([(a * 0.72, 1 + (o - 1) * 0.72) for a, o in crown])), 14.5, 15.4))
    mark = ['...#####...',
            '.#########.',
            '##.##.##.##',
            '###########',
            '#.##.##.###',
            '.#########.',
            '..#..#####.',
            '..#..#####.',
            '..#..#####.']
    # Seen from the south-east, as in the aerial with the castle behind: the glass hall right, the open terrace left.
    return {'o': [s.ring(edge)], 'p': p, 'v': 325, 'g': mark}
