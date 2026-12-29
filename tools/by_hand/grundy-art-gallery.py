"""Grundy Art Gallery, Queen Street, Blackpool: an entrance block with paired columns and three top-lit galleries behind.

It stands beside the Central Library, which opened with it in 1911. The architects now planning to join the two (Ellis
Williams) describe two separate buildings, and OpenStreetMap maps them apart, so the library is not drawn.
Measured: every roof height, from the Environment Agency's open 1 m lidar (first return), counted from the forecourt
(19.25 m above sea) and shifted 1.5 m north-west onto the OpenStreetMap outline (way 163368239).
Seen in photographs: the Queen Street front and its blank side to the car park. The back is known from the aerial and the
lidar only. Estimated from the front photograph: columns, the height of their pedestals, the steps, and the depth of the
recess behind the columns (2 m).
`along` runs at 61 degrees (east-north-east along the front), `out` at 151 degrees (towards Queen Street).
"""


def draw(h):
    s = h.site(61, 53.82077, -3.05278)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, base, top):
        q = B(a0, a1, o0, o1, base, top, round(top - base, 2), 'gabled')
        q[5] = 151
        return q
    p = [
        # the entrance block, its middle set back behind the columns
        P(s.ring([(-8, 8.6), (3.4, 8.6), (3.4, 19), (0.5, 19), (0.5, 17), (-5.1, 17), (-5.1, 19), (-8, 19)]), 0, 7.6),
        B(-8, 3.4, 8.6, 19, 7.6, 9.6),
        B(-5.1, 0.5, 17, 19, 0, 0.8),
        # its parapet, higher on the street side
        B(-8, 3.4, 18.3, 19, 9.6, 10.4),
        # pedestals and paired columns
        B(-5.1, -3.5, 17.6, 19, 0.8, 2.0),
        B(-1.1, 0.5, 17.6, 19, 0.8, 2.0),
        # the round roof light over the hall
        P(s.circle(-3.1, 12.6, 1.9, 20), 9.6, 10.8, 1.2, 'dome'),
        # the long gallery behind, hipped at its far end; its near end runs into the entrance block
        B(-7.7, 1.1, -16.7, 12, 0, 8.5, 2.1, 'hipped'),
        # the two side galleries, each with a ridged roof light
        B(1.1, 12.3, -16.6, -0.5, 0, 5.9),
        ridge(1.1, 12, -13.2, -8.4, 5.9, 7.5),
        ridge(1.1, 12, -6.6, -2, 5.9, 7.5),
        # a low lean-to on the car park side
        B(1.1, 3.3, -0.5, 8.6, 0, 3.3),
    ]
    for a in (-4.75, -3.9, -0.7, 0.15):
        p.append(P(s.circle(a, 18.3, 0.33, 12), 2.0, 7.6))
    for i in range(3):
        p.append(B(-4.8 + 0.3 * i, 0.2 - 0.3 * i, 19, 20.6 - 0.45 * i, round(0.2 * i, 1), round(0.2 * (i + 1), 1)))
    outer = [(-8, 19), (3.4, 19), (3.4, 8.6), (3.3, 8.6), (3.3, -0.5), (12.3, -0.5), (12.3, -16.6), (-7.7, -16.7), (-7.7, 8.6),
             (-8, 8.6)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 331,
            'g': ['###########',
                  '###########',
                  '...........',
                  '###########',
                  '###.#.#.###',
                  '###.#.#.###',
                  '#.#.#.#.#.#',
                  '###.#.#.###',
                  '###########',
                  '...#####...']}
