"""Abbot Hall, Kendal: a Georgian villa of 1759 (date from OpenStreetMap) by the river Kent, now an art gallery.

Measured: every height, from the Environment Agency's open 1 m lidar (first return), counted from the lawn in front
(42.2 m above sea) and shifted 3.5 m north and 0.5 m west onto the OpenStreetMap outline (way 70954799), which the
aerial confirms. The outline leaves out the two canted bays and the one-storey blocks at both ends; they are placed from
the lidar and the aerial.
Seen in photographs: the river front with its bays and steps, and the entrance court behind.
Estimated: the angle of the bays, the steps, and the width of the two wings within about 1 m (lidar and map differ).
`along` runs at 2.6 degrees (north along the front), `out` at 92.6 degrees (towards the lawn and the river).
"""


def draw(h):
    s = h.site(2.6, 54.32299, -2.74406)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def low(a0, a1, o0, o1):
        q = B(a0, a1, o0, o1, 0, 4.7, 0.9, 'gabled')
        q[5] = 2.6
        return q
    p = [
        # the middle block, flat behind its parapet, with a low lead roof rising inside it
        B(-9, 8.6, -0.3, 11.6, 0, 10.5),
        B(-7.6, 7.2, 1.2, 10.4, 10.5, 11.4, 0.9, 'hipped'),
        B(-5.6, 5.4, 3.2, 8.4, 10.5, 12.1),
        # the two wings round the court, with hipped roofs
        B(-16.2, -9, -8.5, 10.2, 0, 10.3, 1.4, 'hipped'),
        B(8.6, 15.9, -8.3, 10.2, 0, 10.3, 1.4, 'hipped'),
        # one-storey blocks at the ends
        low(-21, -16.2, -5.5, 9.4),
        low(15.9, 21.2, -6, 9.8),
        # steps up to the garden door
        B(-1.4, 1, 11.6, 13.6, 0, 1.6),
    ]
    for i in range(3):
        t = round(1.2 - 0.4 * i, 1)
        p.append(B(-2.1 - 0.7 * i, -1.4 - 0.7 * i, 11.6, 13.2, 0, t))
        p.append(B(1 + 0.7 * i, 1.7 + 0.7 * i, 11.6, 13.2, 0, t))
    # two canted bays, the full height of the house
    for a0, a1 in ((-8.8, -3.4), (3, 8.4)):
        p.append(P(s.ring([(a0, 11.6), (a1, 11.6), (a1 - 1.5, 14), (a0 + 1.5, 14)]), 0, 10.5))
    outer = [(-21, -5.5), (-16.2, -5.5), (-16.2, -8.5), (-9, -8.5), (-9, -0.3), (8.6, -0.3), (8.6, -8.3), (15.9, -8.3),
             (15.9, -6), (21.2, -6), (21.2, 9.8), (15.9, 9.8), (15.9, 10.2), (8.6, 10.2), (8.6, 11.6), (8.4, 11.6),
             (6.9, 14), (4.5, 14), (3, 11.6), (-3.4, 11.6), (-4.9, 14), (-7.3, 14), (-8.8, 11.6), (-9, 11.6), (-9, 10.2),
             (-16.2, 10.2), (-16.2, 9.4), (-21, 9.4)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 273,
            'g': ['...........',
                  '..#######..',
                  '..#######..',
                  '..#.#.#.#..',
                  '###########',
                  '###.###.###',
                  '#.#.#.#.#.#',
                  '###########']}
