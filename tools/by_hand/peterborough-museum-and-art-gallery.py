"""Peterborough Museum and Art Gallery, Priestgate: a three-storey stone house of 1816 with a pedimented centre and a columned
porch, later the city's infirmary, with a lower two-storey wing at each end and hospital wings behind.

Measured: plan and all roof levels, from the Environment Agency's open 1 m laser survey (first return), moved 0.6 m along and
1 m across to fit OpenStreetMap's outline (way 77920275), which the survey bears out. Heights are above the paving before the
front (8.5 m above sea level); the ground falls about a metre and a half behind.
From a straight-on photograph, scaled on the measured front: the pediment, the porch and the spacing of its columns.
Estimated: how far the porch stands forward (2 m), and the exact plan of the low flat-roofed rooms at the back, whose raised
roof lights are measured. No photograph of the back was found; those rooms are in the mapped outline and joined to the house.
Left out: chimneys, the balcony rail over the porch, string courses, the forecourt wall and beds.

`along` runs beside Priestgate towards the east (bearing 99.5), `out` runs south, away from the street, metres from h.site's point.
"""


def draw(h):
    s = h.site(99.5, 52.5718, -0.2459)
    part, box, ring = h.part, s.box, s.ring
    def roof(r, base, top, shape, falls): return [[r], base, top, round(top - base, 2), shape, falls, 0]
    def lamp(a, o, w, d):                                   # a raised roof light, set square to the back rooms
        return part(ring([(a + x * .942 + y * .336, o - x * .336 + y * .942) for x, y in ((-w, -d), (w, -d), (w, d), (-w, d))]), 4.9, 7)
    bay = [(-.7, 25), (.2, 27), (1.5, 28.3), (3.8, 28.3), (5.1, 27), (6, 25)]
    back = [(-24.6, 19.3), (-11.1, 14.5), (-8.4, 20.4), (-3.4, 34.2), (-17.2, 39.2), (-19.4, 33.4), (-15.8, 32.1), (-18.5, 24.5), (-22.2, 25.8)]
    p = [
        part(box(-11, 16.7, -2, 13.3), 0, 12.6),                                            # the house
        roof(box(-11, 16.7, -1.7, 5.2), 12.6, 14.2, 'hipped', 189.5),
        roof(box(-11, 16.7, 5.2, 13.3), 12.6, 15.3, 'hipped', 189.5),
        part(box(-.9, 7.1, -2.7, -2), 0, 12.6),                                             # pedimented centre
        roof(box(-.9, 7.1, -2.7, 1.8), 12.6, 14.2, 'gabled', 99.5),
        part(box(-.2, 6.4, -4.7, -2.7), 4.1, 5.1),                                          # porch
        part(box(-20.4, -11, .1, 5.3), 0, 8.6),                                             # west wing
        roof(box(-20.4, -11, .1, 5.3), 8.6, 9.8, 'hipped', 189.5),
        part(box(-14.5, -11, 5.3, 13), 0, 9.3),
        part(box(16.7, 22.8, 0, 13.4), 0, 9.4),                                             # east wing
        roof(box(16.7, 22.8, 0, 13.4), 9.4, 11, 'hipped', 99.5),
        part(ring([(-.7, 13.3)] + bay + [(6, 13.3)]), 0, 12.7),                             # long wing behind, with a canted end
        roof(box(-.7, 6, 9, 25), 12.7, 14.1, 'gabled', 99.5),
        roof(ring(bay + [(5.1, 23), (3.8, 21.7), (1.5, 21.7), (.2, 23)]), 12.7, 14.1, 'pyramidal', None),
        part(box(6, 11.5, 19.7, 27), 0, 12),
        part(box(-11, -7.8, 13.3, 16.2), 0, 13.2),
        part(box(-9.8, -.7, 15, 19.6), 0, 4.4),
        part(box(6, 11, 14.5, 19.7), 0, 4.5),
        part(ring(back), 0, 5),                                                             # low rooms at the back
        lamp(-21.6, 21.8, 2.6, 2.3), lamp(-14.4, 18.9, 3, 2.3), lamp(-15.1, 27.5, 1.7, 2.4), lamp(-16.4, 35.7, 2.6, 2.4), lamp(-9, 32.8, 2.8, 2),
    ]
    p += [part(s.circle(a, -4.3, .33, 12), 0, 4.1) for a in (.35, 1.8, 4.4, 5.85)]
    outline = ring([(-20.4, .1), (-11, .1), (-11, -2), (-.9, -2), (-.9, -2.7), (-.2, -2.7), (-.2, -4.7), (6.4, -4.7), (6.4, -2.7), (7.1, -2.7), (7.1, -2), (16.7, -2), (16.7, 0), (22.8, 0),
                    (22.8, 13.4), (11, 13.4), (11, 19.7), (11.5, 19.7), (11.5, 27), (5.1, 27), (3.8, 28.3), (1.5, 28.3), (.2, 27), (-.7, 25), (-.7, 19.6), (-8.7, 19.6),
                    (-3.4, 34.2), (-17.2, 39.2), (-19.4, 33.4), (-15.8, 32.1), (-18.5, 24.5), (-22.2, 25.8), (-24.6, 19.3), (-14.5, 15.7), (-14.5, 5.3), (-20.4, 5.3)])
    # The front on Priestgate: the pediment, three floors of windows, the columned porch and the two low wings.
    mark = ['.....#.....',
            '....###....',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '##.#.#.#.##',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 212, 'g': mark}
