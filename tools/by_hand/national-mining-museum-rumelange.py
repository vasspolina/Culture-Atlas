"""National Mining Museum, Carreau de la Mine Walert, Rumelange: the two museum buildings that stand above ground. On the road, the mine's old smithy and
machine hall: a two-storey range between two cross gables, with a long single-storey wing. About 110 m to the south-east, the reception hall:
a low gabled hall with a flat-roofed pavilion before its north end and a many-sided annex at its south end.

Measured: every wall line, eaves and ridge height, from Luxembourg's open 0.5 m lidar surface of 2024, each building from the ground at its own front:
smithy ridges 10.1, eaves 7.7, wing 6.9; hall ridge 8.6, pavilion 4.7, annex 3.5 to 6.5. Outlines checked against OpenStreetMap; the hall's south end is
seen only in the lidar and from the air, so the slopes of the annex are simplified.
Left out: the mine and its portals, the museum's brasserie next door, machines on show, chimneys.

In each building's frame `out` runs away from its north front.
"""
import math


def draw(h):
    p = []

    def frame(bearing, lat, lon):
        s = h.site(bearing, lat, lon)

        def wall(ring, top):
            p.append(h.part(s.ring(ring), 0, top))

        def plane(ring, base, low, high):
            """A roof slope on walls: its eaves run between the ring's first two corners, at `low`."""
            (a0, o0), (a1, o1) = ring[0], ring[1]
            x, y = o1 - o0, a0 - a1
            ca, co = sum(q[0] for q in ring) / len(ring), sum(q[1] for q in ring) / len(ring)
            if (ca - a0) * x + (co - o0) * y > 0:
                x, y = -x, -y
            q = h.part(s.ring(ring), base, high, round(high - low, 2), 'skillion')
            q[5] = round((bearing + math.degrees(math.atan2(y, x))) % 360, 1)
            p.append(q)
        return s, wall, plane

    # smithy and machine hall
    s, wall, plane = frame(88, 49.46129, 6.02131)
    E, R, M = 7.7, 10.1, -3.4
    wall([(-8.2, -7.6), (15.5, -7.6), (15.5, .9), (-.2, .9), (-.2, 6.3), (-8.2, 6.3)], E)
    plane([(.4, -8.1), (7.3, -8.1), (11.6, M), (-4, M)], E, E, R)                                     # range between the gables, street side
    plane([(15.9, 1.3), (-.1, 1.3), (-4.1, M), (11.6, M)], E, E, R)                                   # its back
    plane([(-8.6, 6.6), (-8.6, -8.1), (-4.1, -8.1), (-4.1, 6.6)], E, E, R)                            # west cross gable
    plane([(.4, -8.1), (.4, M), (-4.1, M), (-4.1, -8.1)], E, E, R)
    plane([(.3, 1.3), (.3, 6.6), (-4.1, 6.6), (-4.1, M)], E, E, R)
    plane([(7.3, -8.1), (7.3, M), (11.6, M), (11.6, -8.1)], E, E, R)                                  # east cross gable
    plane([(15.9, -8.1), (15.9, 1.3), (11.6, M), (11.6, -8.1)], E, E, R)
    wall([(-.2, .9), (13, .9), (13, 3), (-.2, 3)], 2.8)
    wall([(-23.7, -7.6), (-8.2, -7.6), (-8.2, 2.9), (-23.7, 2.9)], 5.3)                               # single-storey wing
    plane([(-24, -8.1), (-8.2, -8.1), (-8.2, -2), (-24, -2)], 5.3, 5.3, 6.9)
    plane([(-8.2, 2.9), (-24, 2.9), (-24, -2), (-8.2, -2)], 5.3, 5.4, 6.9)
    wall([(-26.6, 1.3), (-15.5, 1.3), (-15.5, 9), (-26.6, 9)], 4.6)
    plane([(-26.9, 1), (-15.4, 1), (-15.4, 5.1), (-26.9, 5.1)], 4.6, 4.6, 6.9)
    plane([(-15.4, 9.4), (-26.9, 9.4), (-26.9, 5.1), (-15.4, 5.1)], 4.6, 4.6, 6.9)
    wall([(-15.5, 2.9), (-8.2, 2.9), (-8.2, 6.3), (-.8, 6.3), (-.8, 9), (-15.5, 9)], 3.9)
    plane([(-.6, 9.3), (-15.4, 9.3), (-15.4, 2.9), (-8.2, 2.9), (-8.2, 6.3), (-.6, 6.3)], 3.9, 4, 5.4)
    o1 = s.ring([(-23.7, -7.6), (15.5, -7.6), (15.5, .9), (13, .9), (13, 3), (-.2, 3), (-.2, 6.3), (-.8, 6.3), (-.8, 9), (-26.6, 9), (-26.6, 1.3), (-23.7, 1.3)])

    # reception hall
    s, wall, plane = frame(116, 49.46082, 6.0228)
    wall([(1.4, -22.3), (15.2, -23), (16, -10.4), (2, -9.6), (2, -11), (-.3, -11.2)], 4.7)            # pavilion
    wall([(1.9, -9.8), (15.9, -10.5), (17, 9.2), (2.8, 10.2)], 3.4)
    a, b, m = (7.3, -10.3), (7.9, 5.7), (8, 10.1)
    plane([(2.7, 5.7), (1.6, -9.9), a, b], 3.4, 4.3, 8.6)
    plane([(16.3, -10.7), (17.1, 5.7), b, a], 3.4, 3.4, 8.6)
    plane([(3, 10.2), (2.7, 5.7), b, m], 3.4, 4.3, 7.9)
    plane([(17.1, 5.7), (17.2, 9.4), m, b], 3.4, 3.4, 7.9)
    k = [(-2.1, 10.3), (-1.6, 18.2), (2.5, 20.7), (9.5, 20.2), (13.5, 17.4), (13.2, 9.7)]             # annex
    wall(k, 3.3)
    for i, z in enumerate((3.5, 3.6, 4, 4.1, 4.2)):
        plane([k[i], k[i + 1], (5.4, 10)], 3.3, z, 6.5)
    wall([(13.2, 9.7), (16.6, 9.4), (15.4, 24), (12.4, 25), (9.8, 20), (13.5, 17.4)], 4.2)
    o2 = s.ring([(1.4, -22.3), (15.2, -23), (17, 9.3), (15.4, 24), (12.4, 25), (9.8, 20.2), (2.5, 20.7), (-1.6, 18.2), (-2.1, 10.3), (2.8, 10.2), (2, -11), (-.3, -11.2)])
    return {'o': [o1, o2], 'p': p, 'v': 165,
            'g': ['..#.....#..',
                  '.###...###.',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
