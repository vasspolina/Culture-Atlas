"""East Riding Theatre, 10 Lord Roberts Road, Beverley: a brick and stone Baptist church of 1910 and the hall behind it,
turned into a theatre that opened in 2014 (dates: Theatres Trust and Wikipedia).

Measured: ridges, eaves and flat roofs, from the Environment Agency's open 1 m lidar (first return), counted from the
pavement in front (9.0 m above sea) and moved about 1 m onto the OpenStreetMap outline (way 1021499215). The ground
falls about 0.5 m towards the back. The survey also shows the hall running about 1.5 m further back than the map has it.
Seen in photographs: the front, and both front corners. The back is known only from the survey and from above.
Estimated: the depth of the stone porch, the body and eaves of the louvred turret on the ridge (its top is measured, 14 m,
without the spike). Buttresses, the carved window and a chimney are left out.
`along` runs at 67.1 degrees (east-north-east along the front), `out` at 157.1 degrees (away from Lord Roberts Road).
"""


def draw(h):
    s = h.site(67.1, 53.8402, -0.42804)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, eave, top, way, base=0):
        q = B(a0, a1, o0, o1, base, top, round(top - eave, 2), 'gabled')
        q[5] = 67.1 if way == 'o' else 157.1     # the way the roof falls, square to its ridge
        return q
    bay = [(2.4, -21.6), (4.2, -21.6), (5.6, -20.3), (5.6, -18.6), (4.6, -17.4), (2.4, -17.4)]
    p = [
        # the church under one roof, with the stone ends of the front gable and the porch
        ridge(-8.5, 5, -21.7, -1.7, 5.6, 10.8, 'o'),
        B(-6.4, -5.2, -21.9, -20.8, 0, 7.9),
        B(1.4, 2.6, -21.9, -20.8, 0, 7.9),
        B(-5.4, 1.4, -22.7, -21.7, 0, 4.1),
        # the wing at the west end of the front, with a low flat annex
        ridge(-8.7, -4, -21.7, -17.8, 5.1, 7.4, 'a'),
        B(-9.8, -8.5, -21.2, -18.4, 0, 3.7),
        # the many-sided bay at the east corner and its roof
        P(s.ring(bay), 0, 5.2),
        P(s.ring([(1.2, -21.8), (4.3, -21.8), (5.9, -20.4), (5.9, -18.5), (4.8, -17.2), (1.2, -17.2)]), 5.2, 7.3, 2.1, 'pyramidal'),
        # small cross gables towards the back of the church
        ridge(-9.1, 5.8, -7, -3, 5.7, 7.5, 'a'),
        # the turret
        B(-2.7, -0.9, -16.9, -15.1, 9, 12.5),
        B(-3.3, -0.3, -17.5, -14.5, 12.5, 14.0, 1.5, 'pyramidal'),
        # the range behind the church
        ridge(-6.2, 2.4, -1.7, 4.6, 5.5, 9.4, 'o'),
        B(-8.6, -6.2, -1.7, 4.4, 0, 6.0),
        # the hall, with lower rooms on both sides
        B(-4.6, 3.6, 4.6, 18.8, 0, 5.6),
        ridge(-3.6, 2.4, 4.6, 18.8, 5.6, 7.7, 'o', 5.6),
        B(-8.8, -4.6, 4.4, 17.2, 0, 3.1),
        B(2.4, 5.2, -1.7, 1, 0, 3.2),
        B(2.4, 7.6, 1, 19.4, 0, 3.1),
        B(3.6, 7.8, 19.4, 22.8, 0, 2.6),
    ]
    outer = [(-9.8, -21.2), (-8.7, -21.7), (-5.4, -21.7), (-5.4, -22.7), (1.4, -22.7), (1.4, -21.7), (4.2, -21.6), (5.6, -20.3), (5.6, -18.6),
             (5, -17.8), (5, -7), (5.8, -7), (5.8, -3), (5.2, -3), (5.2, 1), (7.6, 1), (7.8, 22.8), (3.6, 22.8), (3.6, 18.8), (-4.6, 18.8),
             (-4.6, 17.2), (-8.8, 17.2), (-8.6, -3), (-9.1, -3), (-9.1, -7), (-8.5, -7), (-8.7, -18.4), (-9.8, -18.4)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 172,
            'g': ['.....#.....',
                  '....###....',
                  '.....#.....',
                  '....###....',
                  '...#####...',
                  '.#########.',
                  '####...####',
                  '#.#.....#.#',
                  '###########',
                  '####.#.####']}
