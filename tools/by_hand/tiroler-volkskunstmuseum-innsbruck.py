"""Tiroler Volkskunstmuseum, Universitaetsstrasse, Innsbruck: the Neues Stift, the former college and monastery built with the
Hofkirche in 1553-63 and altered about 1700, four wings round a cloister court. The museum has been in it since 1929 and is its
only user (Burghauptmannschaft Oesterreich). The Hofkirche on its west side is a separate church and is not drawn.

Measured: every height, from the province of Tyrol's open 50 cm laser surface, counted from the
street at the north front (575.4 m above sea). The same survey lies within half a metre of the OpenStreetMap outline
(ways 32063145 and 60369246, relation 1406316), which gives the plan.
Seen in photographs: the long north front, its north-east corner, and the junction with the church. The court side is known from
the survey and the aerial only. Estimated: nothing beyond the evening-out of the roof slopes, within about 0.4 m.
The dormers and chimneys and the low yard building behind are left out.
`along` runs at 93.8 degrees (east), `out` at 183.8 degrees (south, away from the street).
"""


def draw(h):
    s = h.site(93.8, 47.26835, 11.395597)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def fall(q, bearing):     # the way the roof falls, square to its ridge
        q[5] = bearing
        return q
    p = [
        # the north wing: the slope to the slanting street front, the slope to the court, and the flat strip between them
        fall(P(s.ring([(-14.2, -14.6), (29.4, -28.8), (19.4, -16.9), (-5.9, -8.6), (-14.2, -8.6)]), 0, 18.1, 5.2, 'skillion'), 345.7),
        fall(B(-14.2, 19.4, -8.6, 0.7, 0, 18.1, 5.2, 'skillion'), 183.8),
        P(s.ring([(-5.9, -8.6), (19.4, -16.9), (19.4, -8.6)]), 0, 18.1),
        # the east wing
        fall(P(s.ring([(29.4, -28.8), (29.1, -8.6), (19.4, -8.6), (19.4, -16.9)]), 0, 17.7, 4.9, 'skillion'), 93.8),
        fall(B(9.7, 29.1, -8.6, 26, 0, 17.7, 4.9, 'gabled'), 93.8),
        B(9.7, 29.1, 4, 39.7, 0, 17.7, 4.9, 'hipped'),
        # the south wing, which runs in behind the choir of the church
        fall(B(-17.7, 8, 19.8, 39.7, 0, 17.9, 5.1, 'gabled'), 183.8),
        B(-12, 29.1, 19.8, 39.7, 0, 17.9, 5.1, 'hipped'),
        B(-17.7, -9.5, 39.7, 41, 0, 12.8),
        # the lower west side of the cloister, leaning against the church
        fall(B(-14, -6.6, 0.7, 19.8, 0, 10.8, 1.7, 'skillion'), 93.8),
    ]
    outer = [(-14.2, -14.6), (29.4, -28.8), (29.1, 39.7), (-9.5, 39.7), (-9.5, 41), (-17.7, 41), (-17.7, 19.8), (-14, 19.8)]
    court = [(-6.6, 0.7), (9.7, 0.7), (9.7, 19.8), (-6.6, 19.8)]
    return {'o': [s.ring(outer), s.ring(court)], 'p': p, 'v': 200,
            'g': ['...........',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#########.#']}
