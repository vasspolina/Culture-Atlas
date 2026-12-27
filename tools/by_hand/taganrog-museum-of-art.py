"""Taganrog Museum of Art, ulica Aleksandrovskaya 56: the Handrin mansion of 1870 (architect Tenishev, by Wikipedia), one
tall storey on a high basement, with a pediment at each end of its street front and an iron canopy at the door.

The outline is OpenStreetMap's (27.5 m along the street); the record's pin stood about 740 m to the west-north-west.
The heights are worked out from one Flickr photograph of the street front, using that length: basement 1.9 m, cornice
about 7.8 m, attic blocks 8.7 m, pediments about 9.2 m. The canopy is measured on the same photograph, roughly. The
yard side is known only from Esri's satellite picture, which shows the two wings and a lower piece behind the east one;
that piece's height is a guess.
`along` runs south-east down the street (122 degrees); `out` runs south-west, towards the street.
"""


def draw(h):
    s = h.site(122, 47.21022, 38.93073)
    part, box = h.part, s.box
    a0, a1, f = -13.6, 13.9, 13.3
    c = 7.8
    p = [
        part(box(a0 - 0.15, a1 + 0.15, -6.2, f + 0.15), 0, 1.9),       # basement
        part(box(a0, a1, -6.2, f), 1.9, 7.3),
        part(box(a0 - 0.4, a1 + 0.4, -6.2, f + 0.4), 7.3, c),          # cornice
        part(box(a0 + 0.6, a1 - 0.6, -6.2, f - 1), c, 9.2, 1.4, 'hipped'),
        part(box(a0, -3.4, -11.4, -6.2), 0, c),                        # the two wings towards the yard
        part(box(2.5, a1, -11.6, -6.2), 0, c),
        part(box(2.5, a1, -17, -11.6), 0, 4.8, 1.0, 'skillion'),
    ]
    p[-1][5] = 32
    # The end bays: pilastered fronts stepping out a little, an attic block and a pediment on each.
    for x0, x1 in ((a0 - 0.1, a0 + 5.4), (a1 - 4.6, a1 + 0.1)):
        p.append(part(box(x0, x1, f, f + 0.5), 0, 7.3))
        p.append(part(box(x0 - 0.3, x1 + 0.3, f, f + 0.9), 7.3, c))
        p.append(part(box(x0, x1, f - 3, f - 0.4), c, 8.7))
        m, w = (x0 + x1) / 2, (x1 - x0) / 2 - 0.4
        for i in range(4):
            k = w * (1 - i / 4)
            p.append(part(box(m - k, m + k, f - 0.4, f + 0.7), c + 0.35 * i, c + 0.35 * (i + 1)))
    # The parapet between them: posts and an iron rail.
    n = 5
    for i in range(1, n):
        x = a0 + 5.4 + i * (a1 - 4.6 - a0 - 5.4) / n
        p.append(part(box(x - 0.45, x + 0.45, f - 0.8, f), c, 8.7))
    p.append(part(box(a0 + 5.4, a1 - 4.6, f - 0.5, f - 0.4), c, 8.5))
    # The iron canopy over the door, on two posts, and the steps.
    p.append(part(box(-12.6, -9, f + 0.5, f + 4.7), 3.6, 5, 1.2, 'gabled'))
    for x in (-12.3, -9.3):
        p.append(part(s.circle(x, f + 4.4, 0.13, 8), 0, 3.6))
    p.append(part(box(-12.2, -9.4, f + 0.5, f + 1.3), 0, 0.7))
    p.append(part(box(-12.2, -9.4, f + 1.3, f + 1.8), 0, 0.35))
    outline = [(a0, -11.4), (-3.4, -11.4), (-3.4, -6.2), (2.5, -6.2), (2.5, -17), (a1, -17), (a1, f), (a0, f)]
    # A pediment at each end of a long row of windows, over the basement.
    mark = ['.#.......#.',
            '###.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 55, 'g': mark}
