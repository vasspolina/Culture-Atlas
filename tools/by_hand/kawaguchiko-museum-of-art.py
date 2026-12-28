"""Kawaguchiko Museum of Art (1991): two stone-faced blocks slid past each other, with a glazed hall under one broad roof between.

The plan is OpenStreetMap's outline checked against the aerial picture of Japan's mapping agency (1 to 2 m apart; the drawing
lies between). Photographs on fkchannel.jp, yamanashi-kankou.jp, mytabi.net and yamanashibank.co.jp show the lake side, the south
wall and the entrance. No height is published. Estimated from a man standing on the lawn in one of them: stone blocks 8 m, terrace
floor 3.2 m, eaves 8.3 m, ridge 10.1 m. The ground is drawn flat at the level of the lawn; at the entrance end it lies about
1.5 m higher (the agency's lidar).
`along` runs east-north-east (76 degrees), away from the lake; `out` runs south-south-east.
"""

def draw(h):
    s = h.site(76, 35.519166666, 138.770555555)
    p = [
        h.part(s.box(-24, 29, -25.3, -15.4), 0, 8),                                        # the north block
        h.part(s.box(-4.5, 49.3, -8.6, .6), 0, 8),                                         # the south block
        h.part(s.box(-19, 45.2, -20.6, -2.8), 8.1, 10.1, 1.6, 'hipped'),                   # the roof over both
        # The hall between: glass from the terrace floor up, set back below the terrace.
        h.part(s.ring([(-16, -15.4), (-16, -5.2), (-4.5, -5.2), (-4.5, -8.6), (42.2, -8.6), (42.2, -18.4), (29, -18.4), (29, -15.4)]), 3.2, 8.1),
        h.part(s.ring([(-11, -15.4), (-11, -8.6), (42.2, -8.6), (42.2, -18.4), (29, -18.4), (29, -15.4)]), 0, 3.2),
        h.part(s.box(-19, -4.5, -15.4, -3.2), 2.8, 3.2),                                   # the terrace
        h.part(s.box(29, 36, -27, -24), 3, 3.3),                                           # the porch
        h.part(s.box(35.2, 35.6, -26.8, -26.4), 0, 3), h.part(s.box(35.2, 35.6, -24.6, -24.2), 0, 3),
        h.part(s.box(29, 29.6, -26.8, -24.2), 0, 3),
    ]
    for a, o in ((-17.5, -13), (-17.5, -8.5), (-17.5, -4.2), (-12.5, -4.2), (-7.5, -4.2)):
        p.append(h.part(s.box(a - .25, a + .25, o - .25, o + .25), 0, 2.8))
    for i in range(5):                                                                     # the stair along the north block
        p.append(h.part(s.box(-23.8 + i * .96, -22.84 + i * .96, -15.4, -13.8), 0, round(.6 * (i + 1), 2)))
    o = [(-24, -25.3), (29, -25.3), (29, -27), (36, -27), (36, -24), (29, -24), (29, -20.6), (45.2, -20.6), (45.2, -8.6), (49.3, -8.6), (49.3, .6), (-4.5, .6), (-4.5, -3.2), (-19, -3.2), (-19, -13.8), (-24, -13.8)]
    mark = ['...#####...',
            '.#########.',
            '##.#.#.####',
            '##.#.#.####',
            '##.#.#.####',
            '###########',
            '##.....####',
            '##.....####']
    return {'o': [s.ring(o)], 'p': p, 'v': 48, 'g': mark}
