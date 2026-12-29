"""Cartwright Hall Art Gallery, Lister Park, Bradford: a baroque stone hall with two long gallery wings, a round-ended hall between
them and an arched carriage porch under a pediment and an open lantern tower.

Measured: the plan is OpenStreetMap's (way 30558024); parapets, glazed roofs, the flat roofs between them, and the porch pediment
come from the Environment Agency's open 1 m laser survey (first return), moved 0.5 m west and 2 m north
onto the map. Heights are above the drive before the porch (138 m above sea level). The ground is half a metre higher at the
west end and falls about a metre and a half to the north-east.
The survey misses the lantern, so its levels were solved from two photographs together (front and south-west), with the measured
walls as the scale: foot 20.3 m, cornice 24.5 m, tip of the finial 28.9 m, give or take 0.7 m.
Estimated: the lantern's width (3.4 m, scaled on the front photograph), the size of the porch arches and their exact shape in steps.
Left out: columns set against the walls, window surrounds, statues at the lantern's foot, the finials, four small domed roof turrets, roof plant and the terraces.

`along` runs beside the front towards the east (bearing 73.5), `out` runs south, towards the drive, metres from h.site's point.
"""


def draw(h):
    s = h.site(73.5, 53.812153, -1.771704)
    part, box = h.part, s.box
    ALONG, OUT = 73.5, 163.5

    def gable(a0, a1, o0, o1, eave, top, falls):
        q = part(box(a0, a1, o0, o1), eave, top, round(top - eave, 2), 'gabled')
        q[5] = falls
        return q

    c = 1.65                                                                  # middle line of the porch and lantern
    p = [
        part(box(-23.2, -14.9, -16.3, 12.6), 0, 14.1),                        # west wing
        part(box(-14.9, -13.4, -13.6, 12.6), 0, 14.1),
        gable(-22.2, -13.6, -14.3, 10.5, 14.1, 16.1, ALONG),
        part(box(-23.2, -13.4, 10.5, 12.6), 14.1, 15),                        # raised parapets at its two ends
        part(box(-23.2, -14.9, -16.3, -14.3), 14.1, 14.9),
        part(box(16.8, 26.9, -16.3, 12.6), 0, 14.1),                          # east wing
        gable(17, 25.9, -14.3, 10.5, 14.1, 15.9, ALONG),
        part(box(16.8, 26.9, 10.5, 12.6), 14.1, 15),
        part(box(16.8, 26.9, -16.3, -14.3), 14.1, 14.9),
        part(box(-3.6, 7.6, -14.4, 10.3), 0, 14),                             # hall between them, round at the north end
        gable(-3.6, 7.6, -14.4, 11, 14, 16.8, ALONG),
        part(s.circle(2, -14.4, 5.7), 0, 14),
        part(s.circle(2, -14.4, 5.7), 14, 16.8, 2.8, 'cone'),
    ]
    for a0, a1 in ((-13.4, -3.6), (7.6, 16.8)):                               # ranges beside the hall: roofed in front, flat behind
        p += [part(box(a0, a1, 0, 10.3), 0, 14.1), gable(a0, a1, .4, 9.3, 14.1, 15.7, OUT),
              part(box(a0, a1, -12.8, 0), 0, 12.8), part(box(a0, a1, -13.6, -12.8), 0, 14.1)]
    # porch: arches on three sides, in steps
    for z0, z1, w in ((0, 4, 2.3), (4, 5, 2.1), (5, 5.8, 1.6), (5.8, 6.3, .9)):
        for a0, a1 in ((-3.1, c - w), (c + w, 6.4)):
            p += [part(box(a0, a1, 10.3, 14.4 - w), z0, z1), part(box(a0, a1, 14.4 + w, 20.2), z0, z1)]
    p += [
        part(box(-3.1, 6.4, 10.3, 20.2), 6.3, 13.4),
        gable(-3.6, 6.9, 17, 20.9, 13.4, 16.2, ALONG),                        # pediment
        part(box(-3.1, 6.4, 10.3, 17.6), 13.4, 15.7),                         # attic, stepped foot of the lantern, lantern
        part(box(c - 3.5, c + 3.5, 11, 17.6), 15.7, 17.2),
        part(box(c - 2.7, c + 2.7, 11.6, 17), 17.2, 18.7),
        part(box(c - 1.9, c + 1.9, 12.4, 16.2), 18.7, 20.3),
    ]
    for a in (c - 1.7, c + .8):                                               # four corner piers, open between
        for o in (12.6, 15.1):
            p.append(part(box(a, a + .9, o, o + .9), 20.3, 23.6))
    p += [part(box(c - 1.7, c + 1.7, 12.6, 16), 23.6, 24.2), part(box(c - 2, c + 2, 12.3, 16.3), 24.2, 24.6),
          part(s.circle(c, 14.3, 1.5, 24), 24.6, 25.4), part(s.circle(c, 14.3, 1.5, 24), 25.4, 27.5, 2.1, 'dome')]
    apse = [(2 - 5.7 * x, -14.4 - 5.7 * y) for x, y in ((1, 0), (.924, .383), (.707, .707), (.383, .924), (0, 1), (-.383, .924), (-.707, .707), (-.924, .383), (-1, 0))]
    outline = s.ring([(-23.2, -16.3), (-14.9, -16.3), (-14.9, -13.6), (-3.7, -13.6)] + apse + [(7.7, -13.6), (16.8, -13.6), (16.8, -16.3), (26.9, -16.3),
                      (26.9, 12.6), (16.8, 12.6), (16.8, 10.3), (6.4, 10.3), (6.4, 20.2), (-3.1, 20.2), (-3.1, 10.3), (-13.4, 10.3), (-13.4, 12.6), (-23.2, 12.6)])
    # The front on the park: lantern, pediment, the great arch between the long wings.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '...#####...',
            '##.#####.##',
            '#####.#####',
            '#.#######.#',
            '####...####',
            '#.##...##.#',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
