"""Museu Carlos Costa Pinto, Avenida Sete de Setembro 2490, Corredor da Vitória, Salvador.

A white two-storey house of 1958 (A Tarde) that became a museum in 1969, set back behind a garden and a fountain. The
front has a deep porch in the middle, two slim columns carrying the same eaves that run over the wings on each side; the
tiled roof is a hipped ring round a small court. Drawn from OpenStreetMap's rectangle (29.1 by 24.1 m, taken as the
eaves), photographs of the front straight on and at an angle (Flickr), and a satellite view (Esri World Imagery) for the
ridges and the court. No height is published: the eaves at 8.4 m are scaled from the front's width; the ridge at 10.5 m
and the porch's depth of 3.8 m are estimates. The back and sides are not seen. A low tiled building behind it, seen only
from above and not mapped, is left out.
`along` runs up the avenue with the front, from its south corner; `out` runs towards the avenue, the front at out = 0.
"""

BEARING = 17.2


def draw(h):
    s = h.site(BEARING, -12.994921, -38.527235)      # the south-east corner of the eaves
    L, D, EAVE, RIDGE = 29.1, 24.1, 8.6, 10.5
    p = []

    def add(box, base, top):
        p.append(h.part(s.box(*box), base, top))

    def slope(pts, low, high, falls):
        q = h.part(s.ring(pts), low - 0.05, high, round(high - low, 2), 'skillion')
        q[5] = falls % 360
        p.append(q)

    court = (10.8, 16.2, -16.5, -11.9)
    # The house, with the court open in it, and the two wings in front.
    p.append([[s.box(0.8, 28.3, -23.3, -4.6), s.box(*court)], 0, 8.4, 0, '', None, 0])
    add((0.8, 9.0, -4.6, -0.8), 0, 8.4)
    add((20.1, 28.3, -4.6, -0.8), 0, 8.4)
    # The porch: a step, two columns on plinths.
    add((9.0, 20.1, -4.6, -0.4), 0, 0.5)
    for a in (12.1, 16.6):
        p.append(h.part(s.box(a - 0.45, a + 0.45, -1.7, -0.8), 0.5, 1.4))
        p.append(h.part(s.circle(a, -1.25, 0.28, 10), 1.4, 8.4))
    # The balconies of the upper floor.
    for a0, a1, o in ((2.2, 6.8, -0.8), (11.6, 17.6, -4.6), (22.3, 26.9, -0.8)):
        add((a0, a1, o, o + 0.9), 4.3, 5.2)
    # The eaves, then the ring of roof: four slopes out and four into the court.
    p.append([[s.box(0, L, -D, 0), s.box(*court)], 8.4, EAVE, 0, '', None, 0])
    a0, a1, o0, o1 = 5.0, 23.6, -19.2, -4.6          # the ridges
    c0, c1, q0, q1 = court
    slope([(0, 0), (L, 0), (a1, o1), (a0, o1)], EAVE, RIDGE, BEARING + 90)
    slope([(0, -D), (L, -D), (a1, o0), (a0, o0)], EAVE, RIDGE, BEARING + 270)
    slope([(0, 0), (0, -D), (a0, o0), (a0, o1)], EAVE, RIDGE, BEARING + 180)
    slope([(L, 0), (L, -D), (a1, o0), (a1, o1)], EAVE, RIDGE, BEARING)
    slope([(a0, o1), (a1, o1), (c1, q1), (c0, q1)], EAVE, RIDGE, BEARING + 270)
    slope([(a0, o0), (a1, o0), (c1, q0), (c0, q0)], EAVE, RIDGE, BEARING + 90)
    slope([(a0, o0), (a0, o1), (c0, q1), (c0, q0)], EAVE, RIDGE, BEARING)
    slope([(a1, o0), (a1, o1), (c1, q1), (c1, q0)], EAVE, RIDGE, BEARING + 180)

    # Its mark: the wide front, its low roof, and the porch with two columns.
    mark = ['..#######..',
            '###########',
            '###.....###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # Opens from the garden, square to the front.
    return {'o': [s.box(0, L, -D, 0)], 'p': p, 'v': 287, 'g': mark}
