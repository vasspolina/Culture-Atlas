"""Mankon Museum, at the gate of the Mankon palace, Bamenda: one long red hall under a low metal roof, with a raised strip
of roof along the middle and a porch cut into its south-east corner.

It is the large hall with the pale roof on the north side of the palace, beside the point OpenStreetMap calls
"Museum". Nobody has mapped its outline, so the roof, 37.8 by 26.4 m, and the raised strip are measured on Esri's
satellite picture (about 1 m either way). The front, porch and roof edge are drawn from one photograph of the south
side (Wikimedia Commons, "Mankon Palace Museum 1"); the heights are scaled from its door: roof edge about 3.2 m, top
about 6.6 m. The west, north and east sides were not seen from the ground, and the depth of the porch is estimated.
`along` runs east with the front (93.6 degrees), `out` runs south to the palace.
"""


def draw(h):
    s = h.site(93.6, 6.003176, 10.104698)
    part, box = h.part, s.box

    def lean(ring, base, top, roof, to):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = to
        return q

    p = [
        # The hall, short of the porch corner.
        part(box(-18, 8.6, -12.2, 12.2), 0, 3.1),
        part(box(8.6, 15.6, -12.2, 9.2), 0, 3.1),
        part(box(15.6, 18, -12.2, 2), 0, 3.1),
        part(box(8.6, 18, 2, 12.4), 0, 0.15),
        # The two slopes of the roof and the raised strip between them.
        lean(box(-18.9, 18.9, 3.1, 13.2), 3.05, 5.2, 1.95, 183.6),
        lean(box(-18.9, 18.9, -13.2, -2.2), 3.05, 5.2, 1.95, 3.6),
        part(box(-18.6, 18.6, -2.2, 3.1), 3.05, 5.7),
        part(box(-18.9, 18.9, -2.7, 3.6), 5.7, 6.6, 0.7, 'gabled'),
    ]
    # Posts of the porch.
    for a, o in ((13.2, 12), (15.6, 12), (17.8, 12), (17.8, 8.5), (17.8, 5)):
        p.append(part(box(a - 0.17, a + 0.17, o - 0.17, o + 0.17), 0.15, 3.1))
    # The raised roof over the long low one, and the porch at the right.
    mark = ['.#########.',
            '.#########.',
            '###########',
            '###########',
            '#######..##',
            '#######..##',
            '#######..##',
            '###########']
    return {'o': [box(-18, 18, -12.2, 12.2)], 'p': p, 'v': 345, 'g': mark}
