"""Fry Art Gallery, Castle Street, Saffron Walden: the picture gallery built in 1856 for Francis Gibson, two hipped top-lit
rooms behind a garden wall on the passage to Bridge End Garden, with two small square pavilions under glass tips on the
passage (the nearer one is the entrance), and the 2022 extension by Wilby & Burnett that fills the yard between them.

Measured: the plan of the old rooms (OpenStreetMap way 630770576), and their eaves, ridges and lantern, from the Environment
Agency's open 1 m laser survey, laid on the mapped buildings (moved 1.5 m east, 1 m north). Heights are above the passage in the
middle of the front (55.2 m above sea level); it falls about 0.6 m along the front, and the drawing is level.
Estimated: the pavilions' roofs, scaled from the entrance door in photographs (the survey gives their place and eaves); all
heights and inner lines of the 2022 extension, which is later than the survey and is taken from the architects' two published
sketches and dated aerials.
Left out: the garden arch, rooflights and the lodge at the far end of the passage.

`along` runs down the passage to Castle Street (bearing 149), `out` runs away from the passage, metres from h.site's point.
"""


def draw(h):
    s = h.site(149, 52.0251, .2378)
    part, box, ring = h.part, s.box, s.ring

    def f(a):                                               # the wall on the passage, a little askew to the old rooms
        return -5.1 - .14 * (a + 1)

    def pavilion(a0, a1, deep, eave, slate, tip):
        c, o = (a0 + a1) / 2, (f(a0) + f(a1)) / 2 + deep / 2
        return [part(ring([(a0, f(a0)), (a1, f(a1)), (a1 + .14 * deep, f(a1) + deep), (a0 + .14 * deep, f(a0) + deep)]), 0, eave),
                part(box(a0 - .1, a1 + .4, o - deep / 2, o + deep / 2), eave, tip, tip - eave, 'pyramidal')]

    def across(r, base, top, roof):                         # a gable whose ridge runs away from the passage
        return [[r], base, top, roof, 'gabled', 59, 0]
    p = [
        part(box(-8.5, 1.9, 1, 8.5), 0, 4.8, 1.8, 'hipped'),              # the long room
        part(box(1.9, 7.5, 1, 8.5), 0, 4.4, 1.6, 'hipped'),               # the near room
        part(box(3.2, 6, 3.4, 6.1), 3.6, 5.3, .5, 'gabled'),              # its raised lantern
        part(ring([(-7.3, -1), (-6.1, f(-6.1) + 1.4), (1.2, f(1.2) + 1.4), (1.6, 1), (-7.3, 1)]), 0, 2.7),        # 2022: flat roof
        across(box(-7.3, -4.2, -2, 1), 0, 3.6, 1),                        # 2022: far wing
        across(box(1.2, 5, -2, 1), 0, 3.7, 1.1),                          # 2022: near wing
        part(ring([(-3.2, f(-3.2)), (-1.6, f(-1.6)), (-1.4, f(-1.6) + 1.5), (-3, f(-3.2) + 1.5)]), 0, 2.3),       # wall between
    ]
    p += pavilion(-1.6, 1.4, 3, 2.7, 3.9, 4.4)
    p += pavilion(-6.1, -3.2, 2.9, 2.5, 3.7, 4.2)
    outline = ring([(-8.5, 1), (-7.3, 1), (-7.3, -1), (-6.1, f(-6.1)), (1.4, f(1.4)), (1.8, -2), (5, -2), (5, 1), (7.5, 1), (7.5, 8.5), (-8.5, 8.5)])
    # Two pavilions with pointed glass tips and the wall between.
    mark = ['..#........',
            '.###....#..',
            '.###...###.',
            '#####.#####',
            '#####.#####',
            '###########',
            '#...#######',
            '#...####..#',
            '#...####..#']
    return {'o': [outline], 'p': p, 'v': 275, 'g': mark}
