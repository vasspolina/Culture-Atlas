"""Moores Building, Fremantle: W. D. Moore's store, warehouse, stables and house behind one street front.

The buildings went up from the 1840s to the 1890s; the two-storey stucco front to Henry Street was put across them in
1899, and the City restored the whole in 1986-87 and 1994. From the City's booklet on the restoration (freotopia.org:
the street front, the backs of the house, warehouse and stables), the state heritage register's description, a photograph
of the front from the south-west, and Esri's satellite picture. The plan is OpenStreetMap's, with the roofs, the yards
and the rear wings read off the satellite picture. All heights are estimated from the photographs, the front from its
doors (about 9.6 m to the parapet). The mapped strip under the trees in the back yard shows no roof and is left out.
`along` runs north-north-west with Henry Street (340 degrees), `out` runs east, away from the street.
"""


def draw(h):
    s = h.site(340, -32.05634, 115.744871)

    def roofed(a0, a1, o0, o1, top, roof, shape='gabled', across=0):
        q = h.part(s.box(a0, a1, o0, o1), 0, top, roof, shape)
        q[6] = across
        return q

    p = [
        # The street front with its parapet, and the entrance bay under a pediment at the north end.
        h.part(s.box(-7.4, 16.7, -17.4, -16.8), 0, 9.6),
        roofed(16.7, 23.5, -17.6, -16.8, 9.3, 1.4, 'gabled', 1),
        # The warehouse along the street, and its wing to the back with a gable to the yard.
        roofed(-7.4, 16.7, -16.8, -7, 9.4, 2.9),
        roofed(-7.4, 1.2, -12, 5.2, 9.2, 2.7),
        # The middle wing between the two small yards.
        roofed(7.8, 12.6, -7.5, 3, 8.2, 1.8),
        # The house behind the entrance bay.
        roofed(16.7, 23.5, -16.8, -8.8, 8.8, 1.9, 'hipped'),
        roofed(18.2, 23.5, -8.8, 2.5, 8, 1.4, 'hipped'),
        # The rebuilt stables and the workshop at the back.
        roofed(-7.2, -0.6, 5.2, 13, 4.6, 1.4),
        roofed(-7.2, 3.4, 13, 19.8, 4.2, 1.2),
    ]
    o = s.ring([(-7.4, -17.4), (23.5, -17.4), (23.5, 2.5), (18.2, 2.5), (18.2, -7), (12.6, -7), (12.6, 3), (7.8, 3), (7.8, -7),
                (1.2, -7), (1.2, 5.2), (-0.6, 5.2), (-0.6, 13), (3.4, 13), (3.4, 19.8), (-7.4, 19.8)])
    mark = ['.#.........',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 70, 'g': mark}
