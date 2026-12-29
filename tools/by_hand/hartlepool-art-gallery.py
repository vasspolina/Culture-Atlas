"""Hartlepool Art Gallery, Church Square: the former Christ Church of 1854, a gallery since the 1990s, with a tall west tower and
stair turret, a cross-shaped body of steep tiled roofs and an apse. The town's visitor desk is inside the gallery; the
building has no other user.

Measured: every roof height and the plan of the tower, porches and roofs, from the Environment Agency's open 1 m lidar
(first return), counted from the paving at the tower (9.0 m above sea) and moved 1.8 m north onto the OpenStreetMap outline
(way 49801753), which has no north-east porches. The top of the turret is the published 120 ft (36.6 m); the survey
caught it at 34.9 m.
Seen in photographs: the north, south and west sides and the apse. Estimated: the lower edges of the small porch roofs.
The louvred ventilation turret on the crossing, the chimney, buttresses, crosses and battlements are left out.
`along` runs at 67.4 degrees (from the tower to the apse), `out` at 157.4 degrees (south).
"""


def draw(h):
    s = h.site(67.4, 54.685731, -1.209507)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, eave, top, way):
        q = B(a0, a1, o0, o1, 0, top, round(top - eave, 2), 'gabled')
        q[5] = 67.4 if way == 'a' else 157.4     # the way the roof falls, square to its ridge
        return q
    p = [
        # the tower, its stair turret with a stone cap, and the west door's gable
        B(-21.2, -14.6, -1.4, 5.4, 0, 30.4),
        P(s.circle(-14.9, 4.3, 1.5, 8), 0, 31.6),
        P(s.circle(-14.9, 4.3, 1.5, 8), 31.6, 36.6, 5, 'cone'),
        ridge(-22.8, -21.2, -0.6, 4.6, 2.6, 6, 'o'),
        # nave and choir under one ridge, and the apse
        ridge(-14.6, 20.7, -2.9, 6.8, 6.4, 11.8, 'o'),
        P(s.ring([(20.7, 6.4), (24.3, 3.7), (24.3, 0.3), (20.7, -2.5), (17.1, 0.3), (17.1, 3.7)]), 0, 11.7, 5.1, 'pyramidal'),
        # the transepts
        ridge(3.2, 13, -12.3, 15.8, 6.2, 11, 'a'),
        # the side roofs in the corners between them
        ridge(-2.7, 8, -9.4, -2.4, 5.9, 9.2, 'o'),
        ridge(8, 18.2, -9.4, -2.4, 5.9, 9.2, 'o'),
        ridge(-2.7, 8, 5.7, 12.6, 5.6, 9.3, 'o'),
        ridge(8, 18, 5.7, 12.6, 5.6, 9.3, 'o'),
        # the porches
        ridge(13, 16.8, 12.4, 14.7, 2.8, 4.9, 'a'),
        ridge(11.4, 16.8, -14.4, -9.4, 3, 5.9, 'a'),
        ridge(16.8, 19.2, -11.2, -8, 2.4, 3.7, 'o'),
    ]
    outer = [(-22.8, -0.6), (-21.2, -0.6), (-21.2, -1.4), (-14.6, -1.4), (-14.6, -2.9), (-2.7, -2.9), (-2.7, -9.4), (3.2, -9.4), (3.2, -12.3),
             (11.4, -12.3), (11.4, -14.4), (16.8, -14.4), (16.8, -11.2), (19.2, -11.2), (19.2, -8), (18.2, -8), (18.2, -2.9), (20.7, -2.9),
             (24.3, 0.3), (24.3, 3.7), (20.7, 6.8), (18, 6.8), (18, 12.6), (16.8, 12.6), (16.8, 14.7), (13, 14.7), (13, 15.8), (3.2, 15.8), (3.2, 12.6),
             (-2.7, 12.6), (-2.7, 6.8), (-14.6, 6.8), (-14.6, 5.8), (-15.4, 5.8), (-15.4, 5.4), (-21.2, 5.4), (-21.2, 4.6), (-22.8, 4.6)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 200,
            'g': ['........#..',
                  '........##.',
                  '........##.',
                  '........##.',
                  '....#...##.',
                  '.#.###.###.',
                  '##########.',
                  '####.#####.',
                  '#.###.#.##.',
                  '#.#.#.#.##.']}
