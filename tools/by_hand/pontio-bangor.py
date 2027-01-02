"""Pontio Arts and Innovation Centre, Deiniol Road, Bangor: theatre tower, entrance wing and the wing up the hill.

Outline: OpenStreetMap way 850538840. Heights: Welsh Government 1 m lidar, laid on the outline with a shift of 2.5 m,
all measured from the paved terrace at the lower entrance: entrance wing 13.9 m, back wings 20.1 to 25.1 m, theatre
tower 26.7 m, wing up the hill 26.5 to 27.4 m. The hill rises about 22 m along the building, so the upper wing really
stands only one to three storeys out of the slope; the drawing has level ground. A sunken strip 24 m
high behind the tower's east wall is filled in, as photographs show that wall at full height. Roof lights, plant, the timber slats
and the terrace steps are left out.
`along` runs roughly east along Deiniol Road, `out` runs south, down the hill.
"""


def draw(h):
    s, p = h.site(97, 53.22776, -4.129971), h.part
    plan = [(-36, 12), (-35.2, 29.3), (-21.6, 29.3), (-21.4, 45.5), (-19.4, 45.7), (-19.3, 53.3), (8.4, 53.1), (7.6, 38.2),
            (12, 38), (12.6, 42.6), (19.2, 40.6), (22.3, 12.6), (37.2, -10), (36.9, -11.7), (22.3, -11), (11.2, 4),
            (-4, 4.8), (-4, 0), (6.3, -15), (6.6, -37.2), (9.4, -37.5), (9.4, -49.3), (6, -49.5), (5.7, -54.6),
            (0.3, -54), (-10.8, -30), (-10.9, -17), (-19, -13)]
    parts = [
        p(s.ring([(7.6, 4.3), (11.2, 4), (22.3, -11), (36.9, -11.7), (37.2, -10), (22.3, 12.6), (19.2, 40.6), (12.6, 42.6), (12, 38), (7.6, 38.2)]), 0, 13.9),
        p(s.ring([(-36, 12), (-35.2, 29.3), (-19.3, 29.3), (-19.3, 12), (-9, 4.7), (-4, 4.7), (-4, 0), (4, -11.6), (-10.9, -17), (-19, -13)]), 0, 20.4),
        p(s.ring([(-25.5, 29.3), (-25.5, 9.5), (-17.5, -3), (-12.5, -13.5), (1.2, -13.5), (-7.6, -2.5), (-7.6, 15), (-19, 29.3)]), 20.4, 25.1),
        p(s.ring([(-7.8, -2), (-4, 0), (-4, 4.7), (7.6, 4.3), (7.6, 22), (-9, 15)]), 0, 20.1),
        p(s.ring([(-10.9, -12.5), (-10.8, -30), (-8.2, -35.6), (6.6, -35.6), (6.3, -16), (3.6, -12.5)]), 0, 26.5),
        p(s.ring([(-8.2, -35.6), (0.3, -54), (5.7, -54.6), (6.6, -35.6)]), 0, 27.4),
        p(s.ring([(5.7, -49.5), (9.4, -49.3), (9.4, -37.5), (6.3, -37.2)]), 0, 23.2),
        p(s.ring([(-19.3, 13.7), (-9, 14), (7.6, 23), (8.2, 53.1), (-16.5, 53.3), (-16.5, 46.5), (-19.3, 46.5)]), 0, 26.7),
        p(s.box(-19.3, -16.5, 46.5, 53.3), 0, 19.2),
        p(s.box(-21.5, -19.3, 29.3, 45.6), 0, 6.4),
    ]
    return {'o': [s.ring(plan)], 'p': parts, 'v': 330,
            'g': ['.####......',
                  '#####......',
                  '######.....',
                  '######.....',
                  '##.########',
                  '##.########',
                  '###.#######',
                  '######...##',
                  '######...##']}
