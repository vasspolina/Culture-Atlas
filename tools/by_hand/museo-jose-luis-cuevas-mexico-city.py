"""Museo José Luis Cuevas, Academia 13, Mexico City: the old convent of Santa Inés, two storeys round a large arcaded
court that is now roofed in glass on steel trusses.

The outline is OpenStreetMap's; the ranges, the glass roof with its nine ridges and the gap in the west range are measured on
Esri's aerial picture, which fits that outline within about 1.5 m. The front comes from one night photograph from the
south-east (Flickr): two storeys, eight upper windows with balconies, a plain cornice. The court comes from Flickr
photographs. No height is published: about 10.5 m is scaled from the doors, and the glass roof (11.8 m) is an estimate.
The spacing of the windows is estimated. The church of Santa Inés, which adjoins it on the south, is not drawn.

`along` runs south with the front on Calle Academia, `out` west into the block.
"""


def draw(h):
    s = h.site(187.1, 19.4338348, -99.1288799)
    p = []

    def b(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The front range, its parapet and cornice.
    b(0, 41.2, 0.7, 9.3, 9.9)
    b(0, 41.2, 0, 0.7, 10.7)
    b(0, 41.2, -0.4, 0, 10.5, 10.1)
    b(0, 41.2, -0.15, 0, 1.2)
    # Upper windows on balconies, openings below.
    for k in range(8):
        a = 3.4 + k * 4.9
        b(a - 1.0, a + 1.0, -0.15, 0, 8.6, 5.9)
        b(a - 1.2, a + 1.2, -0.7, 0, 5.9, 5.0)
        b(a - 1.0, a + 1.0, -0.12, 0, 4.0, 1.2)
    # The south end's banded corner.
    b(40.3, 41.2, -0.25, 0, 10.1)
    # The north range.
    b(2.4, 9.8, 9.3, 21.6, 9.9)
    b(2.7, 5.7, 10.2, 13.7, 12.3, 9.9)
    b(5.6, 9.8, 21.6, 48.5, 9.9)
    b(2.4, 5.6, 29.5, 36, 9.9)
    b(1.8, 5.6, 21.6, 29.5, 5)
    b(1.8, 5.6, 36, 48.5, 5)
    # The west range, open between its two parts.
    b(9.8, 27.6, 41.8, 48.5, 9.9)
    b(27.6, 33.6, 41.8, 48.3, 5)
    b(33.6, 40, 41.8, 48.3, 9.9)
    # The court with its galleries, under the glass roof.
    b(9.8, 41.2, 9.3, 41.8, 10.2)
    b(10.6, 40.4, 10, 41.2, 11.4, 10.2)
    for k in range(9):
        a = 13.6 + k * 3.03
        b(a - 0.2, a + 0.2, 10, 41.2, 11.8, 11.4)
    o = [s.ring([(0, 0), (41.3, 0), (41.3, 46.2), (39.9, 46.3), (39.9, 48.5), (1.8, 48.5), (1.8, 8), (0, 8)])]
    # Its mark: La Giganta, the bronze that stands in the court, between the pillars of the two galleries.
    mark = ['###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#.#######.#',
            '###########',
            '#.#######.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the south-east, up Calle Academia, from a little above.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
