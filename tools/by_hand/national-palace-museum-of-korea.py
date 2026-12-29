"""National Palace Museum of Korea, Seoul: tiled halls round a large square hall, entered from the palace side by broad
steps between a two-storey pavilion on the right and a colonnaded wing on the left.

The plan is OpenStreetMap's, part by part, checked against an aerial picture. Its heights are kept where the photographs
agree: 13 m for the two big pavilions and 12 m for the entrance hall. The eaves, the steps (3.5 m) and the low wings are
scaled in photographs against the 22 m width of the entrance hall; the square hall's roof (12.5 m) is a guess, as no
photograph from the ground shows it, and the west side is drawn from the aerial picture only.
`along` runs east (88 degrees) towards the palace gate; `out` runs south.
"""


def draw(h):
    s = h.site(88, 37.57656, 126.97495)
    p = []

    def gable(a0, a1, o0, o1, eave, top, ns, wall=True, ridge=None):
        """A tiled roof in two slopes, its ridge running north-south (ns) or east-west."""
        if wall:
            p.append(h.part(s.box(a0 + .8, a1 - .8, o0 + .8, o1 - .8), 0, eave - .4))
        if ns:
            m = (a0 + a1) / 2 if ridge is None else ridge
            two = ((a0, m, o0, o1, 268), (m, a1, o0, o1, 88))
        else:
            m = (o0 + o1) / 2
            two = ((a0, a1, o0, m, 358), (a0, a1, m, o1, 178))
        for q0, q1, q2, q3, falls in two:
            p.append([[s.box(q0, q1, q2, q3)], round(eave - .4, 2), top, round(top - eave, 2), 'skillion', falls, 0])

    def pavilion(a0, a1, o0, o1, eave, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, eave - .5))
        e = s.box(a0 - 1.5, a1 + 1.5, o0 - 1.5, o1 + 1.5)
        p.append(h.part(e, eave - .5, eave))
        p.append(h.part(e, eave, top, top - eave, 'hipped'))

    # The square hall and the flat roofs round it
    p += [h.part(s.box(-36, 15, -30.6, 22), 0, 8.6),
          h.part(s.box(-31.2, 11.5, -24.9, 15.6), 8.6, 12.5, 3.6, 'pyramidal'),
          h.part(s.ring([(15, -26.9), (24.5, -26.8), (24.5, -24.5), (33.6, -24.4), (33.6, -17.2), (29, -17.3), (28.7, 5.1), (32.8, 5), (32.5, 21.4), (15, 21.2)]), 0, 6)]
    gable(17, 22.8, 7.5, 14.5, 10, 12, True)
    # The low wings on the north, west and south
    gable(-35.3, 12.2, -39.4, -30.4, 7.3, 9.5, False)
    gable(12.2, 24.6, -39.4, -29.5, 7.2, 9.5, False)
    gable(-44.7, -35.5, -34.5, 20, 7, 9.2, True)
    gable(-41.7, -26.4, 20, 27, 7, 9, False)
    gable(-26.5, -1.2, 22, 30.4, 7.2, 9.5, False)
    # The two big pavilions
    pavilion(24.6, 51, -44.6, -24.3, 9.4, 13.8)
    pavilion(-1.2, 32.4, 21.2, 40.4, 9.4, 13.8)
    # The entrance hall, the wings beside it and the steps
    gable(33.6, 43.1, -24.3, -17.2, 7.3, 10, True)
    gable(32.8, 41, 5, 27.6, 7.3, 9.8, True)
    p += [h.part(s.box(29, 49.5, -17.3, 5.2), 0, 3.5), h.part(s.box(41, 49.5, 5.2, 12), 0, 3.5),
          h.part(s.box(29.6, 44.6, -16.6, 4.5), 3.5, 7.9)]
    gable(28.6, 48.8, -17.8, 5.7, 8.3, 12, True, False, 39.5)
    for o in (-16.2, -9.4, -2.7, 4.1):
        p.append(h.part(s.circle(47.4, o, .55, 12), 3.5, 7.9))
    for i in range(6):
        p.append(h.part(s.box(49.5 + 1.5 * i, 51 + 1.5 * i, -16.5, 4.4), 0, round(3.5 * (6 - i) / 7, 2)))
    mark = ['.......####',
            '......#####',
            '..####.####',
            '.######.#.#',
            '#######.###',
            '.#.#.#.####',
            '.#.#.#.####',
            '###########',
            '#######....']
    o = [(-44.7, -34.5), (-35.3, -34.5), (-35.3, -39.4), (24.6, -39.4), (24.6, -44.6), (51, -44.6), (51, -24.3), (43.1, -24.3), (43.1, -17.3), (58.5, -17.3),
         (58.5, 5.2), (49.5, 5.2), (49.5, 12), (41, 12), (41, 27.6), (32.4, 27.6), (32.4, 40.4), (-1.2, 40.4), (-1.2, 30.4), (-26.5, 30.4), (-26.5, 27),
         (-41.7, 27), (-41.7, 20), (-44.7, 20)]
    return {'o': [s.ring(o)], 'p': p, 'v': 285, 'g': mark}
