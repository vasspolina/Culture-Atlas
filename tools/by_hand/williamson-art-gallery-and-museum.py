"""Williamson Art Gallery and Museum, Slatey Road, Birkenhead: one-storey brick galleries round a court.

Measured: the plan from OpenStreetMap (relation 2080077), checked on the aerial (which leans about 3 m); every height
from the Environment Agency's open 1 m lidar (first return), shifted 1.5 m east and 1.5 m north onto the map outline,
and counted from the ground at the entrance on Slatey Road (38.1 m above sea; the ground falls 3 m to the east side).
Seen in photographs: the Slatey Road front with its portico and steps, and the long side to Balls Road.
Estimated: the depth of the portico recess, the size of the columns and the number of steps.
`along` runs at 70 degrees (east-north-east, away from Slatey Road), `out` at 160 degrees (towards Balls Road).
"""


def draw(h):
    s = h.site(70, 53.38468, -3.039918)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, base, eave, top, way):
        q = P(s.box(a0, a1, o0, o1), base, top, round(top - eave, 2), 'gabled')
        q[5] = 160 if way == 'a' else 70     # the way the roof falls, square to its ridge
        return q
    outer = [(-16.4, 7.3), (21.9, 6.6), (21.7, -2.4), (20.4, -2.4), (19.9, -25.4), (21.2, -25.5), (20.8, -42.6),
             (19.8, -42.6), (19.4, -57.4), (-17.7, -56.1), (-17.4, -40.8), (-20.8, -40.7), (-20.5, -24.7), (-17.1, -24.7)]
    p = [
        # the galleries, by wing, up to their flat roofs
        B(-16.6, 21.3, -10.8, 6.9, 0, 5.8),
        B(-17.2, -6.6, -24.7, -10.8, 0, 5.8),
        B(12, 20, -24, -10.8, 0, 5.8),
        B(-6.6, 12, -28.5, -21.5, 0, 4.6),
        B(-4.7, 20.4, -41, -28.5, 0, 5.8),
        B(-4.7, 12, -48, -41, 0, 4.5),
        B(12, 19.6, -48, -41, 0, 5.8),
        B(-17.5, 19.4, -56.6, -48, 0, 5.8),
        B(-17.5, -4.7, -48, -40.8, 0, 5.8),
        # the parapet along the streets
        B(-16.6, -15.8, -24.7, 6.9, 5.8, 7.8),
        B(-16.6, 21.7, 6.1, 6.9, 5.8, 7.6),
        B(-17.6, -16.8, -56.1, -40.8, 5.8, 7.4),
        # raised corner blocks on the Balls Road side
        B(-13.6, -9.6, 0.6, 5.2, 5.8, 8.0),
        B(15.4, 20.4, -0.5, 4, 5.8, 7.9),
        # raised roof lights
        B(-7.4, 0.8, -8, -5, 5.8, 7.8),
        B(4, 12.4, -8, -5, 5.8, 7.8),
        ridge(-8, 13, -4, 1.4, 5.8, 5.9, 7.2, 'a'),
        ridge(-8, 13, 3.2, 6.1, 5.8, 5.9, 7.4, 'a'),
        ridge(14, 20, -24, -4, 5.8, 6.0, 7.5, 'o'),
        ridge(12.6, 19.4, -56, -41, 5.8, 6.0, 7.4, 'o'),
        ridge(-4.5, 12.4, -38.8, -32.8, 5.8, 5.9, 7.2, 'a'),
        ridge(-8, 12.4, -56, -51.6, 5.8, 6.1, 7.2, 'a'),
        # the entrance block, its front wall set back between the piers of the portico
        B(-19.4, -4.7, -40.8, -24.7, 0, 7.0),
        B(-20.8, -19.4, -40.8, -37.6, 0, 8.0),
        B(-20.8, -19.4, -27.9, -24.7, 0, 8.0),
        B(-20.8, -19.4, -37.6, -27.9, 0, 1.0),
        B(-20.8, -19.4, -37.6, -27.9, 5.9, 8.0),
        B(-19.4, -4.7, -40.8, -38.4, 7.0, 8.0),
        B(-19.4, -4.7, -27, -24.7, 7.0, 8.0),
        B(-19.4, -17.8, -38.4, -27, 7.0, 8.0),
        B(-6.9, -4.7, -38.4, -27, 7.0, 8.1),
        ridge(-17.4, -7.2, -38, -28, 7.0, 7.7, 9.5, 'a'),
    ]
    # its columns, singly by the door and in pairs at the ends
    for o in (-37.0, -36.0, -33.9, -31.6, -29.5, -28.5):
        p.append(P(s.circle(-20.3, o, 0.36, 12), 1.0, 5.9))
    # steps up from Slatey Road
    for i in range(4):
        p.append(B(-24.0 + i * 0.8, -20.8, -37.6, -27.9, 0.25 * i, 0.25 * (i + 1)))
    return {'o': [s.ring(outer)], 'p': p, 'v': 95,
            'g': ['###########',
                  '###########',
                  '...........',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.###.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
