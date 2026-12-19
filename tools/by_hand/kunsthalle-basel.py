"""Kunsthalle Basel, Steinenberg 7, Basel (Johann Jakob Stehlin the Younger, 1869 to 1872; extended up to 1927;
renovated by Miller & Maranta, 2004; the Swiss Architecture Museum has been housed in it since then).

There is no mapped file for this record. The outline is OpenStreetMap way 355114694 (Geodaten Kanton Basel-Stadt), which
holds the record's pin and both museums' entrances, and which matches the aerial view (Esri World Imagery): a block of
39 by 20 m along the Steinenberg, with a narrow skylit wing of about 10 by 22 m running south from its east end beside
the restaurant garden. Photographs (Wikimedia Commons: the Steinenberg front from the east, the corner with the
Klostergasse from the north-west, the garden side from the south-west) show a stone palazzo of a rusticated ground floor
and one tall main floor under a balustraded attic, and over the middle of the block a curved green copper roof whose
flat glazed top carries an iron railing with finials; the aerial view shows that roof over along 6 to 31 and out 2.5 to
16, with flat roofs at both ends of the block. Plan figures come from the outline and the aerial view. All heights are
estimated from the photographs, no height is published: attic cornice 15 m, balustrade 16 m, copper roof to 21 m,
railing to 21.8 m, finials to 23.2 m, south wing 7 m to the eaves under glazed ridges at 9.5 m. `along` runs east-south-east down the Steinenberg facade
from its corner with the Klostergasse; `out` runs south-south-west, into the block and towards the garden.
"""

OUTLINE = [[7.5908651, 47.5536707], [7.5908722, 47.5536913], [7.590875, 47.553691], [7.5909074, 47.553791],
           [7.5909848, 47.5537786], [7.5909855, 47.5537805], [7.5910163, 47.5537765], [7.5910158, 47.5537746],
           [7.5911928, 47.5537515], [7.5913024, 47.5537371], [7.5913032, 47.5537393], [7.5913342, 47.5537351],
           [7.5913336, 47.553733], [7.5913805, 47.5537268], [7.5913811, 47.5537289], [7.5914124, 47.5537247],
           [7.5914116, 47.553722], [7.5914157, 47.5537216], [7.5913827, 47.5536146], [7.5913766, 47.5536155],
           [7.5913532, 47.5535341], [7.5914156, 47.5535264], [7.5913345, 47.553371], [7.5912075, 47.5533913],
           [7.5912623, 47.5535861], [7.5912209, 47.5535917], [7.5912146, 47.5535699], [7.5908718, 47.5536137],
           [7.5908869, 47.5536675], [7.5908651, 47.5536707]]


def draw(h):
    # The corner of the Steinenberg and the Klostergasse; the Steinenberg front runs at 101.4 degrees.
    s = h.site(101.4, 47.553791, 7.5909074)
    part = h.part
    p = []
    # The main block, to the attic cornice.
    p.append(part(s.ring([(-0.5, 13.8), (-0.2, 11.4), (0, 0), (39.0, 0), (38.9, 12.2), (38.4, 12.2), (38.5, 19.9),
                          (1.3, 19.9), (1.2, 13.8)]), 0, 15.0))
    # The balustrade along the attic: the Steinenberg front, the Klostergasse end, the east end and the garden side.
    for a0, a1, o0, o1 in ((0, 39.0, 0, 0.6), (0, 0.6, 0, 13.8), (38.3, 38.9, 0, 12.2), (1.3, 30.6, 19.3, 19.9)):
        p.append(part(s.box(a0, a1, o0, o1), 15.0, 16.0))
    # The curved copper roof over the exhibition halls, rising from behind the attic, flat and glazed on top.
    p.append(part(s.box(6.0, 31.0, 2.5, 16.0), 15.0, 21.0, 5.0, 'mansard'))
    # The iron railing round its glazed top, and the finials at its corners.
    p.append(part(s.box(12.0, 25.0, 6.5, 11.8), 21.0, 21.8))
    for a in (12.0, 24.6):
        for o in (6.5, 11.4):
            p.append(part(s.box(a, a + 0.4, o, o + 0.4), 21.8, 23.2))
    # The skylit wing running south beside the garden, its roof in three glazed ridges (aerial view).
    p.append(part(s.ring([(30.6, 17.1), (38.5, 17.1), (38.5, 21.4), (43.2, 21.3), (40.7, 39.5), (30.9, 39.2)]), 0, 7.0))
    for o0, o1 in ((20.5, 26.5), (27.0, 32.5), (33.0, 39.0)):
        p.append(part(s.box(31.5, 40.0, o0, o1), 7.0, 9.5, 2.5, 'gabled'))
    # Its mark: the Steinenberg front, the balustrade, the copper roof with its railing and finials.
    mark = ['...#...#...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the Steinenberg, looking south-south-west at the front.
    return {'o': [OUTLINE], 'p': p, 'v': 196, 'g': mark}
