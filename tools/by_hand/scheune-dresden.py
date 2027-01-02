"""scheune, Dresden (Alaunstraße 36-40): a youth home of 1951 in the form of a barn, rebuilt and enlarged by Miller
Architektur (bsdplus.de) and reopened in September 2026.

`along` runs up the ridge, north-north-east (bearing 34); `out` runs away from Alaunstraße, so the street front is the
low `out` side. Zero is the forecourt at the foot of the house.

Measured: the new foundations on the state aerial and the finished roof on the Esri aerial (39.7 by 23.1 m; OpenStreetMap
still has the smaller old house); the state's laser survey, flown with the rafters up: ridge beam 13.9 m above the
forecourt and a slope of 0.45 on the yard side, so with its covering a ridge of about 14.1 m and eaves of 8.9 m.
Read from photographs of the finished house (saechsische.de, diesachsen.de, Panoramax 13 Nov 2026): the dormer's place and
heights, the overhang over the entrance (3.9 m) with the stair's slanting underside. Estimated: the depth of that recess
(3.1 m, the widening of 'about three metres' given by the city). The yard side's ground floor was in no photograph."""


def draw(h):
    s = h.site(34, 51.0662, 13.7516)
    a0, a1, o0, o1, ridge = -10.0, 29.7, -12.5, 10.6, -0.95
    wall = -9.4                                    # the ground floor's wall behind the overhang
    eave, top, low = 8.9, 14.1, 3.9
    p = [
        h.part(s.box(14, a1, o0, wall), 0, low),                 # the closed north part comes down to the ground
        h.part(s.box(a0, a1, wall, o1), 0, low),                 # ground floor
        h.part(s.box(a0, a1, o0, o1), low, top, round(top - eave, 2), 'gabled'),
    ]
    n = 9                                          # the slanting underside of the stair
    for i in range(n):
        p.append(h.part(s.box(9.5 + 4.5 * i / n, 9.5 + 4.5 * (i + 1) / n, o0, wall), round(low - (low - 0.5) * (i + 0.5) / n, 2), low))
    for a in (-5.4, -3.6, 5.2, 7.0):               # the struts that carry the overhang
        p.append(h.part(s.box(a - 0.2, a + 0.2, o0 + 0.5, o0 + 0.9), 0, low))
    # the dormer: a long low part under a gentle slope, a tall flat part to the north, a slanting plane between
    f, foot = -7.9, 10.0
    p.append(s.slope(((-4.5, f), (17.5, f)), ((-4.5, ridge), (17.5, ridge)), 12.4, top))
    p[-1][1] = foot
    p.append(h.part(s.box(17.5, 22.5, f, -2.4), foot, 13.4))
    t = h.part(s.ring([(14.5, f), (17.5, f), (17.5, -3.8)]), foot, 13.4, 1.0, 'skillion')
    t[5] = 214.0
    p.append(t)
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 124,
            'g': ['...........',
                  '..#######..',
                  '.#########.',
                  '.##.....##.',
                  '###########',
                  '###########',
                  '##.....####',
                  '###.#######',
                  '####.......',
                  '####.#.#.#.',
                  '####.#.#.#.']}
