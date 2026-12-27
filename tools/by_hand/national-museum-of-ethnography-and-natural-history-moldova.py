"""National Museum of Ethnography and Natural History, str. Mihail Kogalniceanu 82, Chisinau: built for the Zemstvo museum
in 1903-05 by the architect Vladimir Tiganco (the plaque on the building), in a Moorish dress of pointed arches, tile bands and
battlements.

Measured: the plan, from OpenStreetMap (way 27446425), which is square and symmetrical. Seen: the street front, from the
ground and from the air (visit.chisinau.md, Waymarking), and the roofs from above (Esri World Imagery). No height is
published; they are scaled from the photographs against the 14 m entrance front and a man at its door: side bays 11 m, the
entrance bay 13.6 m, the wings 9.8 m to the battlements, the stepped gable of the middle hall 17.5 m. Those further back
are the rougher. The garden side was seen only from above.

`along` runs south-east down the street front from its north-west corner (bearing 133.8), `out` runs to the street.
"""


def draw(h):
    s = h.site(133.8, 47.0235338, 28.8196137)
    b, part = s.box, h.part
    m = 32.85                           # the axis of symmetry
    p = []

    def rim(a0, a1, o0, o1, z0, z1, w=.5):
        """The battlemented parapet round a roof."""
        for q in ((a0, a1, o0, o0 + w), (a0, a1, o1 - w, o1), (a0, a0 + w, o0, o1), (a1 - w, a1, o0, o1)):
            p.append(part(b(*q), z0, z1))

    # The two wings: tall round-arched windows over a half basement, red hipped roofs behind the battlements.
    for a0, a1 in ((0, 23.1), (42.6, 65.7)):
        p.append(part(b(a0, a1, -19.7, 0), 0, 9))
        rim(a0, a1, -19.7, 0, 9, 9.9)
        p.append(part(b(a0 + .8, a1 - .8, -18.9, -.8), 9, 12.6, 3.6, 'hipped'))
    # The small tower at each end.
    p.append(part(b(-.7, 4.6, -12.3, -7.3), 0, 12.6))
    p.append(part(b(61.1, 66.3, -12.3, -7.3), 0, 12.6))
    # The middle hall, its roof with a long skylight, and the stepped gable over the vestibule.
    p.append(part(b(23.1, 42.6, -22, 0), 0, 13.4))
    rim(23.1, 42.6, -22, 0, 13.4, 14.4)
    p.append(part(b(23.9, 41.8, -21.2, -.8), 13.4, 16, 2.6, 'hipped'))
    p.append(part(b(31.8, 33.9, -15, -6), 14.6, 16.4))
    for w, z0, z1 in ((6.6, 14.4, 16), (3.6, 16, 17.6)):
        p.append(part(b(m - w, m + w, -.8, 0), z0, z1))
    # The vestibule, with a low ridged roof running back from the entrance.
    p.append(part(b(23.1, 42.6, 0, 9.4), 0, 9.8))
    rim(23.1, 42.6, 0, 9.4, 9.8, 10.8)
    p.append(part(b(27, 38.7, 0, 12), 9.8, 12.8, 3, 'gabled'))
    # The entrance front: two bays with a tall window each, and the high bay with the open pointed arch.
    for a0, a1 in ((25.8, m - 3.2), (m + 3.2, 39.8)):
        p.append(part(b(a0, a1, 9.4, 12.4), 0, 10))
        p.append(part(b(a0, a1, 11.9, 12.4), 10, 11))
    p.append(part(b(m - 3.2, m + 3.2, 9.4, 10), 0, 10))
    p.append(part(b(m - 3.2, m - 2.5, 9.4, 12.7), 0, 13.6))
    p.append(part(b(m + 2.5, m + 3.2, 9.4, 12.7), 0, 13.6))
    p.append(part(b(m - 2.5, m + 2.5, 10, 12.3), 5, 5.9))           # the balcony inside the arch
    p.append(part(b(m - 2.5, m - 1.5, 9.4, 12.7), 8.7, 12.8))
    p.append(part(b(m + 1.5, m + 2.5, 9.4, 12.7), 8.7, 12.8))
    p.append(part(b(m - 2.5, m + 2.5, 9.4, 12.7), 9.9, 12.8))
    p.append(part(b(m - 3.2, m + 3.2, 12.2, 12.7), 12.8, 13.6))
    # The steps.
    for i, (w, o) in enumerate(((6.4, 17), (5.6, 15.8), (4.8, 14.6), (4, 13.4))):
        p.append(part(b(m - w, m + w, 12.4, o), 0, .4 * (i + 1)))

    outline = [s.ring([(0, 0), (0, -7.3), (-.7, -7.3), (-.7, -12.3), (0, -12.3), (0, -19.7), (23.1, -19.7), (23.1, -22), (42.6, -22),
                       (42.6, -19.7), (65.7, -19.7), (65.7, -12.3), (66.3, -12.3), (66.3, -7.3), (65.7, -7.3), (65.7, 0), (42.6, 0),
                       (42.6, 9.4), (39.8, 9.4), (39.8, 12.4), (25.8, 12.4), (25.8, 9.4), (23.1, 9.4), (23.1, 0)])]
    # The entrance front: battlements stepping up to the great pointed arch.
    mark = ['...#.#.#...',
            '...#####...',
            '#.#######.#',
            '#####.#####',
            '####...####',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#',
            '####...####',
            '###########']
    return {'o': outline, 'p': p, 'v': 44, 'g': mark}
