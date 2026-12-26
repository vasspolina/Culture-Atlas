"""Museo de Arte de la SHCP, the old archbishop's palace, Moneda 4, Mexico City.

Plan: OpenStreetMap's outline and garden court, checked against an aerial photograph (Esri World Imagery), which also
gives the glass roof over the main patio, the stair block between the two courts and the lines of the roofs. The front
(two floors, a plain wall ending in shallow scallops with a stone pinnacle between each two) and the arcaded patio under
its glass roof are from photographs in Chilango and Mexico Desconocido. No height is published: the wall is estimated at
11 m from the people standing against it, the pinnacles at 1.3 m more, and the glass roof at 2 m above the parapet. The
pinnacles' spacing (2.7 m) is counted from the same photograph and carried round the corner, where an old photograph
shows them too. `e` runs east and `n` north of the pin.
"""
import math


def draw(h):
    s = h.site(90)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    part = h.part
    outer = q((-31.8, -1.2), (38.2, -9.4), (42.7, 24.8), (13.4, 28.5), (-3.8, 30.3), (-3.1, 36.8), (-33.8, 40.5),
              (-37.3, 12.3), (-30.3, 11.5))
    garden = q((-27.8, 30.0), (-29.7, 13.6), (-8.6, 11.1), (-6.6, 27.5))
    patio = q((8.2, 7.2), (28.6, 4.8), (30.6, 22.6), (10.2, 25.0))
    p = [[[outer, garden, patio], 0, 10.2, 0, '', None, 0]]
    # The glass roof stands on the parapet of the main patio.
    p.append(part(q((7.6, 6.7), (29.0, 4.2), (31.2, 23.1), (9.8, 25.6)), 10.2, 12.6, 1.4, 'hipped'))
    # The wall to the street rises above the flat roof, with a pinnacle between each two scallops.
    a, b, c = (-31.8, -1.2), (38.2, -9.4), (42.7, 24.8)

    def street(p0, p1, count):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        d = math.hypot(dx, dy)
        ux, uy = dx / d, dy / d
        nx, ny = -uy, ux      # into the building
        def at(t, w):
            return (p0[0] + ux * t + nx * w, p0[1] + uy * t + ny * w)
        p.append(part(q(at(0, 0), at(d, 0), at(d, .6), at(0, .6)), 10.2, 11.0))
        for i in range(count + 1):
            t = min(max(d * i / count, .35), d - .35)
            p.append(part(q(at(t - .35, 0), at(t + .35, 0), at(t + .35, .7), at(t - .35, .7)), 11.0, 12.3, .9, 'pyramidal'))

    street(a, b, 26)
    street(b, c, 13)
    # The scalloped wall with its pinnacles, the windows and the doorway.
    mark = ['#.#.#.#.#.#',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    return {'o': [outer, garden], 'p': p, 'v': 353, 'g': mark}
