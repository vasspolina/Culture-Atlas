"""Museo de Historia, Antropologia y Arte, University of Puerto Rico, Rio Piedras, by Henry Klumb (Wikipedia).

OpenStreetMap does not map the building. Measured: the plan, from Esri World Imagery (about 0.2 m a pixel): a long gallery
to the west with a walled yard round it, a shorter gallery to the east, and between them flat roofs round an open square
court of about 11 m. From a photograph of the entrance (puertoricodaytrips.com): the wide stair, the low portico of
concrete piers with screens between them, and the higher plain wall of the east gallery with the word MUSEO. Estimated:
heights, from the stair's fifteen risers and the piers. The north and west sides were seen only from above; the
buildings touching it on the north-east are left out, as it is not known whether they belong to it.
`along` runs east with the front from the west gallery's south-west corner, `out` runs south toward the lawn.
"""


def draw(h):
    k = h.site(0).k
    s = h.site(95, 18.4037 + 53.7 / 111320, -66.0515 - 17.2 / k)
    part = h.part
    p = []
    # The galleries.
    p.append(part(s.box(0, 36.9, -9.4, 0), 0, 7.4))
    p.append(part(s.box(59.8, 78.3, -14.4, -4.1), 0, 8.0))
    # The yard's wall, west and north of the long gallery.
    p.append(part(s.box(-6.5, -6.2, -13.3, 0), 0, 2.6))
    p.append(part(s.box(-6.5, 17.3, -13.3, -13.0), 0, 2.6))
    p.append(part(s.box(-6.2, 0, -0.3, 0), 0, 2.6))
    # The ground the middle stands on, and the roofs round the court.
    p.append(part(s.box(36.9, 59.8, -14.5, 0.8), 0, 2.2))
    p.append(part(s.box(17.3, 36.9, -19.6, -9.4), 0, 5.9))
    p.append(part(s.box(36.9, 59.5, -19.6, -14.5), 0, 5.9))
    p.append(part(s.box(36.9, 45.2, -14.5, -4.6), 5.4, 5.9))
    p.append(part(s.box(56.4, 59.8, -14.5, -4.6), 5.4, 5.9))
    p.append(part(s.box(36.9, 59.8, -4.6, 0.6), 5.4, 5.9))
    p.append(part(s.box(36.9, 41.0, -14.5, -4.6), 2.2, 5.4))
    for a, o in ((45.0, -14.3), (50.8, -14.4), (56.6, -14.3), (45.0, -9.5), (56.6, -9.5), (45.0, -4.8), (50.8, -4.8), (56.6, -4.8)):
        p.append(part(s.box(a - .2, a + .2, o - .2, o + .2), 2.2, 5.4))
    # The portico: deep piers, and the screens between them.
    n = 6
    for i in range(n + 1):
        a = 37.1 + i * (59.6 - 37.1) / n
        p.append(part(s.box(a - .2, a + .2, -1.2, 0.6), 2.2, 5.4))
        if i in (0, 1, 2, 3):
            p.append(part(s.box(a + .2, a + 3.55, -0.7, -0.6), 2.3, 5.2))
    # The stair, in two flights.
    for i in range(3):
        p.append(part(s.box(38.5, 58.0, 0.8 + i * .5, 1.3 + i * .5), 0, round(2.0 - i * .2, 2)))
    p.append(part(s.box(37.5, 58.0, 2.3, 3.8), 0, 1.4))
    for i in range(5):
        p.append(part(s.box(38.5, 58.0, 3.8 + i * .6, 4.4 + i * .6), 0, round(1.15 - i * .23, 2)))
    o = s.ring([(-6.5, 0), (36.9, 0), (36.9, 6.8), (58, 6.8), (58, 0.6), (59.8, 0.6), (59.8, -4.1), (78.3, -4.1), (78.3, -14.4),
                (59.5, -14.4), (59.5, -19.6), (17.3, -19.6), (17.3, -13.3), (-6.5, -13.3)])
    mark = ['.......####',
            '.......####',
            '###########',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '#.#.#.#####',
            '###########',
            '.#########.',
            '###########']
    return {'o': [o], 'p': p, 'v': 25, 'g': mark}
