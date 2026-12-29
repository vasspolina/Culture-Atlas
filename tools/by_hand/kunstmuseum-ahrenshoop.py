"""Kunstmuseum Ahrenshoop, Weg zum Hohen Ufer 36: five small windowless houses clad in folded brass sheet, set at angles to one another round a low
flat-roofed hall, each with a steep roof cut off flat at the top and a low upright lantern on it, after the thatched cottages of the place.
Staab Architekten, opened in 2013.

Measured: plan of the walls and of the roof tops, the open LoD2 building model, which agrees with the state's 20 cm aerial (OpenStreetMap's
outline is up to 3 m off); heights above the ground, the state's open 1 m lidar (tops of the lanterns 8.6 to 9.9 m, hall 3.7).
Worked out from a street photograph: eaves 4.1 m, height of the lanterns 0.8 m.
Seen: the street side with the forecourt, and the garden side. Left out: the fold lines of the sheet, doors and roof lights.

`along` runs east, `out` runs south, both from the pin.
"""
import math


def draw(h):
    s = h.site(90, 54.3751, 12.415921)
    r, part = s.ring, h.part
    hall = [(2.1, 5.2), (-6.3, 3.9), (-7.8, 13.6), (-11.3, 12.6), (-7.9, -0.5), (-14.2, -2.2), (-14.0, -3.8), (-6.1, -2.5), (-3.7, -16.6),
            (-2.1, -16.3), (-2.4, -12.9), (8.9, -11.6), (10.3, -7.2), (0.7, -4.2), (3.5, 4.7)]
    p = [part(r(hall), 0, 3.7)]
    # each house: corners of the walls, corners of the roof top in the same order, height
    houses = [([(-6.1, -2.5), (-3.7, -16.6), (-11.7, -17.9), (-14.0, -3.8)], [(-8.1, -5.2), (-6.5, -14.6), (-9.7, -15.2), (-11.2, -5.7)], 8.7),
              ([(-0.7, 23.2), (-9.1, 21.9), (-6.3, 3.9), (2.1, 5.2)], [(-2.9, 20.3), (-6.2, 19.8), (-4.2, 6.8), (-0.9, 7.3)], 9.4),
              ([(10.5, -11.5), (11.4, -19.8), (-1.6, -21.2), (-2.4, -12.9)], [(8.3, -14.3), (8.7, -17.6), (0.6, -18.5), (0.3, -15.1)], 8.6),
              ([(-15.8, -2.7), (-19.7, 12.0), (-11.7, 14.1), (-7.9, -0.5)], [(-14.0, 0.4), (-16.7, 10.2), (-13.5, 11.1), (-10.9, 1.2)], 8.7),
              ([(3.5, 4.7), (20.0, -0.5), (17.2, -9.4), (0.7, -4.2)], [(5.3, 1.2), (16.5, -2.3), (15.4, -5.9), (4.2, -2.3)], 9.9)]
    for wall, top, z in houses:
        ca, co = sum(q[0] for q in wall) / 4, sum(q[1] for q in wall) / 4
        for i in range(4):
            a, b, c, d = wall[i], wall[(i + 1) % 4], top[(i + 1) % 4], top[i]
            n = (b[1] - a[1], a[0] - b[0])
            if n[0] * (a[0] - ca) + n[1] * (a[1] - co) < 0:
                n = (-n[0], -n[1])
            q = part(r([a, b, c, d]), 0, z - 0.8, z - 4.9, 'skillion')
            q[5] = round(90 + math.degrees(math.atan2(n[1], n[0])), 1) % 360
            p.append(q)
        p.append(part(r(top), 0, z))
    mark = ['...###.....',
            '..#####....',
            '..#####.###',
            '.######.###',
            '.##########',
            '###########',
            '#####.#####',
            '#####.#####',
            '#####.#####']
    o = [r([(-14.0, -3.8), (-11.7, -17.9), (-3.7, -16.6), (-2.1, -16.3), (-1.6, -21.2), (11.4, -19.8), (10.5, -11.5), (8.9, -11.6), (10.3, -7.2),
            (17.2, -9.4), (20.0, -0.5), (3.5, 4.7), (2.1, 5.2), (-0.7, 23.2), (-9.1, 21.9), (-7.8, 13.6), (-11.7, 14.1), (-19.7, 12.0), (-15.8, -2.7),
            (-14.2, -2.2)])]
    # From the street, across the forecourt.
    return {'o': o, 'p': p, 'v': 255, 'g': mark}
