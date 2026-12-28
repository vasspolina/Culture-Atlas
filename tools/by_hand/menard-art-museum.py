"""Menard Art Museum, Komaki: a low rusticated-stone house round a small court, its front bowed in at the door.

Opened October 1987 (Aichi's tourism site). The outlines are OpenStreetMap's; the court, the raised roof beside it and the
hollow round the door are read from the satellite and national aerial pictures. No surveyed height was found: the wall
(6.3 m), the canopy (5 m), the raised roof (7.6 m) and the two-storey side building with the museum's name on it (8.2 m)
are estimated from photographs of the front, taking the door as 2.3 m. The other sides are drawn from the aerials
only. The planted beds, the low walls and the steps of the approach are left out.
`along` runs east-south-east (108.8 degrees) with the front; `out` runs towards the street.
"""
import math


def draw(h):
    s = h.site(108.8, 35.288883, 136.919837)
    c, r = -4.6, 5.6                       # the hollow in the front, a half circle about the door
    bow = [(c + r * math.cos(math.radians(t)), 17.3 - 0.9 * r * math.sin(math.radians(t))) for t in range(0, 181, 15)]
    outer = [(-27.2, -16.9), (17.4, -16.8), (17.3, 17.3)] + bow + [(-27.2, 17.3)]
    court = s.box(-17, -9.2, -5.6, 5.2)
    side = s.ring([(8.3, 31.7), (18.6, 31.8), (18.4, 52.3), (8.1, 52.2)])
    p = [
        [[s.ring(outer), court], 0, 6.3, 0, '', None, 0],
        h.part(s.box(-9.2, -1.4, -7, 6), 6.3, 7.6),
        h.part(s.ring([(-20.5, 17.3)] + bow[::-1] + [(12.5, 17.3), (12.5, 20), (-20.5, 20)]), 4.8, 5.1),   # the canopy
        h.part(side, 0, 8.2),
    ]
    p += [h.part(s.box(a - 0.2, a + 0.2, 19.4, 19.8), 0, 4.8) for a in (-20, -15.4, -10.8, -6.8, -1.2, 3, 7.4, 12)]
    o = s.ring([(-27.2, -16.9), (17.4, -16.8), (17.3, 17.3), (12.5, 17.3), (12.5, 20), (-20.5, 20), (-20.5, 17.3), (-27.2, 17.3)])
    mark = ['....###....',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '###.###.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o, court, side], 'p': p, 'v': 19, 'g': mark}
