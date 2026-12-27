"""Samoa Culture and Arts Centre, Malifa, Apia (built by the Shanghai Construction Group, by the Samoa Observer's account).

Sources: four photographs on the Ministry of Education and Culture's own page (the porch, the whole from above the front,
the west or east side and the same side from a drone), Esri's aerial for the plan, and OpenStreetMap's outlines, which
are looser than the aerial. A ring of low hipped-roof wings stands round two pairs of small courts; a tall theatre runs
through the middle, its roof in three slopes; a shingled gable marks the way in and the middle of each side.
Measured: every plan dimension, from the aerial. No height is published: they are scaled from the straight-on side
photograph with the plan as the measure (wings 6 m to the eaves, theatre about 19.5 m), so within a metre or two. The
porch's height and depth are estimates.
`along` runs east with the front (bearing 92.8), `out` runs south, away from the front, both from the pin.
"""


def draw(h):
    s = h.site(92.8, -13.8405446, -171.7627358)
    part = h.part
    p = []

    def gable(a0, a1, o0, o1, base, top, roof, across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, 'gabled')
        q[6] = across
        p.append(q)

    def slope(a0, a1, o0, o1, low, high, falls):
        q = part(s.box(a0, a1, o0, o1), 0, high, high - low, 'skillion')
        q[5] = falls
        p.append(q)

    for m in (-1, 1):
        def box(a0, a1, o0, o1):
            return s.box(min(m * a0, m * a1), max(m * a0, m * a1), o0, o1)
        # The low wings: walls, then roofs that stand out over them.
        p.append(part(box(9.2, 46.4, -25.7, -15.4), 0, 6))
        p.append(part(box(8.6, 47.3, -26.7, -14.6), 6, 8.3, 2.0, 'hipped'))
        p.append(part(box(35.0, 46.4, -16, 20), 0, 6))
        p.append(part(box(34.0, 47.3, -20, 24), 6, 8.3, 2.0, 'gabled'))
        p.append(part(box(17.7, 46.4, 19.3, 29.6), 0, 6))
        p.append(part(box(17.7, 47.3, 18.5, 30.6), 6, 8.3, 2.0, 'hipped'))
        # The galleries beside the theatre and the one across the courts to the side door.
        p.append(part(box(17.7, 27.3, -8, 15), 0, 6))
        p.append(part(box(27.3, 34.0, -0.8, 4.8), 3.6, 6))
        # The shingled gable in the middle of the side.
        p.append(part(box(34.0, 47.6, -0.9, 4.9), 0, 9.2))
        a = sorted((m * 33.0, m * 49.0))
        gable(a[0], a[1], -2.2, 6.2, 9.2, 12.8, 3.4)
    # The theatre: the front hall rises to the front, the auditorium falls toward it, the stage falls to the back.
    slope(-17.7, 17.7, -18.1, -6.2, 11.3, 13.4, 182.8)
    slope(-17.7, 17.7, -6.2, 16.0, 15.0, 18.4, 2.8)
    p.append(part(s.box(-16.6, 16.6, 16.0, 17.6), 0, 17.2))
    slope(-17.7, 17.7, 17.6, 33.0, 16.5, 19.5, 182.8)
    # The porch on the front: a gable on four stone piers.
    for a in (-4.0, 2.6):
        for o in (-28.6, -21.6):
            p.append(part(s.box(a, a + 1.4, o, o + 1.4), 0, 6.4))
    gable(-5.6, 5.6, -29.8, -17.6, 6.4, 10.6, 4.0)
    outline = [(-47.3, -26.7), (-8.6, -26.7), (-5.6, -29.8), (5.6, -29.8), (8.6, -26.7), (47.3, -26.7), (47.3, 30.6),
               (17.7, 30.6), (17.7, 33.0), (-17.7, 33.0), (-17.7, 30.6), (-47.3, 30.6)]
    mark = ['...#####...',
            '...#####...',
            '...........',
            '..#######..',
            '..##.#.##..',
            '....###....',
            '###.###.###',
            '###########',
            '#.##...##.#',
            '#.##...##.#']
    return {'o': [s.ring(outline)], 'p': p, 'v': 182.8, 'g': mark}
