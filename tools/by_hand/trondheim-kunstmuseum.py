"""Trondheim Kunstmuseum, the main building at Bispegata 7b beside the cathedral: the gallery put up in 1930 for the
art society (Peter Daniel Hofflund is named as its architect), brick, in three wings round a court open to the south.

The court is closed by a later blue glass front with a raised glazed roof running back between the wings; before it
stand a round stair in a wooden lattice and an open timber porch. The brick wings carry a low roof with a broad band of
skylights. The museum's second address, Gråmølna, is another building and is not drawn.

Measured: the outline and the porch from OpenStreetMap; the roof heights from the Norwegian mapping authority's open 1 m
surface model (hoydedata.no). Trees cover the south end there, so the blue front's own line, the lattice stair and the
porch are set from photographs (Wikimedia Commons and Flickr, from the south-west and the south-east): estimates.

`along` runs with the street front on Bispegata, from west to east; `out` runs south, into the park.
"""


def draw(h):
    s = h.site(86.3, 63.4272, 10.3944)
    part = h.part

    def wings(d, c):
        """The three wings as one U, drawn in by d from the outer walls and by c from the court."""
        w, e, n, f = -9.4 + d, 23.4 - d, -31.1 + d, -3.7 - d
        return s.ring([(w, n), (e, n), (e, f), (13.6 + c, f), (13.6 + c, -19.0 - c), (-0.8 - c, -19.0 - c), (-0.8 - c, f), (w, f)])

    p = [
        # The brick wings, their eaves, and the roof rising in three steps to the flat band of skylights.
        part(wings(0.0, 0.0), 0, 9.8),
        part(wings(-0.3, 0.0), 9.8, 10.3),
        part(wings(1.3, 0.2), 10.3, 11.2),
        part(wings(2.3, 0.5), 11.2, 11.9),
        part(wings(3.3, 0.9), 11.9, 12.5),
        # The court closed in glass, and the raised roof over its middle, which runs forward to the blue front.
        part(s.box(-0.8, 13.6, -19.0, -4.2), 0, 9.8),
        part(s.box(2.4, 11.4, -15.4, -2.0), 0, 13.7, 3.5, 'gabled'),
        # The lattice stair.
        part(s.circle(9.2, 0.4, 2.0, 16), 0, 8.0),
        # The timber porch: two walls and the slab across them.
        part(s.ring([(16.7, -3.7), (17.2, -3.7), (16.1, 4.7), (15.6, 4.2)]), 0, 3.9),
        part(s.ring([(20.3, -3.8), (20.8, -3.8), (19.0, 7.8), (18.5, 7.3)]), 0, 3.9),
        part(s.ring([(16.7, -3.7), (20.8, -3.8), (19.0, 7.8), (15.6, 4.2)]), 3.9, 4.4),
        # The steps and stone doorway on the street.
        part(s.box(4.6, 9.4, -32.6, -31.1), 0, 1.2),
        part(s.box(4.9, 9.1, -31.5, -31.1), 0, 6.4),
    ]
    outline = s.ring([(-9.4, -31.1), (23.4, -31.1), (23.4, -3.7), (11.4, -3.7), (11.4, 0.4), (7.0, 0.4), (7.0, -2.0), (2.4, -2.0),
                      (2.4, -3.7), (-9.4, -3.7)])
    # Its mark: the park side, two brick wings and the peaked glass front between them.
    mark = ['.....#.....',
            '....###....',
            '.###.#.###.',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '####.#.####']
    # From the park and the cathedral, looking north-west.
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
