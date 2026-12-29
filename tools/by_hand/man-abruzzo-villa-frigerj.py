"""Museo Archeologico Nazionale d'Abruzzo, Villa Frigerj, Chieti: a square villa of two tall storeys in the park, under one hipped roof, with a
pedimented attic room over the entrance on the north front and a wide flat-topped attic block on the south front.

Measured: the plan (30.6 by 24.6 m) and the height to the roof's edge, 13.8 m above the forecourt, from the Abruzzo region's 1:5,000 building survey.
OpenStreetMap (way 60295526) has the same shape about 2 m too far east; the survey is followed. The attic rooms are placed from the region's
aerial of 2018-19.
From photographs of both fronts, scaled on the measured height, good to about 0.7 m: cornice 13, front attic 16.6 with its gable at 18.2, south
attic 17.2. Estimated: the slope of the main roof. Left out: vents, solar panels, balconies.

`along` runs east (bearing 98), `out` south; the entrance front is the north side, `-out`.
"""


def draw(h):
    s = h.site(98, 42.343, 14.1645)
    b, part = s.box, h.part
    a0, a1, o0, o1 = -13, 17.6, -10.2, 14.6
    gable = part(b(2.4, 9.0, o0, .5), 13, 18.2, 1.6, 'gabled')
    gable[5] = 98         # it falls east and west, so the ridge runs back from the front
    return {
        'o': [b(a0, a1, o0, o1)],
        'p': [
            part(b(a0 - .2, a1 + .2, o0 - .2, o1 + .2), 0, 6.3),      # rusticated ground floor
            part(b(a0, a1, o0, o1), 6.3, 12.6),
            part(b(a0 - .6, a1 + .6, o0 - .6, o1 + .6), 12.6, 13),    # cornice
            part(b(a0 + .3, a1 - .3, o0 + .3, o1 - .3), 13, 17.8, 4, 'hipped'),
            gable,
            part(b(-5.6, 12.2, 6.4, o1), 13, 17.2),
        ],
        'v': 205,
        'g': ['.....#.....',
              '....###....',
              '....#.#....',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '####...####',
              '####...####'],
    }
