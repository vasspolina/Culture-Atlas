"""The Slovak National Museum in Martin, Mala hora 2: the museum's large second building, finished in 1932, on the hill at
the top of a stepped garden. Today the Ethnographic Museum. A long three-storey front with an open loggia along the
ground floor between two plain ends, a hipped roof, and a separate block behind joined on by a short link.

The record's pin stood at the museum's first building (A. Kmeta 20, the Andrej Kmet Museum); the record's address is this
one, so this one is drawn, in absolute coordinates.

Measured: the outline (OpenStreetMap, checked on Esri's aerial picture) and the full height of both blocks, 20 and 19.6 m
(the Slovak state building set in EUBUCCO). Three photographs of the front (snm.sk, medvedkudajlabku.sk, relaxos.sk)
solved together with the mapped plan give 15.5 m for the eaves, 4.2 for the top of the loggia and 19.2 +-1.7 for the
ridge, so the measured height is the ridge's. The front has 19 bays of 2.96 m.
Estimated: the loggia's depth, the line of the ridge (from above) and the height of the link. No photograph of the back was
found: the block behind is known from above and from its measured height only.

`along` runs with the front, north to south; `out` runs west, towards the garden and the town. Heights are from the
forecourt at the door.
"""


def draw(h):
    s = h.site(193.8, 49.0639, 18.92843)
    part, b = h.part, s.box
    n, e, f, k, m = -39.3, 38.1, 3.05, -16.15, -12.6     # ends, front, back of the ends, back of the middle
    n1, e1 = -28.9, 27.4                                  # where the deeper ends stop
    r = (f + k) / 2                                       # the ridge

    def slope(pts, way):
        """One plane of the roof, falling towards the bearing `way`."""
        return [[s.ring(pts)], 15.5, 20, 4.5, 'skillion', way % 360, 0]

    p = [
        # The upper storeys over the loggia; the ground floor set back behind it; the plain ends.
        part(b(n1, e1, m, f), 4.2, 15.5),
        part(b(n1, e1, m, f - 3), 0, 4.2),
        part(b(n, n1, k, f), 0, 15.5),
        part(b(e1, e, k, f), 0, 15.5),
        # The roof, plane by plane: front, two hips, the backs of the ends, the back of the middle.
        slope([(n, f), (e, f), (e - 9.6, r), (n + 9.6, r)], 283.8),
        slope([(n, k), (n, f), (n + 9.6, r)], 13.8),
        slope([(e, k), (e, f), (e - 9.6, r)], 193.8),
        slope([(n, k), (n1, k), (n1, r), (n + 9.6, r)], 103.8),
        slope([(e, k), (e1, k), (e1, r), (e - 9.6, r)], 103.8),
        slope([(n1, m), (e1, m), (e1, r), (n1, r)], 103.8),
        # The link and the block behind.
        part(b(-7.5, 5.0, -20.5, m), 0, 12),
        part(b(-8.3, 7.0, -54.7, -20.5), 0, 19.6),
    ]
    # The piers of the loggia.
    for i in range(18):
        a = -0.6 + 2.957 * (i - 8.5)
        p.append(part(b(a - .45, a + .45, f - .9, f), 0, 4.2))
    o = s.ring([(n, f), (e, f), (e, k), (e1, k), (e1, m), (5.0, m), (5.0, -20.5), (7.0, -20.5), (7.0, -54.7), (-8.3, -54.7),
                (-8.3, -20.5), (-7.5, -20.5), (-7.5, m), (n1, m), (n1, k), (n, k)])
    # From the garden: the long roof, the rows between the plain ends, the loggia.
    mark = ['.#########.',
            '###########',
            '...........',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    return {'o': [o], 'p': p, 'v': 75, 'g': mark}
