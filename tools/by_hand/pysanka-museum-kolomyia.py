"""Pysanka Museum, Kolomyia: the Easter egg museum of 2000, a hall in the shape of a painted egg between two white wings.

The egg stands at the front on a round-stepped terrace. White walls spread behind it like two shoulders, high beside the
egg and falling in a curve to their ends, and a fan-shaped exhibition hall closes the plan at the back.

Published: the egg is 10 m across and 13.5 m high (some pages say 14).
From OpenStreetMap (way 161856502): the wings, the entrances and the curved back; its circle for the egg (6.9 m) is the
narrow foot only, so the egg is drawn at its published width about the same centre.
Scaled from front photographs by the egg: its profile, the wings (10 m falling to 7 m), the lower walls beside the egg
and the entrance canopies. From Esri's aerial photograph: the fan of roof bays and the terrace.
Estimated: the terrace 0.7 m, the hall's roof heights, which only the aerial photograph shows. Seen: the front from the
left, middle and right, and from above.

`along` runs along the front (bearing 16.7), `out` runs to the square, east-south-east.
"""
import math


def draw(h):
    b = 16.7
    s = h.site(b, 48.528326, 25.039127)
    part, box, ring = h.part, s.box, s.ring
    g = .7
    p = []
    # The egg, as rings.
    prof = [(0, 4.3), (1, 4.62), (2.5, 4.88), (4.2, 5), (6, 4.93), (7.6, 4.68), (9, 4.22), (10.2, 3.65), (11.2, 3.02), (12, 2.38), (12.7, 1.65), (13.2, 1)]

    def r(z):
        for (z0, r0), (z1, r1) in zip(prof, prof[1:]):
            if z <= z1:
                return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        return .7
    z = 0
    while z < 13.4:
        d = .9 if z < 6 else .6 if z < 10.5 else .4
        t = min(z + d, 13.5)
        p.append(part(s.circle(.1, -.3, round(r((z + t) / 2), 2), 32), round(g + z, 2), round(g + t, 2)))
        z = t

    # The fan of the hall behind it, each bay falling outwards.
    fan = [(-9.6, -9.0), (-7.0, -11.0), (-4.7, -12.3), (-1.6, -13.4), (1.8, -13.5), (4.6, -12.3), (7.3, -10.3), (9.4, -8.3)]
    ca, co = .1, -.3
    for (a0, o0), (a1, o1) in zip(fan, fan[1:]):
        inner = []
        for a, o in ((a1, o1), (a0, o0)):
            k = 4.4 / math.hypot(a - ca, o - co)
            inner.append((ca + (a - ca) * k, co + (o - co) * k))
        to = (b + math.degrees(math.atan2((o0 + o1) / 2 - co, (a0 + a1) / 2 - ca))) % 360
        p.append([[ring([(a0, o0), (a1, o1)] + inner)], 0, g + 8.6, 1.8, 'skillion', round(to, 1), 0])

    # The white walls: a sloping shoulder on each side, a level piece next to the egg.
    for m, tip, high, near in ((-1, (-12.6, -6.9), (-8, -3.2), (-3.6, -1.6)), (1, (12.9, -7), (8.4, -3.2), (3.8, -1.6))):
        n = 6
        for k in range(n):
            q0, q1 = k / n, (k + 1) / n
            top = 7 + 3 * math.sin(math.pi / 2 * (k + .5) / n)
            f = [(tip[0] + (high[0] - tip[0]) * q, tip[1] + (high[1] - tip[1]) * q) for q in (q0, q1)]
            back = [(a - m * .5, o - .6) for a, o in reversed(f)]
            p.append(part(ring(f + back), 0, round(g + top, 2)))
        p.append(part(ring([high, near, (near[0], -5), (high[0], -5.5)]), 0, g + 8.9))
        p.append(part(ring([high, (high[0] - m * 1.6, high[1] + 1.1), (high[0] - m * 1.6, -5), (high[0], -5.5)]), 0, g + 10))
        # the body of the wing between the shoulder and the hall, then the entrance and its canopy
        p.append(part(ring([(tip[0] - m * .5, tip[1] - .6), (high[0] - m * .5, high[1] - .6), (m * 4.4, -5), (fan[-1] if m > 0 else fan[0])]), 0, g + 6.8))
        p.append(part(box(*sorted((m * 7.4, m * 3.2)), -3.4, .2), 0, g + 3.6))
        p.append(part(box(*sorted((m * 8.9, m * 3.2)), -3, 1.2), g + 3.6, g + 4.1))

    # The terrace and its curved steps.
    for k in range(3):
        d = k * .5
        pts = [(-11 - d, -5.5)] + [(.1 + (11 + d) * math.cos(t), -1 + (9.5 + d) * math.sin(t)) for t in (math.pi * (1 - i / 16) for i in range(17))] + [(11.2 + d, -5.5)]
        p.append(part(ring(pts), 0, round(g - k * .23, 2)))

    outline = ring([(12.9, -7), (9.4, -8.3), (7.3, -10.3), (4.6, -12.3), (1.8, -13.5), (-1.6, -13.4), (-4.7, -12.3), (-7, -11), (-9.6, -9), (-12.6, -6.9)]
                   + [(.1 + 12 * math.cos(t), -1 + 10.5 * math.sin(t)) for t in (math.pi * (1 - i / 16) for i in range(17))])
    # The egg between its white shoulders, with the star band and the band of windows.
    mark = ['....###....',
            '...#####...',
            '#.##...##.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.##.#.##.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#..#####..#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 287, 'g': mark}
