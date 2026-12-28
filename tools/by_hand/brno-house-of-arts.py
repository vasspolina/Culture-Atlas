"""Brno House of Arts: a gallery of two ages in the park on Malinovskeho Square. The tall steep-gabled hall with a low wing on
each side is the first building; the plain cubic front, with a panel hung over the entrance and a glazed lantern on its roof,
was put before it later.

Measured: the plan, from OpenStreetMap, which fits the Czech state aerial; the heights, from the state's 0.5 m surface model
(CUZK) less the terrain: ridge 23.1 m, hall eaves 16.7, wings 12.1 at the wall and 15.6 at the ridge, front block 11.5, lantern
14.1, bay at the back 10.8. Seen in photographs: the front, from both sides, and the back. Estimated from them: the panel, the
door frame, the depth of the recess, the steps.
Left out: the ring on the panel, flagpoles, the chimney at the back, roof windows, the small skylights between lantern and hall.

`along` runs east-north-east with the front (bearing 60); `out` runs south-east to the square. 0 is the park beside it.
"""


def draw(h):
    s = h.site(60, 49.196282, 16.614689)
    p = []

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    # The old building: the wings in one line under a low roof, the tall hall across them, the bay and terrace behind.
    box(-18.6, 18.5, -16, 1.3, 0, 12.1)
    box(-17.2, 17.2, -15.4, .8, 12.1, 15.6, 3.5, 'gabled')
    box(-6.5, 6.3, -20.9, -.9, 0, 23.1, 6.4, 'gabled')
    box(-4.6, 4.3, -24.9, -20.9, 0, 10.8)
    box(-5.5, 6.5, -27, -24.9, 0, 2.4)
    # The front block: its body, then the frame that stands forward of it (side walls, roof slab, hung panel, door frame).
    box(-9, 9, 1.3, 10.3, 0, 11.5)
    box(-9, -8.4, 10.3, 11.9, 0, 10.8)
    box(8.4, 9, 10.3, 11.9, 0, 10.8)
    box(-9.4, 9.4, 10.3, 12.2, 10.8, 11.5)
    box(-5.5, 5.5, 10.3, 11.9, 5.5, 10.8)
    box(-3.7, -3, 10.3, 12.4, 2, 6)
    box(3, 3.7, 10.3, 12.4, 2, 6)
    box(-3.7, 3.7, 10.3, 12.4, 5.3, 6)
    box(-5, 5.4, 3.2, 10.4, 11.5, 14.1, .5, 'hipped')
    # The broad steps.
    for i in range(5):
        box(-13, 13, 10.3, 13.6 + (4 - i) * .8, .4 * i, .4 * (i + 1))
    outline = s.ring([(-18.6, -16), (-6.5, -16), (-6.5, -20.9), (-4.6, -20.9), (-4.6, -24.9), (4.3, -24.9), (4.3, -20.9), (6.3, -20.9), (6.3, -16),
                      (18.5, -16), (18.5, 1.3), (9, 1.3), (9, 11.9), (-9, 11.9), (-9, 1.3), (-18.6, 1.3)])
    # Its mark: the gable behind the lantern, the framed panel, the door, the steps.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '.#########.',
            '.#.#####.#.',
            '.#.#####.#.',
            '.#.#####.#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    # From the square, a little from the left, where a wing shows beside the front.
    return {'o': [outline], 'p': p, 'v': 350, 'g': mark}
