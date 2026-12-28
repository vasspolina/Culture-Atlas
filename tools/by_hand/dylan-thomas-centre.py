"""Dylan Thomas Centre, Somerset Place, Swansea: the town's old Guildhall, finished in 1829 to John Collingwood's design,
remodelled in 1852 to Thomas Taylor's, rebuilt after disuse and reopened in 1995.

One pale stone block of two tall storeys. The street front and the southern half of the west front stand on a plain
ground floor, with giant columns along the upper floor between end bays that step forward, a cornice and a parapet; the
northern half is plain, with a wide blank panel standing forward on the east. Slate slopes ring a flat middle.

Measured: plan from OpenStreetMap (way 146338495), its projections from the aerial photograph and the Welsh Government's
1 m lidar surface, which also gives the heights above the street (6.5 m above sea): cornice 11.7 m, parapet 13 m, slates
from 13 to 14.8 m, the shallow roof over the northern half 16.4 m at its ridge, eastern panel 13.4 m.
Estimated from photographs: the ground floor's height, the columns' height and thickness, the number on the street front.
Seen: the west and street fronts from their corner, part of the east side; the north from the air only.

`along` runs along the street front, east (bearing 86); `out` runs south, to the street.
"""


def draw(h):
    s = h.site(86, 51.6192, -3.93583)
    part, box, ring = h.part, s.box, s.ring
    PLINTH, HEAD, CORNICE, TOP = 4.2, 10, 11.7, 13
    p = []

    def slope(r, to, low, high):
        p.append([[ring(r)], low, high, high - low, 'skillion', to, 0])

    # The body: southern half, northern half, the back.
    p.append(part(box(-13.8, 15.3, -2.6, 18.9), 0, TOP))
    p.append(part(box(-12.6, 14.6, -21.5, -2.6), 0, TOP))
    p.append(part(box(-11.8, 4.4, -26.2, -21.5), 0, TOP))
    # The east side: the wide panel of 1995 and the bay beside it.
    p.append(part(box(14.6, 17.2, -13.8, -2.7), 0, 13.4))
    p.append(part(box(14.6, 16.2, -2.7, 4.4), 0, TOP))

    # The end bays: ground floor, columns, entablature and parapet standing forward of the wall.
    def bay(a0, a1, o0, o1, cols):
        p.append(part(box(a0, a1, o0, o1), 0, PLINTH))
        p.append(part(box(a0, a1, o0, o1), HEAD, CORNICE))
        p.append(part(box(a0 + .2, a1 - .2, o0 + .2, o1 - .2), CORNICE, TOP + .1))
        for a, o in cols:
            p.append(part(s.circle(a, o, .42, 10), PLINTH, HEAD))
    bay(-15.3, -13.6, -2.6, 1.6, [(-14.7, -2), (-14.7, 1)])
    bay(-15.3, -13.6, 14.2, 20.4, [(-14.7, 14.8), (-14.7, 18.6), (-14.7, 19.8)])
    bay(-13.6, -9.9, 18.7, 20.4, [(-13.2, 19.8), (-10.5, 19.8)])
    bay(11, 16, 18.7, 20.4, [(11.6, 19.8), (14.2, 19.8), (15.4, 19.8)])
    # Between them: columns against the wall under a shallower cornice.
    p.append(part(box(-14.4, -13.6, 1.6, 14.2), 0, PLINTH))
    p.append(part(box(-14.6, -13.6, 1.6, 14.2), HEAD, CORNICE))
    p += [part(s.circle(-14.1, o, .42, 10), PLINTH, HEAD) for o in (4.7, 7.9, 11.1)]
    p.append(part(box(-9.9, 11, 18.7, 19.6), 0, PLINTH))
    p.append(part(box(-9.9, 11, 18.7, 19.8), HEAD, CORNICE))
    p += [part(s.circle(-9.9 + 20.9 * i / 5, 19.3, .42, 10), PLINTH, HEAD) for i in range(1, 5)]

    # The slate slopes behind the parapet, and the flat middle.
    slope([(-12, -25.4), (-12, 17.4), (-7.6, 12.4), (-7.6, -22)], 266, TOP, 14.8)
    slope([(-12, 17.4), (13.8, 17.4), (9, 12.4), (-7.6, 12.4)], 176, TOP, 14.8)
    slope([(13.8, 17.4), (13.8, -20.8), (9, -17.4), (9, 12.4)], 86, TOP, 14.8)
    slope([(3.8, -20.8), (13.8, -20.8), (9, -17.4), (3.8, -17.4)], 356, TOP, 14.6)
    p.append(part(box(-7.6, 9, -4, 12.4), TOP, 14.6))
    p.append([[box(-7.6, 3.8, -23.4, -17.4)], TOP, 14.8, 0, '', None, 0])
    p.append([[box(-7.6, 9, -17.4, -4)], TOP, 16.4, 1.7, 'gabled', 356, 0])

    outline = ring([(-12.6, -21.5), (-11.8, -21.5), (-11.8, -26.2), (4.4, -26.2), (4.4, -21.5), (14.6, -21.5), (14.6, -13.8),
                    (17.2, -13.8), (17.2, -2.7), (16.2, -2.7), (16.2, 4.4), (15.3, 4.4), (15.3, 18.7), (16, 18.7), (16, 20.4),
                    (11, 20.4), (11, 19.6), (-9.9, 19.6), (-9.9, 20.4), (-15.3, 20.4), (-15.3, 14.2), (-14.4, 14.2),
                    (-14.4, 1.6), (-15.3, 1.6), (-15.3, -2.6), (-12.6, -2.6)])
    # The west front: end bays standing forward, tall arched windows between columns, two doors below.
    mark = ['###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.##.#.##.#',
            '####.#.####']
    return {'o': [outline], 'p': p, 'v': 55, 'g': mark}
