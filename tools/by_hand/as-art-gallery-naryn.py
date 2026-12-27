"""AS Art Gallery, Zhakypov Street, Naryn: the one-storey gallery in the park, opened in 2001.

A low block with its front to the east, on the park's round flower bed: a curved sign wall over the steps in the
middle, and on each side three glazed bays under small pointed roofs. A pyramid roof stands behind over the main hall.

Measured: the outline (OpenStreetMap, way 169418557) and the pyramid's place and size (Esri satellite image).
Estimated from two photographs of the front (nomadsland.travel, 24.kg), scaled on the doors and the width of the
front: every height, and the depth of the bays. The back and the side walls were seen only from above.

`along` runs north, `out` runs east, from the record's pin.
"""

def draw(h):
    s = h.site(0)
    out = [s.ring([(12.3, -14.1), (12.6, 12.3), (4.2, 12.3), (4.2, 17.9), (-4.2, 17.9), (-4.2, 12.6), (-12.5, 12.6), (-12.9, -16.3),
                   (-3.4, -16.5), (-3.4, -18), (1.1, -18), (1.1, -16.4)])]
    p = [
        h.part(s.ring([(12.3, -16.3), (12.4, 12.2), (-12.2, 12.6), (-12.4, -16.3)]), 0, 6.2),     # the block
        h.part(s.box(-3.4, 1.1, -18, -16.3), 0, 4),                                               # the back door
        h.part(s.box(-2.8 - 2.6, 5.4, -2.8, 7.3), 6.2, 9.2, 2.8, 'pyramidal'),                    # the pyramid roof
    ]
    # the sign wall, bowed outward, over the porch, on its two posts
    p.append(h.part(s.ring([(-5.2, 12), (5.2, 12), (5.2, 13), (2.8, 13.9), (0, 14.2), (-2.8, 13.9), (-5.2, 13)]), 4.4, 6.9))
    for a in (-3.4, 3.4):
        p.append(h.part(s.box(a - .15, a + .15, 13.1, 13.4), 1.1, 4.4))
    # the terrace and its steps
    p.append(h.part(s.box(-4.6, 4.6, 12.3, 15.6), 0, 1.1))
    for i in range(3):
        p.append(h.part(s.box(-4, 4, 15.6 + .75 * i, 16.35 + .75 * i), 0, .85 - .27 * i))
    # the glazed bays, three each side, on a stone base, each under its own pointed roof
    for side in (-1, 1):
        p.append(h.part(s.box(*sorted((side * 5.7, side * 11.7)), 12.3, 13.3), 0, 1.6))
        for i in range(3):
            c = side * (6.7 + 2 * i)
            p.append(h.part(s.ring([(c - 1, 12.3), (c + 1, 12.3), (c + 1, 12.9), (c + .5, 13.6), (c - .5, 13.6), (c - 1, 12.9)]), 1.6, 4.7))
            p.append(h.part(s.box(c - 1, c + 1, 12.3, 13.7), 4.7, 5.9, 1.2, 'pyramidal'))
    return {'o': out, 'p': p, 'v': 270, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '###########',
        '#.#.###.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}
