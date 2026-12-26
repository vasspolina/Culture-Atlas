"""The Parthenon, Centennial Park, Nashville (William Crawford Smith, 1897; rebuilt in concrete under Russell Hart, 1920-31).

A full-size replica of the temple in Athens, so the dimensions are those published for the original: top step 69.5 x 30.9 m,
8 columns by 17, columns 10.4 m high and 1.9 m thick, entablature 3.3 m, cella 21.7 m wide. Checked against Commons
photographs (a long side with the end, "Parthenon Nashville.png"; an end at night) and the Esri aerial, on which the
roof measures about 71 x 31 m and the pale terrace about 79 x 38 m. OpenStreetMap maps the terrace as one block, a little
narrow; its middle and its bearing are kept. Estimated: the terrace's height, the ridge (from the pediment's slope).
The inner row of porch columns is left out. `along` runs with the long side, toward the northeast; `out` to the southeast.
"""


def draw(h):
    s = h.site(56.3, 36.149716, -86.813382)
    part = h.part
    p = [part(s.box(-39.5, 39.5, -19, 19), 0, 0.6)]
    for i, (a, o) in enumerate(((36.2, 16.9), (35.5, 16.2), (34.75, 15.45))):
        p.append(part(s.box(-a, a, -o, o), 0.6 + 0.53 * i, 0.6 + 0.53 * (i + 1)))
    floor, cap, eave = 2.19, 12.6, 15.9
    ca, co = 33.7, 14.4
    spots = [(-ca + 2 * ca * i / 16, side) for i in range(17) for side in (-co, co)]
    spots += [(end, -co + 2 * co * i / 7) for i in range(1, 7) for end in (-ca, ca)]
    for a, o in spots:
        p.append(part(s.circle(a, o, 0.93, 8), floor, cap))
    p.append(part(s.box(-24.0, 24.0, -10.85, 10.85), floor, cap))
    p.append(part(s.box(-34.8, 34.8, -15.5, 15.5), cap, eave))
    p.append(part(s.box(-35.6, 35.6, -16.0, 16.0), eave, 19.8, 3.7, 'gabled'))
    # The ornaments that stand on the two gables' points.
    for a in (-35.2, 35.2):
        p.append(part(s.box(a - 0.4, a + 0.4, -0.6, 0.6), 19.3, 21.6))
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the south: the southwest end at the left and the long side running off to the right.
    return {'o': [s.box(-39.5, 39.5, -19, 19)], 'p': p, 'v': 10, 'g': mark}
