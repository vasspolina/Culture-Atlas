"""Medici villa at Poggio a Caiano: a square white block with wide eaves, standing on an arcaded terrace.

Plan: Regione Toscana's building survey (terrace 52.4 by 53.8 m, walls 43.5 by 44.5 m); OpenStreetMap maps only a
rectangle, some 4 m further west. Heights: the region's 1 m surface model of 2021 less its ground model: terrace 5.4 m,
eaves 20.3 m, ridge 26.3 m, clock gable 25.6 m. The eaves reach about 2.6 m past the walls. From photographs of the
front and of the garden side (Flickr): the pedimented porch in the middle of the front, the clock gable above it, the two
curved stairs, and the deep recess between the wings on either side. Measured off those photographs, so good to about half
a metre: the porch, the clock gable, the width of the recesses. The terrace is drawn solid; its arches are open.
`along` runs south-east, to the right for someone facing the front; `out` runs south-west, towards that person.
"""


def draw(h):
    s = h.site(129, 43.817377, 11.056374)
    part = h.part
    AL, OUT = 129, 219

    def slope(pts, base, top, roof, down):
        return [[s.ring(pts)], base, top, roof, 'skillion', down % 360, 0]
    terrace = s.ring([(-35.6, 24.8), (-35.3, -29.1), (16.9, -28.9), (17.2, 24.7), (1.8, 24.6), (1.8, 30.2), (-20.3, 30.1),
                      (-20, 24.5)])
    walls = s.ring([(12.8, 20.3), (-30.7, 20.6), (-30.8, 1.9), (-22.8, 1.9), (-22.8, -7.7), (-31, -7.7), (-31.2, -23.8),
                    (12.2, -24.2), (12.4, -7.7), (4.2, -7.7), (4.2, 1.9), (12.6, 1.9)])
    p = [part(terrace, 0, 5.4), part(walls, 5.4, 20)]
    # The roof: a low slope in from the eaves on all four sides, broken by the recesses, then the four slopes over the middle.
    a0, a1, o0, o1 = -33.4, 15, -26.8, 22.7        # eaves
    b0, b1, c0, c1 = -22.8, 5, -16.5, 12.3       # where the middle roof begins
    p += [slope([(a0, o1), (a1, o1), (b1, c1), (b0, c1)], 20, 23, 2.7, OUT),
          slope([(a0, o0), (a1, o0), (b1, c0), (b0, c0)], 20, 23, 2.7, OUT + 180)]
    for u, w, down in ((a0, b0, AL + 180), (a1, b1, AL)):
        p.append(slope([(u, o1), (w, c1), (w, -.2), (u, -.2)], 20, 23, 2.7, down))
        p.append(slope([(u, o0), (w, c0), (w, -5.6), (u, -5.6)], 20, 23, 2.7, down))
    r0, r1, m = -15, -2.5, -2.5                  # the ridge
    p += [slope([(b0, c1), (b1, c1), (r1, m), (r0, m)], 20, 26.3, 3.3, OUT),
          slope([(b0, c0), (b1, c0), (r1, m), (r0, m)], 20, 26.3, 3.3, OUT + 180),
          slope([(b0, c0), (b0, c1), (r0, m)], 20, 26.3, 3.3, AL + 180),
          slope([(b1, c0), (b1, c1), (r1, m)], 20, 26.3, 3.3, AL)]
    # The porch: six columns, their beam and the pediment.
    for i in range(6):
        a = -16.7 + i * 3
        p.append(part(s.box(a - .35, a + .35, 20.6, 21.4), 5.4, 9.6))
    p.append(part(s.box(-17.3, -1.1, 20.4, 21.5), 9.6, 10.7))
    p.append([[s.box(-17.3, -1.1, 20.4, 21.5)], 10.7, 13.5, 2.8, 'gabled', AL, 1])
    # The clock gable on the front eaves, with its lower shoulders.
    p.append(part(s.box(-13.9, -4.6, 17.2, 18.6), 20.5, 22.6))
    p.append(part(s.box(-11.3, -7.2, 17.2, 18.6), 22.6, 25.6))
    # The two curved stairs, coming down from the ends of the landing towards each other.
    for d0, sign in ((180, -1), (0, 1)):
        for i, top in enumerate((4.7, 3.8, 2.9, 2, 1.1)):
            x, y = sorted((d0 + sign * i * 13, d0 + sign * (i + 1) * 13))
            p.append(part(s.arc(-9.25, 30.1, 8.4, 11, x, y, 3), 0, top))
    mark = ['.....#.....',
            '....###....',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.####.####.',
            '.##.....##.',
            '.##.#.#.##.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the forecourt, looking north-east at the front.
    return {'o': [terrace], 'p': p, 'v': 39, 'g': mark}
