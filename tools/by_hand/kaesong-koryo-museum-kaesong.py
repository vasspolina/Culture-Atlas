"""Koryo Museum, Kaesong: the Songgyungwan, the Confucian academy of the Koryo capital (opened 992, on this site from
1089, burnt in 1592, rebuilt from 1602; a museum since 1987; no architect).

A walled compound on an axis that runs a few degrees west of north: the outer triple gate on its steps at the south,
a court with a long dormitory on either side (East and West), Myongryun Hall (the lecture hall) on a stone terrace
closing the court, a wall with the inner triple gate behind it, then the shrine court with Taesong Hall on its
terrace at the head and a long shrine hall on either side. Low service and exhibition buildings stand in a strip
along the west side. Every building is one storey of timber under a tiled roof; the two halls have hipped-and-gabled
roofs (drawn half-hipped, the nearest shape), the gates, dormitories and side shrines plain gables.

Sources: OpenStreetMap, which maps every building and wall of the compound by name (the museum is way 1097281033;
Myongryun Hall 1079083821, Taesong Hall 1079083818, the gates 1079083810 and 1097334157, the dormitories 1079083820
and 1079083822, the side shrines 1079083816 and relation 18281561); the museum's own painted site plan, which shows
the same layout ("Koryŏ Museum map.jpg", Wikimedia Commons); and Commons photographs: the outer gate from the
forecourt ("2016-10-16 entrance of Koryo Songgyungwan"), Myongryun Hall and both dormitories from the court (two
panoramas, "Koryo Museum - Panorama" and "Panorama of Koryo Museum in North Korea"), the hall from its corner
("Kaesong-Museum-Building-2014") and a dormitory from its end ("Songgyungwan 01"). Wikipedia (Songgyungwan) gives
the dates and no dimensions. Taesong Hall, the inner gate and the side shrines were seen only on the painted plan.

Every plan position is OpenStreetMap's, with each building squared to four corners. Every height is an estimate from
the photographs, by the people and the doors in them: walls 2.2 m, dormitories about 5.5 m to the ridge, the two
halls about 9.5 m above the ground on terraces of 1.4 m, the outer gate about 7.5 m with its steps.

The frame is at the record's pin, which lies about 35 m west of the outer gate, just outside the compound's
south-west corner. `along` runs east, with the gate's front; `out` runs south, towards the visitor, so every part
of the compound has a negative `out`. The points below are written as (metres east, metres north) of the pin.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def grow(pts, d):
        """A four-cornered ring pushed out (d > 0) or drawn in (d < 0) by d metres on every side."""
        cx, cy = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
        out = []
        for i, (x, y) in enumerate(pts):
            a, b = pts[i - 1], pts[(i + 1) % 4]
            ux, uy = x - a[0], y - a[1]
            vx, vy = x - b[0], y - b[1]
            lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
            out.append((x + d * (ux / lu + vx / lv), y + d * (uy / lu + vy / lv)))
        return out

    def wall(pts, top=2.2, w=0.4):
        """A wall along a line of points."""
        r = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            nx, ny = -(y1 - y0) / L * w, (x1 - x0) / L * w
            r.append(part(ring([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]), 0, top))
        return r

    p = []

    # The outer triple gate, on its flight of steps: three bays under one gable.
    GATE = [(34.4, -3.6), (46.3, -2.5), (47.0, -9.5), (35.1, -10.7)]
    p.append(part(ring([(33.6, -3.4), (47.0, -2.2), (48.3, -13.0), (34.6, -14.3)]), 0, 0.7))
    p.append(part(ring(grow(GATE, 0.6)), 0.7, 1.4))
    p.append(part(ring(grow(GATE, -1.2)), 1.4, 4.9))
    p.append(part(ring(GATE), 4.6, 7.5, 2.6, 'gabled'))

    # The dormitories either side of the first court.
    WEST = [(6.8, 22.5), (3.7, 51.1), (11.0, 51.9), (14.1, 23.3)]
    EAST = [(59.9, 27.4), (56.9, 58.6), (65.5, 59.4), (68.5, 28.2)]
    for r in (WEST, EAST):
        p.append(part(ring(r), 0, 5.6, 2.4, 'gabled'))

    # Myongryun Hall, the lecture hall, on its terrace at the head of the court; a small house either side of it.
    MYONG = [(21.9, 74.7), (42.6, 76.0), (43.5, 62.7), (22.8, 61.4)]
    # Taesong Hall, the shrine, on its terrace at the head of the second court.
    TAESONG = [(20.8, 127.0), (39.4, 128.2), (40.2, 114.7), (21.6, 113.6)]
    for r in (MYONG, TAESONG):
        p.append(part(ring(grow(r, 0.8)), 0, 1.4))
        p.append(part(ring(grow(r, -1.8)), 1.4, 5.3))
        p.append(part(ring(r), 4.9, 9.6, 4.3, 'half-hipped'))
    p.append(part(ring([(9.7, 70.2), (17.5, 70.7), (17.9, 64.9), (10.1, 64.4)]), 0, 4.6, 1.9, 'gabled'))
    p.append(part(ring([(46.5, 73.7), (54.1, 74.2), (54.5, 68.1), (46.9, 67.6)]), 0, 4.6, 1.9, 'gabled'))

    # The inner triple gate, in the wall between the two courts.
    INNER = [(36.9, 80.0), (28.0, 79.4), (27.7, 84.7), (36.6, 85.3)]
    p.append(part(ring(grow(INNER, -0.9)), 0, 3.6))
    p.append(part(ring(INNER), 3.3, 5.8, 2.3, 'gabled'))

    # The long shrine halls either side of the second court, and the small Kyesong shrine at the north-west.
    p.append(part(ring([(3.8, 79.4), (2.2, 115.7), (8.2, 116.0), (9.9, 80.0)]), 0, 5.6, 2.4, 'gabled'))
    p.append(part(ring([(53.9, 84.5), (52.2, 120.8), (59.4, 121.2), (61.1, 84.8)]), 0, 5.6, 2.4, 'gabled'))
    p.append(part(ring([(-15.9, 131.5), (-4.3, 132.2), (-3.9, 125.3), (-15.5, 124.7)]), 0, 5.0, 2.1, 'gabled'))

    # The low buildings of the west strip.
    for r in ([(-19.2, 51.4), (-7.7, 52.4), (-6.8, 43.0), (-18.5, 44.1)],
              [(-21.5, 68.0), (-22.7, 80.7), (-17.9, 81.1), (-16.8, 68.4)],
              [(-17.9, 81.1), (-7.5, 82.1), (-7.0, 76.5), (-17.5, 75.6)],
              [(-20.9, 84.1), (-21.3, 95.2), (-16.0, 95.4), (-15.7, 84.2)],
              [(-20.8, 97.5), (-21.3, 111.6), (-17.3, 111.7), (-16.8, 97.7)],
              [(-17.3, 111.7), (-14.3, 111.8), (-14.2, 106.5), (-17.1, 106.4)],
              [(-12.4, 108.2), (-1.6, 108.2), (-1.6, 103.1), (-12.4, 103.1)],
              [(-12.1, 114.4), (-3.2, 114.8), (-3.1, 111.3), (-11.9, 110.9)]):
        p.append(part(ring(r), 0, 4.2, 1.6, 'gabled'))

    # The walls: the front either side of the gate, the west and east sides, the wall between the courts, the north.
    for line in ([(47.1, -8.4), (74.1, -5.6), (67.5, 65.9), (61.7, 65.8), (61.1, 84.8)],
                 [(35.0, -9.9), (8.4, -13.3), (1.8, 39.0), (-18.4, 36.8), (-21.0, 63.3), (-21.5, 68.0)],
                 [(1.8, 39.0), (-0.7, 58.3), (5.7, 59.0), (3.8, 79.4)],
                 [(9.9, 80.0), (27.9, 81.9)],
                 [(36.8, 82.8), (53.9, 84.5)],
                 [(58.6, 121.1), (57.4, 141.9), (-18.4, 135.3), (-16.1, 113.2), (-21.3, 113.0), (-21.3, 111.6)]):
        p += wall(line)

    # The ground the compound covers: the line of its walls.
    o = ring([(8.4, -13.3), (35.1, -10.7), (47.0, -9.5), (74.1, -5.6), (67.5, 65.9), (61.7, 65.8), (61.1, 84.8),
              (59.4, 121.2), (57.4, 141.9), (-18.4, 135.3), (-16.1, 113.2), (-21.3, 113.0), (-22.7, 80.7),
              (-21.5, 68.0), (-18.4, 36.8), (1.8, 39.0)])
    # Its mark: Myongryun Hall, the roof with its upturned corners over a row of posts, on its terrace.
    mark = ['#.........#',
            '##.......##',
            '.#########.',
            '###########',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.',
            '###########']
    # Entered from the south, through the outer gate: the camera looks up the axis, a little west of north.
    return {'o': [o], 'p': p, 'v': 356, 'g': mark}
