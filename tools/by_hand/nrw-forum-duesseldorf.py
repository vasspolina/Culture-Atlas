"""NRW-Forum, Ehrenhof 2, Düsseldorf: the long brick building on the Rhine side of the southern Ehrenhof garden, part of
the ensemble Wilhelm Kreis built in 1925 and 1926 (visitduesseldorf.de).

It stands apart from the Kunstpalast, which closes the northern court and has its own drawing (kunstpalast.py); the two
do not touch. A low front of 119 m with a pavilion at each end carries the entrance in a deep slot in the middle; behind
it a taller block of 63 m rises in two steps, bowed out at the centre towards the river.

Measured: outline and roof levels from North Rhine-Westphalia's open building model, 0.5 m surface heights and the state
aerial, above a ground taken at 35.7 m above sea (wings 8 m, end pavilions 9.2 m, block 12.4 to 15.6 m). The terrace
along the garden is 1.2 m high. Estimated from the photograph: the width and depth of the entrance slot and the steps.
Photographs: nrw-tourism.com (the entrance from the garden), visitduesseldorf.de (the Ehrenhof from the north), aerial.

`along` runs north, `out` runs east, to the garden; measured from 51.2333, 6.77204, which is on the building.
"""
import math


def draw(h):
    s = h.site(0, 51.2333, 6.77204)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # the long front and its end pavilions
    box(-57.3, -33.1, -2.9, 10.7, 0, 8.0)
    box(29.5, 53.0, -2.9, 10.7, 0, 8.1)
    box(-65.8, -57.0, -7.0, 6.1, 0, 9.3)
    box(52.5, 61.4, -7.4, 5.6, 0, 9.0)
    # the front of the middle, open at the entrance slot
    box(-33.1, -4.4, 5.2, 10.7, 0, 8.1)
    box(-.8, 29.5, 5.2, 10.7, 0, 8.1)
    box(-9.5, 4.3, 5.0, 9.0, 0, 11.8)
    # the taller block, towards the river
    box(-30.2, -13.2, -4.0, 5.2, 0, 12.3)
    box(-13.2, 9.0, -4.0, 5.2, 0, 13.6)
    box(9.0, 26.5, -4.0, 5.2, 0, 12.4)
    box(-33.1, -30.2, -4.0, 5.2, 0, 15.6)
    box(26.5, 29.5, -4.0, 5.2, 0, 15.6)
    box(-30.7, -10.8, -13.6, -4.0, 0, 15.1)
    box(8.8, 26.2, -13.6, -4.0, 0, 15.1)
    bow = [(-2.4 + 6.3 * math.cos(math.pi * i / 12), -13.4 - 1.6 * math.sin(math.pi * i / 12)) for i in range(13)]
    p.append(h.part(s.ring([(-10.8, -4.0), (8.8, -4.0), (8.8, -13.6)] + bow + [(-10.8, -13.6)]), 0, 13.7))
    # the terrace, with the steps up to the door
    box(-51.0, -6.2, 10.7, 15.3, 0, 1.2)
    box(1.0, 48.0, 10.7, 15.3, 0, 1.2)
    box(-6.2, 1.0, 10.7, 13.0, 0, 1.2)
    box(-6.2, 1.0, 13.0, 14.4, 0, .6)

    outline = [s.ring([(-65.8, -7.0), (-57.0, -7.0), (-57.0, -2.9), (-33.1, -2.9), (-33.1, -4.0), (-30.7, -4.0), (-30.7, -13.6),
                       (-8.7, -13.6), (-5.5, -14.8), (-2.4, -15.0), (.7, -14.8), (3.9, -13.6), (26.2, -13.6), (26.2, -4.0), (29.5, -4.0),
                       (29.5, -2.9), (52.5, -2.9), (52.5, -7.4), (61.4, -7.4), (61.4, 5.6), (53.0, 5.6), (53.0, 10.7), (48.0, 10.7),
                       (48.0, 15.3), (-51.0, 15.3), (-51.0, 10.7), (-57.3, 10.7), (-57.3, 6.1), (-65.8, 6.1)])]
    # The mark: the stepped middle with its entrance slot.
    mark = ['..#######..',
            '..#.....#..',
            '..#.###.#..',
            '####...####',
            '#...#.#...#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '#####.#####',
            '###########']
    return {'o': outline, 'p': p, 'v': 270, 'g': mark}
