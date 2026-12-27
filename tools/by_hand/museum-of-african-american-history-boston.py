"""Museum of African American History, 46 Joy Street, Boston: the Abiel Smith School and the African Meeting House.

The museum's two brick buildings stand end to end on Smith Court, a walled yard between them. Sources: OpenStreetMap's
outlines; the City of Boston's roofprints, which give 36.2 ft (11.0 m) to the school's ridge, 40.2 ft (12.3 m) to the
meeting house's and 10.5 ft (3.2 m) for the low piece behind the school; National Park Service photographs of both from
the east; Esri's aerial view, which shows both ridges running east to west.
Measured: the plans and those heights. Estimated from the photographs: the eaves (8.2 and 9.3 m), the school's
chimney and the yard's wall. Joy Street slopes down past the school; the ground is drawn level.
`along` runs up Smith Court from the meeting house to Joy Street, eastwards; `out` runs south, away from the court.
"""


def draw(h):
    s = h.site(88.3, 42.359995, -71.0652097)
    part = h.part
    p = []
    # The school, gable end to Joy Street.
    a0, a1, o0, o1 = -7.6, 7.6, -3.6, 4.4
    m = (o0 + o1) / 2
    p.append(part(s.box(a0 - 0.1, a1 + 0.1, o0 - 0.1, o1 + 0.1), 0, 1.0))                     # the granite base
    p.append(part(s.box(a0, a1, o0, o1), 1.0, 8.0))
    p.append(part(s.box(a0 - 0.2, a1 + 0.2, o0 - 0.3, o1 + 0.3), 8.0, 11.0, 2.8, 'gabled'))
    p.append(part(s.box(a1 - 3.0, a1 - 1.4, m - 0.2, m + 1.6), 9.5, 12.6))                    # the chimney by the ridge
    p.append(part(s.box(-11.5, a0, 0.4, 4.2), 0, 3.2))                                        # the low piece behind it
    # The meeting house: four tall windows to the court.
    b0, b1, q0, q1 = -27.6, -15.5, -3.0, 11.2
    p.append(part(s.box(b0, b1, q0, q1), 0, 9.1))
    p.append(part(s.box(b0 - 0.2, b1 + 0.2, q0 - 0.3, q1 + 0.3), 9.1, 12.3, 3.0, 'gabled'))
    p[-1][6] = 1                                                                              # the ridge runs across, east to west
    w = (b1 - b0) / 4
    for i in range(4):                                                                        # the arches, as shallow panels
        c = b0 + w * (i + 0.5)
        p.append(part(s.box(c - 0.8, c + 0.8, q0 - 0.15, q0), 3.6, 8.2))
    # The brick wall that closes the yard along the court.
    p.append(part(s.box(b1, a0, -3.2, -2.8), 0, 2.4))
    mark = ['...#.......',
            '..###......',
            '.#####...#.',
            '#######.###',
            '#.#.#.#####',
            '#.#.#.##.##',
            '###########',
            '#.#.#.##.##',
            '###########']
    return {'o': [s.box(a0, a1, o0, o1), s.box(b0, b1, q0, q1)], 'p': p, 'v': 235, 'g': mark}
