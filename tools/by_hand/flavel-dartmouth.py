"""The Flavel, Flavel Place, Dartmouth: arts centre and library under four parallel gables, two of them glazed.

Outline: OpenStreetMap way 515334207, whose sides agree with the lidar to about 1 m. Heights: Environment Agency 1 m
lidar, laid on the map with a shift of 5 m, measured from the paving of Flavel Place: ridges 9.7 to 10.4 m, stair
tower 9.5 m, low corner at the back 3.8 m. The laser passes through the glazed corner, so its shape and the depth of
the gables (valleys about 8 m, outer eaves the same) are read from photographs of the front. Estimated: the steps,
counted in photographs. Left out: the separate low building behind, signs, rails and roof plant.
`along` runs east-north-east, towards the front, `out` runs south-south-east along it.
"""


def draw(h):
    s, p = h.site(72, 50.352059, -3.579179), h.part
    parts = [
        p(s.box(-15.3, 6.2, 0.7, 5.4), 0, 9.9, 1.9, 'gabled'),
        p(s.box(-15.3, 6.2, 5.4, 10.6), 0, 10.4, 2.1, 'gabled'),
        p(s.box(-15.3, 6.2, 10.6, 15.9), 0, 10.4, 2.1, 'gabled'),
        p(s.box(-15.3, -9.4, -1.5, 0.7), 0, 8),
        s.slope([(-15.3, 0.7), (-9.4, 0.7)], [(-15.3, -1.5), (-9.4, -1.5)], 8, 9.7),
        p(s.box(-9.4, 6.2, -4, 0.7), 0, 9.9, 1.9, 'gabled'),                          # the glazed corner gable
        p(s.box(-2.6, 0.5, -4.8, -1.4), 0, 9.5),                                      # stair tower
        p(s.box(-15.3, -9.4, -4.4, -1.5), 0, 3.8),
        p(s.box(6.2, 7.6, -0.6, 5.2), 0, 0.2), p(s.box(6.2, 7.2, -0.6, 5.2), 0.2, 0.4), p(s.box(6.2, 6.8, -0.6, 5.2), 0.4, 0.6),   # steps
    ]
    return {'o': [s.ring([(-15.3, -4.4), (-9.4, -4.4), (-9.4, -4), (-2.6, -4), (-2.6, -4.8), (0.5, -4.8), (0.5, -4), (6.2, -4), (6.2, -0.6), (7.6, -0.6), (7.6, 5.2), (6.2, 5.2), (6.2, 15.9), (-15.3, 15.9)])],
            'p': parts, 'v': 222,
            'g': ['.......#...',
                  '.#..#.###..',
                  '###########',
                  '######.#.##',
                  '###.##.#.##',
                  '######.#.##',
                  '###.##.#.##',
                  '######.#.##',
                  '###########']}
