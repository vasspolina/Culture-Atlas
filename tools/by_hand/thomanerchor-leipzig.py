"""Thomaskirche, Thomaskirchhof, Leipzig: the church of the Thomanerchor (hall church 1482-1496; tower 1702; west front
by Constantin Lipsius, 1880s).

The record is the boys' choir, whose office is at Hillerstrasse 8; its pin, and the building it stands for, is the
Thomaskirche, where the choir sings the motets. OpenStreetMap maps the church well (building relation 2168005: the
outline with its buttresses and some 30 parts), and its outline and most of its parts are kept here as mapped, in metres.
Published (German Wikipedia): total length 76 m, nave 50 by 25 m and 18 m high inside, a gabled roof pitched at 63 degrees
with its ridge at 45 m, the tower 68 m. From photographs (Wikimedia Commons, "Saint Thomas church in Leipzig (18).jpg",
from the east, and "2026-06-04 Thomaskirche Leipzig aussen 01.jpg", from the north-east), scaled to those heights and
estimated: the tower's square shaft to about 32 m, its octagon to 49 m, the gallery, a short upper octagon, the dome
and the lantern; the chancel's eaves at about 15 m and its ridge at about 24 m (OpenStreetMap has 21 m). The tower
stands on the south side where the nave meets the chancel; OpenStreetMap draws it as two overlapping prisms, so it is
drawn again here. `along` runs east along the church's axis (bearing 83) from the pin, which lies in the nave; `out`
runs south. The nave spans along -30 to 12, out -14.8 to 13.
"""
import math


def draw(h):
    s = h.site(83)
    part = h.part
    p = []

    def poly(pts):
        return s.ring(pts)

    def octagon(a, o, apothem):
        r = apothem / math.cos(math.pi / 8)
        return s.ring([(a + r * math.cos(math.pi / 8 + i * math.pi / 4), o + r * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)])

    # The nave: one hall under the steep gabled roof, eaves at 18 m, ridge at 45 m.
    p.append(part(s.box(-30.0, 12.0, -14.8, 13.0), 0, 45.0, 27.0, 'gabled'))
    # The west front: the porch with its cross gable and the two lean-tos beside it.
    p.append(part(s.box(-36.6, -30.0, -6.4, 4.1), 0, 25.0, 8.0, 'gabled'))
    p.append(part(s.box(-35.2, -30.0, -8.1, -6.4), 0, 15.0, 3.0, 'skillion'))
    p.append(part(s.box(-35.2, -30.0, 4.1, 5.8), 0, 15.0, 3.0, 'skillion'))
    # The corner buttresses of the nave and their pinnacles, as mapped.
    for a0, a1, o0, o1 in ((-30.0, -27.6, -14.8, -10.7), (-29.9, -27.6, 8.9, 13.0), (9.6, 11.9, -14.8, -10.8)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 27.0, 1.0, 'gabled'))
    for a, o in ((-28.8, -13.6), (-28.8, 11.9), (10.8, -13.7)):
        p.append(part(poly([(a - 1.1, o), (a, o - 1.1), (a + 1.1, o), (a, o + 1.1)]), 0, 36.0, 5.0, 'pyramidal'))
    # The side porches, north and south of the nave.
    for o0, o1 in ((-18.7, -14.8), (13.0, 16.9)):
        p.append(part(s.box(-14.3, -8.2, o0, o1), 0, 4.0))
        p.append(part(s.box(-12.8, -9.8, o0, o1), 0, 7.0, 3.0, 'gabled'))
    # The chancel and its apse: lower than the nave, a steep roof from about 15 m to 24 m.
    p.append(part(s.box(12.0, 37.5, -6.3, 3.3), 0, 24.0, 9.0, 'gabled'))
    p.append(part(poly([(42.5, 0.4), (42.5, -3.4), (39.5, -6.4), (35.4, -6.3), (32.6, -3.3), (32.6, 0.5), (35.5, 3.3),
                        (39.6, 3.3)]), 0, 24.0, 9.0, 'pyramidal'))
    # North of the chancel: the block at the nave's corner, and the sacristy annexes with their small gables.
    p.append(part(s.box(12.0, 22.0, -14.9, -1.5), 0, 21.0, 8.0, 'gabled'))
    for a0, a1 in ((22.0, 26.0), (26.0, 30.0), (30.0, 36.0)):
        p.append(part(s.box(a0, a1, -12.4 if a1 < 31 else -14.9, -6.4), 0, 13.0, 4.0, 'gabled'))
    p.append(part(s.box(22.0, 30.0, -14.0, -12.4), 0, 6.0, 2.0, 'skillion'))
    # South of the chancel, east of the tower: three small gabled annexes.
    for a0, a1 in ((22.5, 26.3), (26.7, 31.8), (32.2, 36.3)):
        p.append(part(s.box(a0, a1, 3.4, 10.7), 0, 13.0, 4.0, 'gabled'))
    # The tower: a square shaft to 32 m, the octagon to 49 m, the gallery, the upper octagon, the dome and the lantern.
    ta, to = 17.25, 8.2
    p.append(part(s.box(12.0, 22.5, 2.6, 13.8), 0, 32.0))
    p.append(part(s.box(11.6, 22.9, 2.2, 14.2), 31.0, 32.4, 1.4, 'hipped'))
    p.append(part(octagon(ta, to, 4.8), 32.4, 49.0))
    p.append(part(octagon(ta, to, 5.4), 49.0, 50.4))
    p.append(part(octagon(ta, to, 4.4), 50.4, 55.0))
    p.append(part(octagon(ta, to, 4.3), 55.0, 59.5, 4.5, 'dome'))
    p.append(part(octagon(ta, to, 1.9), 59.5, 64.0))
    p.append(part(octagon(ta, to, 2.0), 64.0, 65.8, 1.8, 'dome'))
    p.append(part(octagon(ta, to, 0.35), 65.8, 68.0, 2.2, 'cone'))
    # The ground the church covers, as OpenStreetMap outlines it with its buttresses, in metres along and out.
    outline = [(11.9, -14.8), (12.0, -15.3), (14.7, -15.4), (14.7, -14.9), (18.0, -14.8), (18.0, -15.7), (21.9, -15.7),
               (22.0, -14.0), (25.4, -14.0), (25.4, -14.9), (26.2, -14.9), (26.1, -14.0), (30.0, -14.0), (30.0, -14.9),
               (36.0, -14.9), (36.0, -8.0), (36.7, -8.0), (36.7, -6.4), (38.7, -6.4), (39.2, -8.2), (40.4, -7.8),
               (39.9, -6.1), (42.1, -3.9), (43.8, -4.8), (44.3, -3.8), (42.6, -2.9), (42.6, -0.3), (44.4, 0.3), (44.0, 1.4),
               (42.1, 0.8), (40.3, 2.8), (41.2, 4.3), (40.1, 5.0), (39.3, 3.4), (36.9, 3.4), (36.9, 5.2), (36.2, 5.2),
               (36.3, 8.8), (37.9, 8.8), (37.9, 10.0), (36.5, 10.0), (36.3, 11.9), (35.0, 11.9), (35.0, 10.6), (32.5, 10.6),
               (32.5, 12.2), (31.3, 12.2), (31.3, 10.6), (27.1, 10.7), (27.1, 12.2), (26.0, 12.2), (25.9, 10.7), (22.9, 10.8),
               (22.5, 13.8), (12.6, 13.8), (12.6, 14.7), (11.3, 14.7), (11.3, 13.0), (7.2, 13.0), (7.2, 14.6), (6.0, 14.6),
               (6.0, 13.0), (2.1, 13.0), (2.1, 14.5), (0.8, 14.5), (0.8, 13.0), (-3.2, 13.0), (-3.2, 14.4), (-4.4, 14.4),
               (-4.4, 13.0), (-8.2, 13.0), (-8.2, 16.9), (-14.3, 16.9), (-14.3, 13.0), (-18.6, 13.0), (-18.6, 14.3),
               (-19.8, 14.3), (-19.8, 13.0), (-23.7, 13.0), (-23.7, 14.2), (-25.4, 14.2), (-26.1, 14.9), (-25.7, 15.5),
               (-27.8, 15.1), (-28.0, 15.7), (-28.5, 15.5), (-28.3, 14.9), (-28.9, 14.2), (-30.4, 14.2), (-30.4, 13.0),
               (-32.5, 13.0), (-32.6, 5.7), (-34.6, 6.4), (-35.2, 5.2), (-36.6, 5.2), (-36.6, 4.0), (-37.8, 4.0),
               (-37.8, 2.9), (-36.9, 2.9), (-36.9, 2.5), (-37.4, 2.5), (-37.4, -5.0), (-37.0, -5.3), (-37.8, -5.3),
               (-37.8, -6.4), (-36.5, -6.4), (-36.5, -7.5), (-35.2, -7.5), (-35.2, -8.1), (-34.5, -8.7), (-32.6, -8.1),
               (-32.6, -14.8), (-29.9, -14.8), (-30.1, -15.1), (-29.2, -16.0), (-28.7, -15.5), (-27.9, -16.3), (-28.1, -17.0),
               (-27.3, -17.3), (-27.0, -16.8), (-26.0, -16.7), (-25.7, -17.2), (-25.0, -16.9), (-25.2, -16.4),
               (-23.4, -15.1), (-23.6, -14.8), (-20.1, -14.8), (-19.4, -15.5), (-18.5, -14.8), (-15.0, -14.8),
               (-14.3, -15.4), (-14.3, -18.1), (-14.8, -18.5), (-14.2, -19.2), (-13.8, -18.8), (-8.8, -18.8), (-8.3, -19.2),
               (-7.8, -18.6), (-8.3, -18.1), (-8.2, -15.2), (-7.7, -14.9), (-4.3, -14.9), (-3.4, -15.5), (-2.7, -14.9),
               (1.1, -14.9), (1.8, -15.3), (2.6, -14.9), (6.4, -14.9), (7.1, -15.3), (7.9, -14.9)]
    # Its mark: the view from the east, the domed tower beside the nave's steep gable.
    mark = ['.#.........',
            '###........',
            '###........',
            '###........',
            '###....#...',
            '###...###..',
            '###..#####.',
            '###.#######',
            '###########',
            '###########',
            '###########']
    # From the south-east, as in the photographs from the Dittrichring: the apse, the tower and the long south roof.
    return {'o': [s.ring(outline)], 'p': p, 'v': 305, 'g': mark}
