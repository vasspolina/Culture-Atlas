"""Fondation Louis Vuitton, 8 avenue du Mahatma Gandhi, Bois de Boulogne (Frank Gehry, Gehry Partners, 2006 to 2014).

OpenStreetMap outlines the building as one block with no height, and its outline stops some 30 m short of the east end
(the big sail over the auditorium). Drawn instead from an aerial photograph (Esri World Imagery, zoom 19), which gives
the plan of every sail; from photographs on Wikimedia Commons: from the Jardin d'Acclimatation to the north ("Fondation
Louis Vuitton 5.jpg"), from the third level of the Eiffel Tower to the south-east, along the east pool ("Fondation Louis
Vuitton reflected.jpg") and from the Mare Saint-James; and from published figures: 46 m overall (Paris je t'aime,
PSS-Archi), a white "iceberg" of a 9 m ground floor, a 6 m plant level and a 9 m upper floor with 9 m light wells above
(French Wikipedia), wrapped in twelve glass sails. The plan positions are read off the aerial photograph; the height
of each sail other than the tallest, and the heights the sails start from, are estimates from the photographs: the
sail over the auditorium at the east end rises highest, the western sails stand lower, the long sail on the south side
sweeps down almost to the terrace. Each sail is five stacked layers that shrink towards its high point, so its top
curves. `along` runs east-north-east with avenue du Mahatma Gandhi (bearing 76); `out` runs south-south-east, towards
the avenue, whose kerb lies at out = 46. The pin (along 0, out 0) is on the building, under the central western sail.
"""


def draw(h):
    s = h.site(76, 48.876667, 2.263333)
    part = h.part
    p = []
    # The iceberg: the white body under the sails. Ground floor and plant level across the whole plan, the upper floor
    # under the western sails, and the auditorium block under the east sail.
    p.append(part(s.ring([(-54, -36), (-16, -32), (16, -20), (30, -6), (31, 36), (12, 39), (-6, 31), (-36, 4), (-56, -14)]), 0, 9.0))
    p.append(part(s.ring([(28, -4), (78, -6), (91, 15), (79, 27), (36, 36)]), 0, 15.0))
    p.append(part(s.ring([(-46, -32), (-18, -28), (12, -12), (8, 10), (-12, 13), (-32, -2), (-48, -14)]), 9.0, 24.0))
    p.append(part(s.ring([(10, -18), (28, -6), (28, 22), (10, 22)]), 9.0, 24.0))
    # The light wells and stair towers that stand clear of the sails in the middle of the building.
    p.append(part(s.ring([(10, 6), (20, 7), (22, 15), (14, 18), (8, 13.5)]), 0, 33.0))
    p.append(part(s.ring([(19, 23), (27, 27), (26, 37), (18, 36), (16, 30)]), 0, 28.0))
    p.append(part(s.ring([(20, -5), (31, -2), (30, 10), (20, 6)]), 0, 30.0))

    def sail(pts, base, top, peak):
        """A glass sail as five layers, each smaller towards its high point `peak`."""
        for f, z0, z1 in ((1.0, 0.0, 0.35), (0.8, 0.35, 0.6), (0.6, 0.6, 0.78), (0.4, 0.78, 0.91), (0.22, 0.91, 1.0)):
            ring = [(peak[0] + (a - peak[0]) * f, peak[1] + (o - peak[1]) * f) for a, o in pts]
            p.append(part(s.ring(ring), round(base + (top - base) * z0, 1), round(base + (top - base) * z1, 1)))
    # The east sail over the auditorium, the largest and the highest: 46 m.
    sail([(27, -2), (50, -11.5), (79, -5), (93.5, 16.5), (80, 29.5), (35.5, 38.5), (28.5, 24.5)], 13.0, 46.0, (76, 6))
    # The north sail beside it, falling towards the Jardin.
    sail([(16, -21), (75, -7), (71, 9), (27, -2)], 10.0, 30.0, (58, -4))
    # The western sails: the big central one over the pin, the one at the west end over the cascade, the long one on
    # the south side and the small one at the south-west corner of the court.
    sail([(-15.5, -33), (2, -29.5), (18.5, -8), (3.5, 12.5), (-11.5, 14.5), (-28, -7.5)], 14.0, 40.0, (0, -14))
    sail([(-53.5, -42.5), (-35.5, -43), (-15.5, -26), (-25.5, -9), (-44.5, -5.5), (-56.5, -31)], 10.0, 34.0, (-40, -34))
    sail([(-53, -20), (-34.5, 3), (-5.5, 32.5), (-17, 29.5), (-47.5, 5.5), (-56, -12.5)], 4.0, 26.0, (-44, -6))
    sail([(-4, 18.5), (8.5, 24), (12.5, 41), (1.5, 37)], 4.0, 22.0, (6, 26))
    # The ground it covers: the sails' plan, from the aerial photograph.
    o = s.ring([(-56.5, -31), (-53.5, -42.5), (-35.5, -43), (-15.5, -33), (2, -29.5), (16, -21), (50, -11.5), (79, -5),
                (93.5, 16.5), (80, 29.5), (35.5, 38.5), (12.5, 41), (1.5, 37), (-5.5, 32.5), (-17, 29.5), (-47.5, 5.5),
                (-56, -12.5)])
    # Its mark: the sails seen from the Jardin, the high east sail at the left, over the white body.
    mark = ['...#.......',
            '..####.....',
            '.#####.##..',
            '#####.####.',
            '####.######',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Jardin d'Acclimatation to the north, looking south-south-east along the whole length of the sails.
    return {'o': [o], 'p': p, 'v': 166, 'g': mark}
