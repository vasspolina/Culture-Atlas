"""Alexandria Museum of Fine Arts, Mansha street, Moharam Bek, Alexandria.

A long flat-roofed gallery hall behind a plain cream front: a raised porch of four fluted piers between three tall
bays, plain walls either side, and a clock tower at the right-hand end. From three photographs of the front and dated
satellite pictures (2017 to 2026). OpenStreetMap does not map the building.

Measured on the satellite pictures, laid on OpenStreetMap's streets and corrected for the lean of the picture: the
plan (hall about 25 x 38 m, front 22.6 m, porch 12.7 m) and the roof lights. Estimated from the photographs, against
the width of the porch: every height (side walls 13.5 m, porch 14.3 m, tower 22.8 m). The back is known only from
above. The municipal library, a separate institution in the wing that runs forward to the right of the tower, is left
out.

`along` runs from the front (north-west) to the back, `out` runs along the front from left to right (south-west).
"""


def draw(h):
    s = h.site(130, 31.195136, 29.913480)
    part = h.part
    p = []
    # The hall, a slightly raised roof edge, the low strip on the street side.
    p.append(part(s.box(5, 42.7, -13, 12), 0, 13.5))
    p.append(part(s.box(5, 42.7, -16.5, -13), 0, 4.5))
    # The roof lights across the hall.
    for a in (18.7, 25.2, 31.5, 40.5):
        p.append(part(s.box(a - 1.5, a + 1.5, -7.5, 4.5), 13.5, 14.6, 1.1, 'gabled'))
    # The front: base course, side walls with their cornice, the recessed bays between the piers of the porch.
    p.append(part(s.box(-0.4, 5, -12.3, 10.8), 0, 1.4))
    p.append(part(s.box(0, 5, -12, 10.6), 1.4, 13.5))
    p.append(part(s.box(-0.5, 0, -12.4, -6.35), 12.0, 12.6))
    p.append(part(s.box(-0.5, 0, 6.35, 10.6), 12.0, 12.6))
    for o in (-6.35, -2.75, 1.15, 4.75):
        p.append(part(s.box(-1.4, 0, o, o + 1.6), 1.2, 11.6))
    for o in (-4.75, -1.15, 2.75):
        p.append(part(s.box(-0.7, 0, o, o + 2.0), 6.0, 7.2))
    p.append(part(s.box(-1.4, 5, -6.35, 6.35), 11.6, 13.9))
    p.append(part(s.box(-1.8, 5, -6.7, 6.7), 13.9, 14.3))
    # The steps.
    for i in range(4):
        p.append(part(s.box(-1.4 - 0.7 * (4 - i), -1.4 - 0.7 * (3 - i), -7.5, 7.5), 0, round(0.3 * (i + 1), 2)))
    p.append(part(s.box(-1.4, -0.4, -7.5, 7.5), 0, 1.2))
    # The clock tower: shaft, cornice, the clock stage, its eaves, the little lantern.
    a, o = 2.4, 13.4
    p.append(part(s.box(a - 2.8, a + 2.8, o - 2.8, o + 2.8), 0, 17.6))
    p.append(part(s.box(a - 3.1, a + 3.1, o - 3.1, o + 3.1), 17.6, 18.1))
    p.append(part(s.box(a - 2.2, a + 2.2, o - 2.2, o + 2.2), 18.1, 20.9))
    p.append(part(s.box(a - 3.0, a + 3.0, o - 3.0, o + 3.0), 20.9, 21.5))
    p.append(part(s.box(a - 1.0, a + 1.0, o - 1.0, o + 1.0), 21.5, 22.8, 0.5, 'pyramidal'))
    o = [s.ring([(-1.4, -6.35), (-1.4, 6.35), (0, 6.35), (0, 10.6), (-0.4, 10.6), (-0.4, 16.2), (5.2, 16.2), (5.2, 12),
                 (42.7, 12), (42.7, -16.5), (5, -16.5), (5, -12), (0, -12), (0, -6.35)])]
    # Its mark: the porch between plain walls, the clock tower to the right.
    mark = ['........###',
            '........#.#',
            '........###',
            '.#####..###',
            '###########',
            '#.....#####',
            '#.#.#.#.###',
            '#.#.#.#####',
            '#.#.#.#.###',
            '#.#.#.#####',
            '###########']
    return {'o': o, 'p': p, 'v': 130, 'g': mark}
