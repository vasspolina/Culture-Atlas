"""Bezisten Gallery, Stip: the old covered market, a long stone hall that steps back twice as it rises, under three lead roofs.

A lower wall runs round the whole building with a lead ledge on top; the upper wall stands about 1 m behind it, with cut
corners; on that sit three low drums, the two end ones broad with cut corners, the middle one eight-sided and higher.

Measured: the length, width and direction from Esri's aerial (33 by 14.6 m; OpenStreetMap's outline, 33.5 by 16.3 m, is wider
than the building stands in the aerial), and the place of the three domes from the same picture.
Solved from three photographs together (the front, the front corner, and one from above at the far corner) with that plan:
ledge 3.8 m, upper wall 7.5 m, end drums 9.2 m, their roofs 11.1 m, middle drum 10.5 m and its roof 12.1 m. No surveyed height
is open here, so these can be some 8 per cent out. The ground is drawn level.
`along` runs from the entrance front (west-south-west) to the far end, `out` to the right of that, to the street with the cars.
"""


def draw(h):
    s = h.site(69, 41.737530, 22.192676)
    part = h.part
    A, B = 16.4, 7.3

    def cut(a0, a1, o0, o1, c):
        return s.ring([(a0 + c, o0), (a1 - c, o0), (a1, o0 + c), (a1, o1 - c), (a1 - c, o1), (a0 + c, o1), (a0, o1 - c), (a0, o0 + c)])

    i, d = 1.1, 2.3
    p = [
        part(s.box(-A, A, -B, B), 0, 3.8),
        part(cut(-A + i, A - i, -B + i, B - i, 1.2), 3.8, 7.5),
    ]
    for a0, a1 in ((-A + d, -5.0), (5.0, A - d)):
        p.append(part(cut(a0, a1, -B + d, B - d, 1.4), 7.5, 9.2))
        p.append(part(cut(a0, a1, -B + d, B - d, 1.4), 9.2, 11.1, 1.9, 'dome'))
    p.append(part(cut(-5.2, 5.2, -5.2, 5.2, 3.05), 7.5, 10.5))
    p.append(part(cut(-5.2, 5.2, -5.2, 5.2, 3.05), 10.5, 12.1, 1.6, 'dome'))
    mark = ['....###....',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '...........',
            '.#########.',
            '.#########.',
            '...........',
            '###########',
            '#####.#####',
            '#####.#####']
    # From the south-west, over the paved place: the entrance front and the long side on the street.
    return {'o': [s.box(-A, A, -B, B)], 'p': p, 'v': 40, 'g': mark}
