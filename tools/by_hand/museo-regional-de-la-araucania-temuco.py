"""Museo Regional de La Araucania, Temuco: Casa Thiers, a two-storey villa of 1924 in its park on Avenida Alemania.

Sources: the outline OpenStreetMap maps (way 51653575); Esri World Imagery, from which the roof lines are measured; the
museum register's photograph of the front (registromuseoschile.cl, article 50652). The year 1924 is from the museum's
own article on the house. No height is published: storeys, eaves and ridge are estimated from the photograph, against
its doors and windows.
The house: a hipped green roof with a gable over the bay left of the middle, a porch and loggia under a lower roof along
the front, a terrace with a wide stair, a low strip on the west and another behind.
`along` runs east-south-east with the front (bearing 106); `out` runs to the back, so the front is at negative `out`.
"""


def draw(h):
    s = h.site(106.2, -38.737343, -72.603169)     # the south-west corner of the mapped outline
    part = h.part

    def slope(ring, base, top, roof, d):
        return [[ring], base, top, roof, 'skillion', d, 0]
    p = [
        # the terrace in front and its stair
        part(s.box(0.6, 23.4, -21.4, -16.5), 0, 1.9),
        part(s.box(0.6, 13.2, -21.7, -21.4), 0, 2.7),
        part(s.box(18.8, 23.4, -21.7, -21.4), 0, 2.7),
        part(s.box(13.2, 18.8, -22.4, -21.4), 0, 1.4),
        part(s.box(12.8, 19.2, -23.3, -22.4), 0, 0.9),
        part(s.box(12.4, 19.6, -24.1, -23.3), 0, 0.4),
        # the house: two storeys under a hipped roof, its south-east corner cut back
        part(s.box(3.0, 22.5, -16.5, -7.0), 0, 9.2),
        part(s.box(3.0, 18.7, -7.0, -4.4), 0, 9.2),
        slope(s.ring([(2.4, -17.0), (23.0, -17.0), (17.0, -12.0), (9.5, -12.0)]), 9.0, 12.2, 3.0, 16),
        slope(s.ring([(23.0, -17.0), (23.0, -6.6), (21.0, -6.6), (17.0, -12.0)]), 9.0, 12.2, 3.0, 106),
        slope(s.ring([(2.4, -4.0), (19.0, -4.0), (19.0, -6.6), (21.0, -6.6), (17.0, -12.0), (9.5, -12.0)]), 9.0, 12.2, 3.0, 196),
        slope(s.ring([(2.4, -17.0), (2.4, -4.0), (9.5, -12.0)]), 9.0, 12.2, 3.0, 286),
        # the gabled bay
        part(s.box(13.2, 18.8, -18.0, -16.5), 0, 9.2),
        [[s.box(12.7, 19.3, -18.9, -11.5)], 9.0, 11.8, 2.6, 'gabled', None, 0],
        # porch and loggia roof along the front, on its columns
        slope(s.box(6.6, 19.8, -19.8, -16.5), 5.7, 6.9, 0.9, 16),
        part(s.box(13.4, 14.0, -19.4, -18.8), 1.9, 5.7),
        part(s.box(18.0, 18.6, -19.4, -18.8), 1.9, 5.7),
        part(s.box(11.2, 11.6, -19.2, -18.8), 1.9, 5.7),
        part(s.box(9.0, 9.4, -19.2, -18.8), 1.9, 5.7),
        part(s.box(6.9, 7.3, -19.2, -18.8), 1.9, 5.7),
        # the low strip on the west and the one behind
        slope(s.ring([(-0.6, -14.4), (3.0, -15.6), (3.0, -1.0), (0.2, -1.0)]), 0, 6.2, 1.4, 286),
        slope(s.box(3.0, 18.7, -4.4, -0.6), 0, 5.6, 1.2, 196),
        # the chimney
        part(s.box(8.8, 9.9, -12.3, -11.2), 11.0, 13.4),
    ]
    o = [s.ring([(-0.6, -14.4), (0.6, -14.8), (0.6, -21.7), (12.4, -21.7), (12.4, -24.1), (19.6, -24.1), (19.6, -21.7),
                 (23.4, -21.7), (23.4, -6.6), (18.7, -6.6), (18.7, -0.6), (0.2, -0.6)])]
    g = ['...#.......',
         '..###......',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '.#########.',
         '#.#.#.#.#.#',
         '###.#######',
         '##...######']
    return {'o': o, 'p': p, 'v': 196, 'g': g}
