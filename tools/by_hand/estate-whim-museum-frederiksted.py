"""Estate Whim Museum, St. Croix: the great house of the Whim sugar estate (about 1760 to 1793), kept by the
St. Croix Landmarks Society: one tall storey of coral stone and rubble on a raised base, a long plan with both ends
rounded, under one steep hipped roof that turns round the ends; a low gabled wing stands square to the south side.

The record's pin lies about 225 m east of the house, in the scrub north of the windmill. The house is drawn where it
stands (17.70014, -64.86273): plan and heights are measured from the USGS laser scan of 2018 (PR_PRVI_VI_B2): the
roof 30.4 by 12.6 m, eaves 5.8 m and ridge 10.1 m above the lawn, the wing about 5.5 by 11.5 m with a ridge at
4.7 m. Photographs captioned as the Whim great house (Alamy, St. Croix Landmarks Society, St. Thomas Source) show the
rounded ends, the roof and the wing. The mill, the chimney and the other estate buildings are left out.
`along` runs east by north (bearing 81) with the long axis, `out` runs south by east, towards the wing.
"""
import math


def draw(h):
    s = h.site(81, 17.700142, -64.862727)
    part = h.part
    L, W = 8.9, 5.9
    def oval(w):
        arc = lambda c, sign: [(c + sign * w * math.sin(math.radians(t)), -sign * w * math.cos(math.radians(t))) for t in range(0, 181, 15)]
        return arc(L, 1) + arc(-L, -1)
    p = [part(s.ring(oval(W)), 0, 5.8)]
    # The roof: one slope all the way round, drawn as six steps that narrow to the ridge.
    n = 6
    for k in range(n):
        p.append(part(s.ring(oval(W * (1 - k / n))), 5.8 + 4.3 * k / n, 5.8 + 4.3 * (k + 1) / n))
    p.append(part(s.box(-6.2, -0.7, W - 0.5, 17.5), 0, 4.7, 1.5, 'gabled'))
    oval = oval(W)
    o = s.ring(oval[:20] + [(-0.7, W), (-0.7, 17.5), (-6.2, 17.5), (-6.2, W)] + oval[20:])
    mark = ['...........',
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '...........']
    return {'o': [o], 'p': p, 'v': 140, 'g': mark}
