"""Ulster Museum, Botanic Gardens, Belfast: James Cumming Wynne's classical Portland stone museum of 1929, left unfinished, and
Francis Pym's concrete extension opened in 1972, whose stacked and jutting blocks take over from the stone on the north front
and wrap the whole east end (names and dates from Wikipedia and the SOS Brutalism and INTBAU pages on the building).

The outline is OpenStreetMap's. The roofs (the wide white roof over the middle, the dark slope behind the north front, the
skylights on the west, the separate blocks at the east end) were placed on Esri's aerial imagery, moved about 5 m to fit
the outline. No height is published in the sources found: the tiers of the east end were scaled from a level photograph
of it on Wikimedia Commons (The west facade of the Ulster Museum - geograph.org.uk - 3166335, which in fact shows the
east side) against its 50 m length, and the stone front from Ulster Museum 2.JPG against the 13 m of its pavilion; both
may be a metre or two out. The jutting blocks beside the entrance were set by eye from photographs there and in the
INTBAU article. The south side is known only from above, and its heights are guesses.
`along` runs east with the north front (bearing 76), `out` runs south from the front towards the graveyard.
"""


def draw(h):
    s = h.site(76, 54.582, -5.935)
    b, part = s.box, h.part
    p = [
        # The stone museum: the wing along the north front, with its attic.
        part(b(-51.8, 5.0, -60.8, -51.0), 0, 15.8),
        part(b(-32.7, 5.0, -61.4, -58.0), 15.0, 16.0),
        part(b(-32.7, 7.0, -59.6, -51.0), 15.8, 17.8),
        # The front pavilion, its cornice, attic and small pediment; the end bay beside it.
        part(b(-45.9, -32.7, -63.1, -52.0), 0, 15.4),
        part(b(-46.6, -32.0, -63.9, -52.0), 15.4, 16.4),
        part(b(-45.3, -33.3, -62.4, -53.0), 16.4, 20.0),
        part(b(-42.2, -36.4, -62.9, -58.0), 16.4, 21.0, 1.2, 'gabled'),
        part(b(-52.4, -45.9, -61.6, -51.0), 15.0, 16.0),
        part(b(-50.8, -45.3, -59.8, -51.0), 16.0, 18.6),
        # The west range with its row of skylights, and the south-west wing.
        part(b(-50.4, -30.0, -51.2, -23.0), 0, 15.8),
        part(b(-52.6, -50.2, -29.8, -18.6), 0, 15.8),
        part(b(-52.6, -50.2, -60.9, -51.1), 0, 15.8),
        part(b(-43.6, -30.0, -53.0, -23.0), 15.8, 18.4, 1.0, 'gabled'),
        part(b(-49.6, -45.0, -50.6, -30.0), 15.8, 17.4, 1.2, 'round'),
        part(b(-50.8, -26.5, -23.0, -16.1), 0, 17.2),
        part(b(-26.5, -11.1, -23.0, -19.2), 0, 17.2),
        part(b(-15.8, -11.1, -23.0, -13.7), 0, 17.2),
        # The wide roof over the middle, and the lower block on the south.
        part(b(-30.4, 5.4, -51.0, -23.0), 0, 20.6, 1.6, 'gabled'),
        part(b(-6.9, 5.0, -23.0, -12.1), 0, 12.0),
        # The extension, from the ground up: walls set back, a long jutting band, a terrace, then three separate blocks.
        part(b(5.0, 21.8, -60.6, -13.4), 0, 5.2),
        part(b(4.6, 23.8, -62.5, -12.1), 5.2, 10.0),
        part(b(5.0, 20.4, -60.8, -13.4), 10.0, 13.0),
        part(b(7.0, 22.6, -63.0, -42.8), 12.8, 22.4),
        part(b(5.4, 21.4, -42.8, -22.8), 11.4, 19.2),
        part(b(6.4, 19.8, -22.8, -12.4), 11.4, 20.4),
        part(b(5.4, 11.0, -20.4, -13.0), 13.0, 21.6),
        # The blocks that jut from the stone front, and the upswept canopy over the glazed entrance.
        part(b(-12.4, 3.0, -64.2, -60.0), 9.8, 13.0),
        part(b(-1.0, 7.6, -63.8, -58.0), 14.2, 17.0),
        part(b(-2.4, 5.6, -64.4, -60.0), 5.8, 9.8),
        part(b(-8.6, 14.6, -67.4, -60.6), 0, 3.4),
        part(b(-9.6, 15.6, -68.6, -60.6), 3.4, 4.3),
        part(b(-9.6, 15.6, -69.8, -67.8), 3.8, 5.0),
    ]
    # The columns between the pavilion and the extension.
    for a in (-29.6, -25.8, -22.0, -18.2):
        p.append(part(s.circle(a, -61.5, 0.6, 10), 5.4, 15.0))
    outline = s.ring([(-51.8, -60.9), (-45.9, -60.9), (-45.9, -63.1), (-32.7, -63.1), (-32.7, -60.7), (4.6, -60.7), (4.6, -62.5), (23.8, -62.5),
                      (23.7, -12.1), (-6.9, -12.1), (-6.8, -13.7), (-11.1, -13.7), (-11.1, -19.2), (-26.5, -19.2), (-26.5, -16.0), (-50.8, -16.1),
                      (-50.8, -18.5), (-52.6, -18.6), (-52.6, -29.8), (-50.2, -29.8), (-50.2, -51.2), (-51.8, -51.1)])
    # The north front: the concrete blocks on the left, breaking into the columned stone front on the right.
    mark = ['.........#.',
            '###.....###',
            '###########',
            '#######.#.#',
            '..#####.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '..#########',
            '######.#.#.',
            '..#########']
    return {'o': [outline], 'p': p, 'v': 166, 'g': mark}
