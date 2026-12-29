"""Schloss Herberstein, on its rock in a bend of the Feistritz gorge.

The arcaded court with two capped towers at the gate, the hall wing with its clock turret, the ranges round a second small
court behind it, the north-west tower and the old range at the western tip. Measured, from Austria's open 1 m laser surface
model (BEV, ALS DSM 2023), counted from 398.5 m, about the foot of the outer walls, 4 to 5 m under the court and the
forecourt: court ranges 13.5 to 15.3, hall ridge 22.2, south range 22.9, north-west tower 27.3 in the model, gate towers 20.3
below their lanterns. Outside, the rock drops up to 30 m to the river on the north, which a flat map cannot show. Plan:
OpenStreetMap's outline, which fits the model. From photographs (steiermark.com, herberstein.co.at, graz.net): the
lanterns and onion caps, the clock turret, where the tower walls end, and the two storeys of arcades on the hall side of
the court, all estimates in height; the arcades on the other sides, dormers and gate surround are not drawn. The roofed
wall that climbs east from the gate, the house beside the forecourt and the farm by the garden are left out.
`along` runs east to the gate, `out` south.
"""
import math


def draw(h):
    B = 90
    s = h.site(B, 47.214561, 15.810360)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def plane(pts, base, top, drop, a, o):
        """A sloping roof piece: `top` at its high side, falling by `drop` toward (a, o)."""
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    court = [(12.7, -8.4), (13.2, 14.8), (32.8, 9.8), (46.3, 5.4), (42, -18.5), (20.3, -9.4)]
    small = [(-25.8, -4.3), (-10, .7), (-9.5, -7), (-25.5, -7.5)]
    add([(12.5, -9), (20.3, -10), (43, -19), (47.3, 6), (32.8, 10.8), (13.1, 15.5)], 0, 3.8)     # the court's floor
    # The hall block with its small court.
    add([(-55.2, 4.2), (-52, -8.6), (-44, -9.5), (-43.6, -16.4), (7.8, -14.5), (8.8, -14), (8.8, 20.8), (-.4, 25.1), (-12.5, 20.3), (-11.5, 16.5)], 0, 15.2)
    p[-1][0].append(s.ring(small))
    add([(-52, -8.8), (-34, -9), (-34, -1), (-46, -3)], 15.2, 17.2)
    # South range: ridge slanting with the wall, hipped at the west.
    plane([(-47.5, -1.3), (-4, 10.3), (-11.5, 17), (-55.8, 4.6)], 15.2, 22.9, 6, -.271, .963)
    plane([(-47.5, -1.3), (-4, 10.3), (-2.1, 3.6), (-45.6, -8)], 15.2, 22.9, 6, .271, -.963)
    plane([(-47.5, -1.3), (-55.8, 4.6), (-52.4, -9), (-45.6, -8)], 15.2, 22.9, 5.9, -1, -.25)
    # Hall wing across it, hipped at both ends.
    plane([(2, -7.5), (2, 14.5), (8.9, 14.5), (8.9, -14.2)], 15.2, 22.4, 5.3, 1, 0)
    plane([(2, -7.5), (2, 14.5), (-4, 10.3), (-6.7, 9), (-6.7, -14.2)], 15.2, 22.4, 6.6, -1, 0)
    plane([(2, -7.5), (8.9, -14.2), (-6.7, -14.2)], 15.2, 22.4, 6.4, 0, -1)
    plane([(2, 14.5), (-4, 10.3), (-11.5, 17), (-12.7, 20.4), (-.4, 25.4)], 13.7, 22.6, 8.8, -.62, .78)
    plane([(2, 14.5), (-.4, 25.4), (9.7, 20.6), (8.9, 14.5)], 13.7, 22.6, 8, 1, 1)
    # North range on the edge of the rock, and the roof between the small court and the tower.
    plane([(-36, -12.3), (0, -12.3), (4, -14.9), (-36, -16.6)], 15.2, 18.9, 3.6, 0, -1)
    plane([(-36, -12.3), (0, -12.3), (0, -7), (-9.5, -7), (-25.5, -7.5), (-36, -7.5)], 15.2, 18.9, 3.2, 0, 1)
    q = h.part(s.box(-35.5, -26, -11, 1), 15.2, 19.3, 3, 'gabled')
    p.append(q)
    # North-west tower, and the old range at the western tip.
    add([(-43.8, -16.5), (-36.2, -16.1), (-36.4, -8.9), (-43.8, -9.2)], 0, 23)
    add([(-44.2, -16.9), (-35.8, -16.5), (-36, -8.5), (-44.2, -8.8)], 23, 28, 5, 'pyramidal')
    add([(-68.4, -12.4), (-68.3, -20.5), (-58.3, -23.5), (-47.3, -19.1), (-43.6, -16.5), (-43.6, -9.4), (-52, -8.6)], 0, 14.6)
    plane([(-68.6, -16.3), (-43.6, -13), (-43.6, -9), (-52, -8.4), (-68.6, -12)], 14.6, 20.3, 5, .13, 1)
    plane([(-68.6, -16.3), (-43.6, -13), (-43.6, -16.5), (-47.3, -19.3), (-58.3, -23.7), (-68.6, -20.8)], 14.6, 20.3, 5.6, .13, -1)
    # The court side of the hall: two storeys of arcades under a terrace.
    add([(8.8, -14.4), (10.2, -14.5), (10.2, 20.2), (8.8, 20.8)], 0, 14.4)
    f = lambda t: (12.7 + .5 * t, -8.4 + 23.2 * t)
    for z0, z1 in ((8.2, 9.3), (13.1, 14.4)):
        add([(10.2, -9), (12.7, -8.4), (13.2, 14.8), (10.2, 15.6)], z0, z1)
    for i in range(8):
        a, o = f((i + .02) / 7.04)
        add([(a - .7, o - .1), (a, o - .1), (a, o + .5), (a - .7, o + .5)], 3.8, 13.1)
    # The ranges round the court: north with a roof falling outward, gate range and south range under flat terraces.
    add([(10.2, -14.9), (17.8, -16), (30.9, -21.2), (44, -27), (45.5, -19.8), (42, -18.5), (20.3, -9.4), (12.7, -8.4), (10.2, -9)], 0, 12.6)
    plane([(10.2, -11), (20.8, -11.6), (43.2, -20.8), (44, -27), (30.9, -21.4), (17.8, -16.2), (10.2, -15.1)], 12.6, 16, 3.4, -.38, -.92)
    add([(10.2, -9), (12.7, -8.4), (20.3, -9.4), (42, -18.5), (43.2, -20.8), (20.8, -11.6), (10.2, -11)], 12.6, 14)
    add([(30.3, -22.6), (35.7, -25.1), (36.7, -23), (31.3, -20.6)], 0, 8)
    add([(42, -18.5), (47.7, -18.9), (49.5, -9.2), (51.7, 2.6), (51.3, 8.5), (23.2, 17.1), (10.2, 20.6), (10.2, 15.6), (13.2, 14.8), (32.8, 9.8), (46.3, 5.4)], 0, 13.6)
    add([(10.2, 16.5), (23.2, 16.8), (24.2, 20.5), (10.8, 24.3), (9.7, 20.4)], 0, 13)
    plane([(10.2, 16.5), (23.2, 16.8), (24.2, 20.5), (10.8, 24.3), (9.7, 20.4)], 13, 17.6, 4.2, 1, 0)
    # The two gate towers, each with a lantern and an onion cap; the clock turret on the hall.
    for q in ([(49.1, -29.5), (51.7, -22.6), (45.3, -20.1), (42.7, -27)], [(56.7, 4.4), (54.9, 9.9), (49.3, 8), (51.1, 2.5)]):
        ca, co = sum(x[0] for x in q) / 4, sum(x[1] for x in q) / 4
        add(q, 0, 17)
        add([(ca + (a - ca) * 1.1, co + (o - co) * 1.1) for a, o in q], 17, 20.8, 3.8, 'pyramidal')
        p.append(h.part(s.circle(ca, co, .8, 8), 19, 22.2))
        p.append(h.part(s.circle(ca, co, 1.1, 10), 22.2, 24, 1.8, 'onion'))
    p.append(h.part(s.circle(2.2, 2.6, 1.4, 8), 19, 26.4))
    p.append(h.part(s.circle(2.2, 2.6, 1.8, 12), 26.4, 29.8, 3.4, 'onion'))
    o = [s.ring([(51.7, -22.6), (47.7, -18.9), (49.5, -9.2), (51.7, 2.6), (56.7, 4.4), (54.9, 9.9), (51.3, 8.5), (23.2, 17.1), (24.2, 20.5), (10.8, 24.3), (9.7, 20.4),
                 (-.4, 25.1), (-12.5, 20.3), (-11.5, 16.5), (-55.2, 4.2), (-52, -8.6), (-68.4, -12.4), (-68.3, -20.5), (-58.3, -23.5), (-47.3, -19.1), (-43.6, -16.7),
                 (7.8, -14.5), (17.8, -16), (30.9, -21.2), (30.3, -22.6), (35.7, -25.1), (36.5, -23.5), (49.1, -29.5)]), s.ring(small)]
    mark = ['.....#.....',
            '....###....',
            '.#.#####.#.',
            '##########.',
            '###.#.#.###',
            '###########',
            '###.#.#.###',
            '###########',
            '###.###.###',
            '###..#..###',
            '###..#..###']
    mark[3] = '###########'
    # From the north-east: gate towers, court and hall, with the north wall along the gorge.
    return {'o': o, 'p': p, 'v': 238, 'g': mark}
