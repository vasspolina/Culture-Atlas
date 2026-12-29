"""Hofburg, Hofburgplatz 2, Brixen: the bishops' palace, four wings round a court with three-storey loggias on its north and south sides, two square towers with
roof turrets on the south, a low gallery with a gatehouse between them, and a clock turret over the west side of the court.

Measured: the plan from the province's building outlines, checked on its aerial of 2023; every eaves and ridge height from its 0.5 m lidar surface,
counted from the ground at the east entrance (559.9 m above the sea): eaves 13, ridges 21, tower eaves 17.6, turret eaves 26.5, tips about 31, clock
turret 24.4, stair wing 15.9, west bay 16.1, gallery 8.4, gatehouse 9.4, entrance terrace 4.8.
From photographs: the floors of the loggias and their number of arches (13 on the north; 11 on the south is an estimate); the tips of the turrets.
Estimated: the depth of the loggias, 3 m. Arches are drawn as straight openings. Left out: chimneys, dormers, moat, bridges and garden walls.

`along` runs east, `out` south.
"""
import math


def draw(h):
    s = h.site(90, 46.714944, 11.656006)
    r, b, part = s.ring, s.box, h.part

    def plane(ring, low, high, i=0):
        """A roof slope whose eaves run between the corners i and i + 1 of the ring."""
        (a0, o0), (a1, o1) = ring[i], ring[(i + 1) % len(ring)]
        x, y = o1 - o0, a0 - a1
        ca, co = sum(q[0] for q in ring) / len(ring), sum(q[1] for q in ring) / len(ring)
        if (ca - a0) * x + (co - o0) * y > 0:
            x, y = -x, -y
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((90 + math.degrees(math.atan2(y, x))) % 360, 1)
        return q

    outer = [(-63.8, -23.2), (-4, -24.9), (-.3, 31.2), (-57.2, 31.6), (-59.5, 10.1), (-60.2, 3), (-61.8, -9.6)]
    # the court, widened by the loggias
    court = [(-50.4, -16.1), (-15.9, -17.9), (-13.9, 21.5), (-44.9, 22.4), (-45.6, 16.6), (-50, -13.1)]
    E, R = 13, 21
    p = [[[r(outer), r(court)], 0, E, 0, '', None, 0]]
    O1, O2, O3, O4 = (-64.5, -23.9), (-3.4, -25.6), (.4, 31.9), (-57.9, 32.3)
    I1, I2, I3, I4 = (-49.2, -12.3), (-16.7, -14.1), (-14.8, 17.7), (-45.2, 18.7)
    R1, R2, R3, R4 = (-56.8, -19), (-9.6, -20), (-7.2, 24.6), (-50, 25.5)
    p += [plane([O1, O2, R2, R1], E, R), plane([O2, O3, R3, R2], E, R), plane([O3, O4, R4, R3], E, R),
          plane([O4, (-60.2, 10), (-60.9, 3), (-62.5, -9.6), O1, R1, R4], E, R),
          plane([I1, I2, R2, R1], E, R), plane([I2, I3, R3, R2], E, R), plane([I3, I4, R4, R3], E, R), plane([I4, I1, R1, R4], E, R)]
    # loggias: floors with their parapets, band under the eaves, piers
    for a0, o0, a1, o1, w, n in ((-50, -13.1, -15.9, -14.9, -3, 13), (-45, 19.3, -13.9, 18.5, 3, 11)):
        for lo, hi in ((3.7, 5.3), (8, 9.6), (12.3, E)):
            p.append(part(r([(a0, o0), (a1, o1), (a1, o1 + w), (a0, o0 + w)]), lo, hi))
        for i in range(1, n):
            a, o = a0 + (a1 - a0) * i / n, o0 + (o1 - o0) * i / n
            p.append(part(b(a - .25, a + .25, min(o, o + w / 6), max(o, o + w / 6)), 0, 12.3))
    # stair wing on the north, bay on the west
    p += [part(b(-38.9, -33, -29.3, -23), 0, E), plane([(-39.6, -30), (-39.6, -21), (-36.1, -21), (-36.1, -26.8)], E, 15.9),
          plane([(-32.4, -30), (-32.4, -21), (-36.1, -21), (-36.1, -26.8)], E, 15.9), plane([(-39.6, -30), (-32.4, -30), (-36.1, -26.8)], E, 15.9),
          part(r([(-64.9, 3.7), (-59, 3), (-58.5, 10), (-64.2, 10.7)]), 0, E), plane([(-65.6, 3.1), (-58, 2.2), (-58, 6.4), (-61.5, 6.6)], E, 16.1),
          plane([(-64.8, 11.4), (-57.4, 10.6), (-58, 6.4), (-61.5, 6.6)], E, 16.1), plane([(-65.6, 3.1), (-64.8, 11.4), (-61.5, 6.6)], E, 16.1)]
    # south towers and their turrets
    for walls, t in (([(-13.3, 31.2), (-.3, 31.2), (1, 44), (-11.7, 44.7)], (-8.5, -4.7, 35.9, 39.5)),
                     ([(-57.2, 31.7), (-43.4, 31), (-42.5, 46.2), (-51.2, 46.6)], (-50.4, -46.6, 36.6, 41))):
        c = ((t[0] + t[1]) / 2, (t[2] + t[3]) / 2)
        eave = [(c[0] + (x - c[0]) * 1.07, c[1] + (y - c[1]) * 1.07) for x, y in walls]
        head = [(t[0], t[2]), (t[1], t[2]), (t[1], t[3]), (t[0], t[3])]
        p.append(part(r(walls), 0, 17.6))
        p += [plane([eave[i], eave[(i + 1) % 4], head[(i + 1) % 4], head[i]], 17.6, 22.9) for i in range(4)]
        p += [part(b(*t), 17.6, 26.5), part(b(t[0] - .4, t[1] + .4, t[2] - .4, t[3] + .4), 26.5, 31, 4.5, 'pyramidal')]
    # clock turret
    p += [part(b(-51.2, -47.9, 2.3, 5.4), 13, 22.3), part(s.circle(-49.55, 3.85, 1.7, 12), 22.3, 24.4, 2.1, 'dome')]
    # gallery and gatehouse between the towers, sheds in the forecourt
    p += [part(r([(-42.7, 43.4), (-12, 41.6), (-11.7, 44.8), (-42.5, 46.4)]), 0, 6.4), plane([(-42.8, 43), (-12, 41.2), (-11.9, 43.2), (-42.7, 44.9)], 6.4, 8.4),
          plane([(-42.5, 46.8), (-11.7, 45.2), (-11.9, 43.2), (-42.7, 44.9)], 6.4, 8.4),
          part(r([(-27.1, 43), (-22.4, 42.8), (-22.1, 49.9), (-26.8, 50.2)]), 0, 7.2), part(r([(-27.6, 42.4), (-22, 42.2), (-21.6, 50.4), (-27.2, 50.7)]), 7.2, 9.5, 2.3, 'hipped'),
          part(b(-43, -37.8, 38.5, 43.4), 0, 4), part(b(-17.3, -12.5, 37.5, 42), 0, 3.9)]
    # terrace over the east door
    p.append(part(r([(-2.5, -2.4), (1.3, -2.6), (1.8, 3.4), (-2.1, 3.8)]), 0, 4.8))
    o = [(-63.8, -23.2), (-38.9, -23.9), (-38.9, -29.3), (-33, -29.3), (-33, -24.1), (-4, -24.9), (-2.4, -2.4), (1.3, -2.6), (1.8, 3.4), (-2.1, 3.8), (-.3, 31.2), (1, 44), (-22.3, 45.3), (-22.1, 49.9),
         (-26.8, 50.2), (-27.1, 45.6), (-51.2, 46.6), (-57.2, 31.7), (-59.5, 10.2), (-64.2, 10.7), (-64.9, 3.7), (-60.2, 3), (-61.8, -9.6)]
    yard = [(-43.4, 31.4), (-13.3, 31.2), (-12.6, 37.5), (-17.3, 37.5), (-17.3, 41.9), (-37.8, 43.1), (-37.8, 38.5), (-43, 38.5)]
    inner = [(-50, -13.1), (-15.9, -14.9), (-13.9, 18.5), (-45.2, 19.4), (-45.6, 16.6)]
    return {'o': [r(o), r(inner), r(yard)], 'p': p, 'v': 340,
            'g': ['.#.......#.',
                  '.#.......#.',
                  '###.....###',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.....#.#',
                  '###########']}
