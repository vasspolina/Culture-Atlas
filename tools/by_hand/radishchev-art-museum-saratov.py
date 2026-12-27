"""Radishchev Art Museum, Radishcheva 39, Saratov (Ivan Shtrom; founded May 1883, opened 29 June 1885).

A two-storey Renaissance block with a pedimented, balconied centre towards Theatre Square, shallow projections on both
sides, a hipped roof with a square lantern over the stair hall, and a longer rear part under its own roof that ends in
a slightly wider cross wing.

Measured: the plan, from OpenStreetMap (way 86952796), which agrees with Esri's aerial view. The architect and the dates
are from published accounts and Wikipedia.
Estimated: the heights, scaled from the straight-on photograph of the front (23 m wide): cornice 14.8 m, pediment 17.6 m;
the roofs and the lantern from the aerial view. The rear part is given the height of the front; no photograph of the
sides or back was found. Seen: the front (day and night) and the aerial view.

`along` runs north-north-east with the front (bearing 20.6), `out` runs from the front into the square.
"""


def draw(h):
    s = h.site(20.6, 51.5322, 46.0353)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # Front part: body, cornice, side projections, roof and lantern.
    p.append(part(box(-12.6, 10.3, -4.7, 18.3), 0, 13.9))
    p.append(part(box(-13, 10.7, -4.7, 18.7), 13.9, 14.8))
    for a0, a1 in ((-15, -12.6), (10.3, 12)):
        o0, o1 = (1.1, 12.8) if a0 < 0 else (-.2, 11.8)
        p.append(part(box(a0, a1, o0, o1), 0, 14.8))
        roof(box(*((a0, -4) if a0 < 0 else (2, a1)), o0, o1), 14.8, 16.8, 2, 'hipped')
    roof(box(-13, 10.7, -4.7, 18.7), 14.8, 18.6, 3.8, 'hipped')
    p.append(part(box(-3.8, 1.2, 4, 9), 17, 19.4))
    roof(box(-3.8, 1.2, 4, 9), 19.4, 20.4, 1, 'pyramidal')
    # The centre of the front: rusticated ground floor with the balcony, columns above, the pediment.
    m = -1.3
    p.append(part(box(m - 5.4, m + 5.4, 18.3, 19.7), 0, 8.2))
    p.append(part(box(m - 5.4, m + 5.4, 18.3, 18.8), 8.2, 13.6))
    for d in (-4.8, -1.6, 1.6, 4.8):
        p.append(part(box(m + d - .4, m + d + .4, 18.8, 19.5), 8.2, 13.6))
    p.append(part(box(m - 5.7, m + 5.7, 17.8, 19.9), 13.6, 15.2))
    roof(box(m - 5.9, m + 5.9, 12, 20), 15.2, 17.6, 2.4, 'gabled', None, 1)
    p.append(part(box(m - 3, m + 3, 19.7, 21.6), 0, .8))
    # Rear part and its cross wing.
    p.append(part(box(-12.7, 10.4, -25, -4.7), 0, 14.8))
    roof(box(-13, 10.7, -31, -4.7), 14.8, 18.4, 3.6, 'hipped')
    wing = s.ring([(-15.3, -25.9), (-15.2, -32.9), (-12.7, -36.3), (10.3, -36.4), (13.2, -33.8), (13.3, -26.3), (10.4, -23.3), (-12.7, -23.3)])
    p.append(part(wing, 0, 14.8))
    roof(wing, 14.8, 17.6, 2.8, 'hipped')

    outline = s.ring([(-12.6, 18.3), (-12.6, 12.8), (-15, 12.8), (-15, 1.1), (-12.6, 1.1), (-12.7, -24), (-15.3, -25.9), (-15.2, -32.9),
                      (-12.7, -36.3), (10.3, -36.4), (13.2, -33.8), (13.3, -26.3), (10.4, -23.3), (10.4, -.2), (12, -.2), (12, 11.8),
                      (10.3, 11.8), (10.3, 18.3), (4.1, 18.3), (4.1, 19.7), (-6.7, 19.7), (-6.7, 18.3)])
    # The front: the pediment on its columns over the door, two plain bays beside it.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 290.6, 'g': mark}
