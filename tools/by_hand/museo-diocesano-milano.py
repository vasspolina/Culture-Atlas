"""Museo Diocesano Carlo Maria Martini, Milan: the three surviving ranges of the second, northern cloister of the convent of
Sant'Eustorgio, rebuilt under the Belgiojoso studio from the 1980s; the museum opened in 2001.

Which ranges: the cloisters' own visitor map colours the west, south and east sides of this cloister as the museum, on both
floors. The range between the two cloisters is drawn whole, so its south slope, over the walk of the first cloister, is in.

Measured: the plan and heights from the Lombardy region's town map: 10.2 m at the eaves over the cloister walks, 14.0 m for
the higher middle of the south and east ranges with its row of round windows, 9.9 m for their outer sides, 9.3 m for the
west range's outer half, 11.7 m for the south-west corner. The roofs' ridges and falls are read off the region's aerials.
Estimated: the roofs' rise (1.2 to 1.8 m), and in the cloister walk the eight openings a side, 5 m high, counted and scaled
from photographs; the arches are drawn square.
Left out: the basilica, the first cloister, the light white gallery and tents along the open north side, and the houses to the
west.

Frame: `along` runs east (80 degrees), `out` south, from the middle of the cloister.
"""


def draw(h):
    b = 80
    s = h.site(b, 45.45475, 9.1813)
    N, E, S, W = 270, 0, 90, 180

    def lean(a0, a1, o0, o1, eaves, rise, way):
        return [[s.box(a0, a1, o0, o1)], eaves - 0.1, eaves + rise, rise, 'skillion', (b + way) % 360, 0]

    def ridge(a0, a1, o0, o1, eaves, rise, way):
        return [[s.box(a0, a1, o0, o1)], eaves - 0.1, eaves + rise, rise, 'gabled', (b + way) % 360, 0]
    p = [
        # upper floors over the cloister walk, west, south, east
        h.part(s.box(-20.8, -15.9, -23.2, 19.7), 5.0, 10.2),
        h.part(s.box(-15.9, 21.8, 14.9, 19.7), 5.0, 10.2),
        h.part(s.box(21.8, 26.2, -23.0, 19.7), 5.0, 10.2),
        h.part(s.box(-20.8, -14.7, -28.0, -23.2), 0, 10.2),
        h.part(s.box(21.0, 26.2, -27.7, -23.0), 0, 10.2),
        lean(-20.8, -15.5, -28.0, 14.9, 10.2, 1.7, W + 180),
        lean(-20.8, 21.8, 14.5, 19.7, 10.2, 1.7, N),
        lean(21.4, 26.2, -27.7, 14.9, 10.2, 1.7, W),
        # east range: the high middle, the outer side, the low north end
        h.part(s.box(26.2, 32.0, -27.7, 25.8), 0, 14.0),
        ridge(25.8, 32.4, -27.9, 19.7, 14.0, 1.2, E),
        h.part(s.box(32.0, 38.4, -27.5, -4.6), 0, 9.9),
        h.part(s.box(32.0, 37.0, -4.6, 19.8), 0, 9.9),
        lean(32.0, 38.6, -27.5, -4.6, 9.9, 1.8, E),
        lean(32.0, 37.2, -4.6, 19.8, 9.9, 1.6, E),
        h.part(s.box(26.0, 38.7, -33.2, -27.7), 0, 5.8),
        # south range: the high middle running through to the east, and its south side
        h.part(s.box(-21.0, 42.2, 19.7, 25.4), 0, 14.0),
        ridge(-21.0, 42.4, 19.3, 25.9, 14.0, 1.2, S),
        h.part(s.box(-21.0, 25.5, 25.4, 30.4), 0, 9.9),
        lean(-21.0, 25.5, 25.4, 30.8, 9.9, 1.6, S),
        h.part(s.box(-30.6, -21.0, 17.5, 27.3), 0, 11.7),
        lean(-31.0, -21.0, 17.3, 27.5, 11.7, 1.8, W),
        # west range: the outer half and the north end
        h.part(s.box(-30.3, -20.8, -21.4, 17.5), 0, 9.3),
        ridge(-30.6, -20.8, -21.6, 17.3, 9.3, 1.5, E),
        h.part(s.box(-25.9, -20.8, -34.6, -21.4), 0, 10.2),
        h.part(s.box(-20.8, -19.0, -34.6, -28.0), 0, 10.2),
        lean(-26.2, -20.8, -34.8, -21.4, 10.2, 1.7, W),
    ]
    # the piers of the cloister walk
    for i in range(1, 8):
        a, o = -15.9 + i * 37.7 / 8, -23.2 + i * 38.1 / 8
        p += [h.part(s.box(a - .45, a + .45, 14.9, 15.7), 0, 5.0),
              h.part(s.box(-16.7, -15.9, o - .45, o + .45), 0, 5.0),
              h.part(s.box(21.8, 22.6, o - .45, o + .45), 0, 5.0)]
    p += [h.part(s.box(-16.7, -15.9, 14.9, 15.7), 0, 5.0), h.part(s.box(21.8, 22.6, 14.9, 15.7), 0, 5.0)]
    o = [s.ring([(-25.9, -34.6), (-19, -34.6), (-19, -28), (-14.7, -28), (-14.7, -23.2), (-15.9, -23.2), (-15.9, 14.9), (21.8, 14.9),
                 (21.8, -23), (21, -23), (21, -27.7), (26, -27.7), (26, -33.2), (38.7, -33.2), (38.4, -4.6), (37, -4.6), (37, 19.7),
                 (42.2, 19.7), (42.2, 25.4), (32, 25.8), (25.5, 25.8), (25.5, 30.4), (-21, 30.4), (-21, 27.3), (-30.6, 27.3),
                 (-30.3, -21.4), (-25.9, -21.4)])]
    return {'o': o, 'p': p, 'v': 150, 'g': [
        '###########',
        '#.#..#..#.#',
        '###########',
        '#.##.#.##.#',
        '###########',
        '###########',
        '#...#.#...#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
