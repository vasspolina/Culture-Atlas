"""Rose Art Museum, Brandeis University, 415 South Street, Waltham, Massachusetts. The pavilion of 1961 and its first
addition are by Harrison and Abramovitz, the taller west wing by Graham Gund Architects, 2001 (sah-archipedia.org).

A concrete box raised a step off its terrace, open at the front as a deep glazed porch with a flight of steps up to it. Behind it,
across the slope, stands the Lois Foster Wing, one step higher, with a lower glass hall along its front. North of the
pavilion the ground drops away and a long flat-roofed block lies half sunk below it.

Measured, from the USGS laser scan of 2021 (MA_CentralEastern_1_2021), in metres above the campus drive in front: pavilion 8.3,
terrace 1.7, west wing 9.3, glass hall 6.0, north block 2.9, link 2.2, lift tower 7.4, walled yard behind the west wing 6.2,
and every plan line; the scan and OpenStreetMap's outline (way 42505155) agree within half a metre. The ground falls up to 3 m to
the north and 1.3 m to the south-west, so those walls are taller in life than drawn. Estimated from photographs:
the depth of the porch, its floor level, the inset base, the steps.

`along` runs out of the front, south-east by east (bearing 114), `out` runs to its right as one leaves, south-south-west.
"""


def draw(h):
    s = h.site(114, 42.3656, -71.2626)
    part, box = h.part, s.box
    W, E, N, S = -3.5, 22.8, -10.6, 4.7
    glass = E - 3
    p = [
        # The pavilion: inset base, closed box, open porch.
        part(box(W, E - 1.2, N + .8, S - .8), 0, 2.4),
        part(box(W, glass, N, S), 2.4, 8.3),
        part(box(glass, E, N, S), 2.4, 2.9),
        part(box(glass, E, N, N + .6), 2.9, 7.5),
        part(box(glass, E, S - .6, S), 2.9, 7.5),
        part(box(glass, E, N, S), 7.5, 8.3),
        # Terrace and the steps up from it.
        part(box(E - 1.2, 30.2, -9.7, 6.5), 0, 1.7),
        part(box(E, E + 1.8, -6, 0), 1.7, 2.1),
        part(box(E, E + 1.2, -6, 0), 2.1, 2.5),
        part(box(E, E + .6, -6, 0), 2.5, 2.9),
        # The west wing, its glass hall, the walled yard behind.
        part(box(-20.4, -5.6, -10.6, 20.9), 0, 9.3),
        part(box(-5.6, W, -10.6, 18.9), 0, 6),
        part(box(W, -2.6, S, 18.9), 0, 6),
        part(box(-20.2, -5.5, -16.2, -10.6), 0, 3.1),
        part(box(-20.2, -5.5, -16.2, -15.7), 3.1, 6.2),
        part(box(-20.2, -19.7, -15.7, -10.6), 3.1, 6.2),
        part(box(-6, -5.5, -15.7, -10.6), 3.1, 6.2),
        # The low north block and its link.
        part(box(-5, 17, -47.1, -14.6), 0, 2.9),
        part(box(-5.5, 15.1, -14.6, N), 0, 2.2),
        part(box(9.1, 12.8, -14.6, -10.9), 2.2, 7.4),
        part(box(12.8, 15.1, -14.6, -12.2), 2.2, 4.3),
    ]
    outline = s.ring([(-20.4, -16.2), (-5, -16.2), (-5, -47.1), (17, -47.1), (17, N), (E, N), (E, S), (-2.6, S), (-2.6, 18.9), (-5.6, 18.9), (-5.6, 20.9), (-20.4, 20.9)])
    # The open concrete frame on its steps, the west wing low at its side.
    mark = ['...########',
            '...#......#',
            '####......#',
            '#..#.####.#',
            '#..#.#..#.#',
            '#..#.#..#.#',
            '#..########',
            '#....####..',
            '#...######.']
    return {'o': [outline], 'p': p, 'v': 312, 'g': mark}
