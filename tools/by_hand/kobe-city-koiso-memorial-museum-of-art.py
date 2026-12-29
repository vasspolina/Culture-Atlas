"""Kobe City Koiso Memorial Museum of Art, Rokko Island, Kobe (finished 1992): two tall gabled blocks joined by a low
curved gallery in front, with a court behind that holds the painter's own studio, moved here.

From a photograph of the front from the south-west (museum.or.jp), one of the court from inside (walkerplus.com) and
aerial pictures (Geospatial Information Authority of Japan, Esri). The two blocks and the curve stand on OpenStreetMap's
outlines, which agree with the aerials. The low galleries round the court, missing there, are from the aerial.
All heights are estimated from the front photograph, by its doors: eaves 8.7 m, ridges 12.1 m, curved gallery 4.7 m.
The studio's roof is estimated from the court picture and the aerial: short slope to the west, long one to the east.
`along` runs east (82.5 degrees) with the front, `out` runs south.
"""


def draw(h):
    s = h.site(82.5, 34.692806, 135.267194)

    def curve(r0, r1):
        """A strip of the curved gallery between two radii, from one block to the other."""
        x = [-12.1 + 32.4 * i / 14 for i in range(15)]
        f = lambda r: [(a, -14.7 + (r * r - (a - 4) ** 2) ** .5) for a in x]
        return s.ring(f(r1) + f(r0)[::-1])
    p = [
        # The two blocks, gable ends to the front.
        h.part(s.box(-28.4, -12.1, -2, 16.5), 0, 12.1, 3.4, 'gabled'),
        h.part(s.box(20.3, 35.3, -2.1, 16.2), 0, 12.1, 3.4, 'gabled'),
        # The curved gallery: glass set back behind a row of piers, and its low roof in steps.
        h.part(curve(27.5, 32.2), 0, 3),
        h.part(curve(27.5, 34), 3, 3.5),
        h.part(curve(28.3, 32.9), 3.5, 4.1),
        h.part(curve(29.2, 31.8), 4.1, 4.7),
        # The low galleries round the court.
        h.part(s.box(-12.1, -8.8, -15, 10.5), 0, 3.8),
        h.part(s.box(-8.8, 19.5, -15, -10.6), 0, 3.8),
        h.part(s.box(16.8, 19.5, -10.6, 9.5), 0, 3.8),
        # The studio.
        [[s.box(-4.2, .2, -5.5, 2.5)], 0, 6.3, 2.2, 'skillion', 262.5, 0],
        [[s.box(.2, 8.8, -5.5, 2.5)], 0, 6.3, 3.1, 'skillion', 82.5, 0],
    ]
    for i in range(8):
        a = -9.5 + 27 * i / 7
        b = -14.7 + (33.4 ** 2 - (a - 4) ** 2) ** .5
        p.append(h.part(s.box(a - .35, a + .35, b - .35, b + .35), 0, 3))
    o = s.ring([(-28.4, -2), (-12.1, -2), (-12.1, -15), (19.5, -15), (19.5, -2.1), (35.3, -2.1), (35.3, 16.2), (20.3, 16.2), (20.3, 15.1),
                (12, 18.3), (4, 19.3), (-4, 18.3), (-12.1, 15.3), (-12.1, 16.5), (-28.4, 16.5)])
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '#####.#####',
            '###########',
            '####.#.####',
            '####.#.####',
            '####.#.####']
    return {'o': [o], 'p': p, 'v': 15, 'g': mark}
