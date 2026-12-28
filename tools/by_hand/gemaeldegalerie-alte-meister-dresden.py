"""Gemäldegalerie Alte Meister, Dresden: the Semperbau, the long gallery that closes the Zwinger towards the Theaterplatz.
Only this wing is drawn: the Zwinger's pavilions and arcades, which it joins at both ends, hold other museums.

Measured: Saxony's open 1 m lidar surface (DOM1), LoD2 building model and 20 cm aerial. Heights are above the paving,
111.9 m above the sea: main block 23.1 m at the parapet and 25.1 on the low roof, the lower range on the Zwinger side 18.8, the middle
bay there 22, the drum of the dome 27.8 and the dome's flat cap 32.
Photographs seen: the Theaterplatz front, the Zwinger side, and aerials from the south and north (Bing image search thumbnails).
Estimated: the curve of the dome between drum and cap, and the 0.7 m rise of the attic over the middle bay.
Left out: statues, the parapet's balustrade, skylights and solar panels, and the open archway through the middle.

Frame: h.site(327.6, 51.0535, 13.7349): `along` runs north-west with the building, `out` north-east to the Theaterplatz.
"""
import math


def draw(h):
    s = h.site(327.6, 51.0535, 13.7349)

    def octagon(r):
        t = [math.radians(22.5 + 45 * i) for i in range(8)]
        return s.ring([(-3.8 + r * math.cos(x), -22.1 + r * math.sin(x)) for x in t])

    P = [
        h.part(s.box(-56.9, 49.1, -27.6, -10.8), 0, 25.1, 2, 'gabled'),       # main block
        h.part(s.box(-67.3, -56.9, -28.6, -9.8), 0, 23.1),                    # end pavilions
        h.part(s.box(49.1, 59.5, -28.6, -9.8), 0, 23.1),
        h.part(s.box(-64.8, -56.9, -24, -14.4), 23.1, 24.8),                  # the raised lights on them
        h.part(s.box(49.1, 57, -24, -14.4), 23.1, 24.8),
        h.part(s.box(-12.3, 4.7, -14.4, -7.9), 0, 23.8),                      # middle bay, Theaterplatz
        h.part(s.box(-56.9, -10.2, -33.3, -27.6), 0, 18.8),                   # lower range, Zwinger side
        h.part(s.box(3.4, 49.1, -33.3, -27.6), 0, 18.8),
        h.part(s.box(-10.2, 3.4, -36.1, -27.6), 0, 22.1),                     # middle bay, Zwinger
        h.part(octagon(7.2), 22, 27.8),                                       # drum
        h.part(octagon(6.8), 27.8, 31.6, 3.8, 'dome'),                        # dome
        h.part(octagon(3), 30.6, 32),                                         # its cap
    ]
    o = s.ring([(-67.3, -28.6), (-56.9, -28.6), (-56.9, -33.3), (-10.2, -33.3), (-10.2, -36.1), (3.4, -36.1), (3.4, -33.3),
                (49.1, -33.3), (49.1, -28.6), (59.5, -28.6), (59.5, -9.8), (49.1, -9.8), (49.1, -10.8), (4.7, -10.8), (4.7, -7.9),
                (-12.3, -7.9), (-12.3, -10.8), (-56.9, -10.8), (-56.9, -9.8), (-67.3, -9.8)])
    return {
        'o': [o],
        'p': P,
        'v': 215,
        'g': ['....###....',
              '...#####...',
              '...#####...',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########'],
    }
