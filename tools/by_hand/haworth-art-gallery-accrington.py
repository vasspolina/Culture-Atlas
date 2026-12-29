"""Haworth Art Gallery, Haworth Park, Accrington: a stone house by Walter Brierley, built 1908-9, a gallery since 1921.

Measured: every roof and parapet height, from the Environment Agency's open 1 m lidar (first return), counted from the
terrace at the front door (216.5 m above sea) and shifted about 1.6 m onto the OpenStreetMap outline (way 288010239),
which gives the plan. The bay on the south end is not on that outline. The flat block on the north side stands about 2 m further out in the survey than on the map and is
placed from the survey.
Seen in photographs: the entrance front with its four gables, two bays and porch tower, and the south end from the garden.
Estimated: eaves hidden behind parapets, within about 0.4 m. The garden terrace, its stairs and the chimneys are left out.
`along` runs at 149.5 degrees (south-south-east along the front), `out` at 239.5 degrees (away from the entrance front).
"""


def draw(h):
    s = h.site(149.5, 53.74039, -2.35441)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, eave, top, way):
        q = B(a0, a1, o0, o1, 0, top, round(top - eave, 2), 'gabled')
        q[5] = 239.5 if way == 'a' else 149.5     # the way the roof falls, square to its ridge
        return q
    p = [
        # the long range behind, its ridge parallel to the front
        ridge(-13.7, 19.1, -0.2, 5.9, 7.1, 9.6, 'a'),
        # four gables to the front; the outer two are the larger, and the northern one runs through to the back
        ridge(-9, -3, -8, 13.2, 7.2, 9.5, 'o'),
        ridge(-3, 0.9, -6.2, 2.8, 7.1, 8.7, 'o'),
        ridge(4.1, 8.3, -6.2, 2.8, 7.1, 8.8, 'o'),
        ridge(8.3, 14.2, -7.8, 2.8, 7.2, 9.4, 'o'),
        # the porch tower and the flat roof behind it
        B(0.9, 4.1, -8.8, -5.4, 0, 7.6),
        B(0.9, 4.1, -5.4, -0.2, 0, 6.7),
        # canted bays, two in front and one on the south end
        P(s.ring([(-7.9, -8), (-7, -9.7), (-4.2, -9.7), (-3.3, -8)]), 0, 7.2),
        P(s.ring([(9.1, -7.8), (10, -9.6), (12.9, -9.6), (13.8, -7.8)]), 0, 7.2),
        P(s.ring([(19.1, 0.6), (20.7, 1.7), (20.7, 4.2), (19.1, 5.3)]), 0, 7.4),
        # flat-roofed blocks at both ends of the front
        B(-11.4, -9, -6, -0.2, 0, 7.4),
        B(14.2, 17.3, -7.7, -4.8, 0, 6.9),
        # the back corner, with its own gable to the north
        B(-13.7, -9, 5.9, 8.2, 0, 6.9),
        ridge(-13.7, -9, 8.2, 12.8, 7.1, 8.9, 'a'),
        # the one-storey service wing
        ridge(-8.3, -1.9, 13.2, 19.4, 3.2, 4.6, 'o'),
        ridge(-16.2, -1.9, 16.9, 21.9, 3.3, 4.7, 'a'),
    ]
    outer = [(-13.7, -0.2), (-11.4, -0.2), (-11.4, -6), (-9, -6), (-9, -8), (-7.9, -8), (-7, -9.7), (-4.2, -9.7),
             (-3.3, -8), (-3, -8), (-3, -6.2), (0.9, -6.2), (0.9, -8.8), (4.1, -8.8), (4.1, -6.2), (8.3, -6.2),
             (8.3, -7.8), (9.1, -7.8), (10, -9.6), (12.9, -9.6), (13.8, -7.8), (17.3, -7.7), (17.3, -4.8), (14.2, -4.8),
             (14.2, -0.2), (19.1, -0.2), (19.1, 0.6), (20.7, 1.7), (20.7, 4.2), (19.1, 5.3), (19.1, 5.9), (-3, 5.9), (-3, 13.2), (-1.9, 13.2), (-1.9, 21.9), (-16.2, 21.9),
             (-16.2, 16.9), (-8.3, 16.9), (-8.3, 13.2), (-9, 13.2), (-9, 12.8), (-13.7, 12.8)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 240,
            'g': ['.#.......#.',
                  '###.....###',
                  '####.#.####',
                  '###########',
                  '#.#.###.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########']}
