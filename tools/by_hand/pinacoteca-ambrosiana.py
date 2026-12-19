"""Palazzo dell'Ambrosiana, Milan: the Biblioteca and the Pinacoteca Ambrosiana round their courts.

The library was begun in 1603 for Cardinal Federico Borromeo (first stone 1609; Lelio Buzzi, then Fabio Mangone and
Alessandro Tesauro, with the picture gallery of 1611 to 1618); Giacomo Moraglia enlarged it in 1829 to 1836 with a
neoclassical court and the present front on Piazza Pio XI; a court was roofed over in 1921 to 1923.
OpenStreetMap outlines the block well (way 47076473, "Palazzo dell'Ambrosiana") but gives it no heights and no courts;
the outline is kept as `o`, and its corners are used below. San Sepolcro, the church that bites into the block's south-
west side, is a separate building and is not drawn.

Sources: the OpenStreetMap outline; Esri World Imagery (the glass roof over Moraglia's court, the open Cortile degli
Spiriti Magni round the church's apse, the roof lines of the wings); photographs on Wikimedia Commons of the Piazza Pio
XI front (13 bays, two tall storeys, low hipped roof), the old entrance on Piazza San Sepolcro (the temple-front pronaos
before the tall end of the Sala Federiciana with its lunette window) and the blank flank on Via dell'Ambrosiana.
No heights are published: the front's 15.5 m cornice is measured off a straight-on photograph against its 52 m width;
the Sala Federiciana block (17 m), the pronaos (7 m, pediment to 9.3 m), the roofs and the glass roof are estimates.
`along` runs south-east along the Piazza Pio XI front from the corner with Via dell'Ambrosiana; `out` runs south-west,
into the block, towards Piazza San Sepolcro (the old front at out = 73).
"""


def draw(h):
    s = h.site(133.5, 45.463802, 9.185794)
    part = h.part
    CORNICE, RIDGE = 15.5, 19.0
    p = []

    def wing(pts, cornice=CORNICE, ridge=RIDGE, shape='hipped'):
        p.append(part(s.ring(pts), 0, ridge, ridge - cornice, shape))

    # The front on Piazza Pio XI (Moraglia, 1835).
    wing([(0, 0), (26.6, -0.4), (52.0, -0.3), (52.6, 14), (0, 14)])
    # The wing on Via dell'Ambrosiana, between the front and the Sala Federiciana.
    wing([(0, 14), (12, 14), (12, 45), (0, 45)])
    # The two side wings and the back wing round the covered court.
    wing([(12, 14), (24, 14), (24, 34), (12, 34)])
    wing([(42, 14), (52.6, 14), (53.5, 34), (42, 34)])
    wing([(20.9, 34), (53.5, 34), (53.6, 38.7), (54.0, 44.2), (53.9, 49.3), (41.4, 49.6), (20.9, 49.1)])
    # The glass roof over Moraglia's court.
    p.append(part(s.box(24, 42, 14, 34), 12.5, 14.5, 2.0, 'hipped'))
    # The Sala Federiciana (1603 to 1609): its long blank flank on Via dell'Ambrosiana, its tall end on Piazza San
    # Sepolcro, with the pronaos before it.
    wing([(0, 45), (12, 45), (12, 73.2), (9.9, 73.3), (1.1, 73.1), (-0.7, 73.0)], 17.0, 20.5)
    p.append([[s.box(1.0, 9.6, 73.1, 77.5)], 0, 9.3, 2.3, 'gabled', None, 1])
    # The wing beside it, against the church, with the statue of Federico Borromeo before it.
    wing([(12, 34), (20.9, 34), (20.9, 49.1), (20.3, 58.0), (19.5, 62.2), (18.2, 66.4), (18.2, 73.1), (12, 73.2)],
         15.0, 18.0)
    # The south wing along Via Cardinale Federico, east of the Cortile degli Spiriti Magni and the church, and the low
    # rooms that close round the church's apse.
    wing([(41.4, 49.6), (53.9, 49.3), (53.5, 67.6), (48.4, 82.0), (37.1, 79.0), (37.9, 73.1), (41.2, 60.1)])
    p.append(part(s.ring([(36.7, 59.8), (41.2, 60.1), (37.9, 73.1), (36.2, 72.9), (36.2, 71.9), (37.8, 71.3),
                          (38.8, 69.9), (39.1, 68.5), (39.0, 66.7), (37.9, 65.3), (36.2, 64.5)]), 0, 12.0))

    # The OpenStreetMap outline, way 47076473, in the same frame.
    outline = [s.ring([(20.1, 73.3), (20.2, 70.0), (18.8, 68.6), (18.2, 66.4), (18.9, 64.2), (19.5, 62.2),
                       (20.3, 58.0), (20.9, 49.1), (41.4, 49.6), (41.2, 60.1), (36.7, 59.8), (36.2, 64.5),
                       (37.9, 65.3), (39.0, 66.7), (39.1, 68.5), (38.8, 69.9), (37.8, 71.3), (36.2, 71.9),
                       (36.2, 72.9), (37.9, 73.1), (37.1, 79.0), (48.4, 82.0), (52.4, 67.5), (53.5, 67.6),
                       (54.0, 44.2), (53.6, 38.7), (52.0, -0.3), (26.6, -0.4), (0, 0), (-0.7, 73.0),
                       (1.1, 73.1), (1.0, 77.2), (5.4, 77.4), (9.5, 77.6), (9.9, 73.3), (11.6, 73.6),
                       (11.7, 72.8), (13.4, 73.0)])]
    # Its mark: the pronaos with its pediment, under the lunette of the Sala Federiciana.
    mark = ['...#####...',
            '..#.....#..',
            '.#.......#.',
            '.....#.....',
            '....#.#....',
            '...#...#...',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.']
    # Seen from Piazza Pio XI, looking south-west at the front and the museum's entrance.
    return {'o': outline, 'p': p, 'v': 224, 'g': mark}
