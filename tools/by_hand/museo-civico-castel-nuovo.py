"""Castel Nuovo (Maschio Angioino), Naples: five round towers and a great square hall on a battered stone base.

The plan is OpenStreetMap's (relations 15009683 and 62239, with the parts mapped inside them): the base with its walk, the
towers, the wings and the hall. A nearly vertical Esri picture (release of 1 November 2023) agrees with it once each roof is
moved back by its lean. Seen in photographs from the air and from the ground on all sides (alamy, nomadotravel) and from
inside the court.
Estimated: all heights. The front of the hall and chapel on the court is 35 m wide on the plan and measures 29 m high in a
photograph taken straight at it. The towers, 18.4 m across on the plan, come to 34 to 36 m above the walk in three
photographs, and their lean in the satellite picture, set against the hall's, gives the same; the north-eastern one, joined
to the hall, stands barely above its roof. The wings are 21 to 23 m, the lower rooms on the sea side 7 to 17 m. The base is taken as 13 m high, from two photographs. Heights count from its foot, on the
side of the sea and the dry moat, so the court and the entrance lie at 13 m.
Left out: the bridge to the gate, the stair in the court, the battlements, and the carving of the marble arch between two
western towers, which is drawn as a plain block with its rounded top.
`along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90, 40.8385, 14.2530)
    p = []

    def ring(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))

    def disk(a, o, r, base, top, roof=0, shape='', n=36):
        p.append(h.part(s.circle(a, o, r, n), base, top, roof, shape))

    B = 13.0                                         # the walk on the base, and the court
    base = [(69.7, 56.1), (72.6, 58.5), (63.8, 67.4), (54.9, 60.6), (41.7, 71.9), (41.1, 74.2), (38.5, 78.2), (34.7, 81.2),
            (30.1, 82.8), (25.3, 82.7), (20.7, 81.0), (17.0, 77.9), (14.5, 73.8), (13.5, 69.0), (13.9, 65.4), (-22.6, 37.9),
            (-25.7, 39.0), (-30.5, 38.9), (-35.1, 37.2), (-38.8, 34.1), (-41.3, 30.0), (-42.3, 25.2), (-41.9, 21.6),
            (-40.7, 18.1), (-38.6, 15.1), (-36.8, 13.6), (-37.8, 11.8), (-36.5, 8.0), (-34.3, 7.5), (-35.0, 4.1), (-34.7, 0.5),
            (-33.4, -3.0), (-31.3, -6.0), (-28.6, -8.3), (-25.3, -10.0), (-21.7, -10.7), (-19.5, -10.5), (-18.5, -13.6),
            (-21.9, -16.4), (-24.4, -20.6), (-25.4, -25.3), (-25.0, -29.0), (-23.7, -32.4), (-21.6, -35.4), (-18.9, -37.8),
            (-15.6, -39.4), (-12.0, -40.1), (-8.3, -39.9), (-4.8, -38.7), (-1.8, -36.8), (0.7, -34.1), (2.8, -29.7),
            (3.2, -26.1), (52.0, -13.2), (50.1, -6.3), (51.1, -6.0), (62.9, -2.6), (63.5, -7.1), (64.8, -10.5), (66.8, -13.6),
            (69.6, -15.9), (72.9, -17.5), (76.5, -18.3), (80.2, -18.0), (83.7, -16.9), (86.7, -14.9), (89.2, -12.2),
            (91.3, -7.9), (91.8, -3.0), (90.7, 1.7), (88.1, 5.8), (84.3, 8.7), (82.6, 9.4), (75.4, 34.3), (75.2, 36.3),
            (77.2, 37.8), (77.4, 38.9), (77.0, 40.3), (75.1, 41.1), (73.4, 46.4), (74.0, 47.9), (73.7, 49.4), (72.8, 50.3),
            (71.2, 50.6)]
    ring(base, 0, B)
    # The five towers: a spreading foot, a shaft, and the crown that stands out on brackets.
    for a, o, foot, top in ((-28.6, 26.0, 13.7, 48.0), (-20.9, 3.2, 14.1, 47.0), (-11.2, -25.6, 14.5, 48.0),
                            (27.8, 70.1, 14.3, 49.0), (77.8, -4.3, 14.0, 44.5)):
        for i, grow in enumerate((2.4, 1.6, 0.8)):
            disk(a, o, foot + grow, i * 3.2, (i + 1) * 3.2)
        disk(a, o, 9.2, B, top - 3.6)
        disk(a, o, 10.0, top - 3.6, top)
    # The marble arch between the two western towers.
    ring([(-27.2, 9.6), (-28.4, 13.1), (-29.6, 16.8), (-29.6, 17.9), (-22.4, 20.1), (-20.7, 20.7), (-17.7, 11.9), (-26.4, 8.9)], B, 43.5)
    ring([(-26.9, 10.4), (-28.9, 16.6), (-26.2, 17.5), (-24.2, 11.3)], 43.5, 46.5, 3.0, 'round')
    # The wall between the other two, set back, with its gallery.
    ring([(-5.0, -20.6), (-10.8, -17.9), (-11.6, -16.5), (-15.5, -4.4), (-13.1, -1.3), (-11.1, -0.6)], B, B + 20)
    # The west and north wings, with a round stair turret where they meet.
    ring([(-5.0, -20.6), (0.1, -8.1), (-8.4, 19.2), (-10.3, 24.6), (-20.9, 21.2), (-17.7, 11.9), (-13.1, -1.3)], B, B + 22.5)
    ring([(-5.0, -20.6), (51.1, -6.0), (47.9, 5.5), (0.1, -8.1)], B, B + 22.5)
    ring([(8.0, -17.0), (50.8, -5.9), (48.2, 4.2), (4.8, -6.8)], B + 22.5, B + 24.5, 2.0, 'gabled')
    disk(-2.6, -8.6, 3.0, B, B + 26, n=20)
    # The south wing under its long roof.
    ring([(-20.9, 21.2), (-10.3, 24.6), (-9.8, 23.4), (29.3, 52.4), (23.1, 61.6), (-19.8, 28.7), (-19.3, 26.6)], B, B + 21)
    ring([(-9.6, 24.2), (29.0, 52.8), (23.4, 61.0), (-15.6, 31.4)], B + 21, B + 23, 2.0, 'gabled')
    # The great hall and the chapel, one tall block, with the glass star over the vault.
    ring([(51.1, -6.0), (67.6, -1.3), (84.9, 1.4), (82.6, 9.4), (75.4, 34.3), (75.2, 36.3), (77.2, 37.8), (77.0, 40.3),
          (75.1, 41.1), (73.4, 46.4), (74.0, 47.9), (72.8, 50.3), (71.2, 50.6), (69.2, 48.1), (45.4, 40.3), (37.4, 38.7),
          (37.1, 37.4), (38.2, 36.4), (42.5, 24.6), (47.3, 7.6)], B, B + 29)
    ring([(41.2, 28.2), (74.6, 37.6), (72.2, 46.8), (45.4, 40.3), (38.0, 38.4)], B + 29, B + 30)
    disk(62.0, 16.2, 11.5, B + 29, B + 31.5, 2.5, 'cone', 16)
    # The lower rooms on the sea side, between the hall and the south tower.
    ring([(29.3, 52.4), (37.4, 38.7), (39.9, 38.6), (45.4, 40.3), (34.6, 56.3)], B, B + 15)
    ring([(34.6, 56.3), (45.4, 40.3), (68.4, 58.0), (69.7, 56.1), (72.6, 58.5), (63.8, 67.4), (54.9, 60.6), (45.2, 52.9),
          (39.6, 60.0)], B, B + 14)
    ring([(47.0, 41.5), (68.0, 57.7), (63.6, 63.8), (42.6, 47.4)], B + 14, B + 17, 3.0, 'gabled')
    ring([(29.3, 52.4), (34.6, 56.3), (39.6, 60.0), (45.2, 52.9), (54.9, 60.6), (41.7, 71.9), (39.8, 73.5), (32.9, 62.7),
          (23.1, 61.6)], B, B + 10)
    ring([(69.7, 56.1), (71.2, 50.6), (69.2, 48.1), (45.4, 40.3), (68.4, 58.0)], B, B + 7)
    # Its mark: three crowned towers with the pale arch between the last two.
    mark = ['#.#.#.#.#.#',
            '###.###.###',
            '.#...#.#.#.',
            '.#...#.#.#.',
            '.#####.#.#.',
            '.#####.#.#.',
            '.#####.#.#.',
            '.#####...#.',
            '####.#...##',
            '###########',
            '###########']
    # From the piazza on the west-north-west, looking at the arch between its towers.
    return {'o': [s.ring(base)], 'p': p, 'v': 105, 'g': mark}
