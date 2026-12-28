"""Hosomi Museum, Kyoto, by Tadasu Oe (opened March 1998): a brick block on a street corner under a thin curved roof.

The roof stands free over an open terrace at the east end, where the corner of the block is cut out around a balcony. Architect and
opening from artagenda.jp. From two photographs of the corner (the museum's site and artagenda.jp), a view of the terrace under the
roof, and two aerial pictures. The plan of the block and the greatest height, 10.1 m, are the city's 3D model's (Project PLATEAU).
Estimated from the photographs: walls 6.7 m, the fall of the roof to 8 m at the back, the cut corner. The low part behind, with its
sunken court, is placed from the aerial pictures and its height, 5 m, is a guess. The houses west and north are not drawn.
`along` runs east, `out` runs south, to the street.
"""


def draw(h):
    s = h.site(90, 35.013833, 135.779639)

    def roof(o0, o1, lo, hi):               # a strip of the curved roof, falling north
        return [[s.box(-9, 17.4, o0, o1)], round(lo - .5, 2), hi, round(hi - lo, 2), 'skillion', 0, 0]

    p = [
        # The brick block; its south-east corner is cut out over a balcony.
        h.part(s.box(-8.8, 12.2, -.2, 9.8), 0, 6.4),
        h.part(s.box(12.2, 15.8, -.2, 6), 0, 6.7),
        h.part(s.box(12.2, 14.6, 6, 8.6), 0, 2.9),
        h.part(s.box(12.2, 16.2, 6, 10), 2.9, 3.2),
        h.part(s.box(12.2, 14.8, 6, 8.8), 5, 6.4),
        # The top storey, back from the terrace, and the piers under the roof.
        h.part(s.box(-8.8, 5.5, -.1, 3), 6.4, 7.6),
        h.part(s.box(-8.8, 5.5, 3, 6), 6.4, 8.7),
        h.part(s.box(-8.8, 5.5, 6, 9.7), 6.4, 9.3),
        h.part(s.box(5.5, 6.3, 9, 9.8), 6.4, 9.4),
        h.part(s.box(11, 12, .4, 1.4), 6.4, 7.8),
        # The curved roof.
        roof(6.4, 10.4, 9.8, 10.1), roof(3, 6.4, 9.1, 9.8), roof(-.6, 3, 8, 9.1),
        # Behind: low roofs around the sunken court, and the wall to the side street.
        h.part(s.box(-7.2, -4.6, -13.2, -.2), 0, 5),
        h.part(s.box(-4.6, -.1, -7.2, -5.2), 0, 5),
        h.part(s.box(-.1, 8.9, -13.2, -5.2), 0, 5),
        h.part(s.box(-7.2, 8.9, -16.2, -13.2), 0, 5),
        h.part(s.box(8.9, 15.8, -5.5, -5), 0, 5.4),
        h.part(s.box(15.3, 15.8, -5, -.2), 0, 5.4),
    ]
    o = [(-8.8, 9.8), (15.8, 9.8), (15.8, -5.5), (8.9, -5.5), (8.9, -16.2), (-7.2, -16.2), (-7.2, -.2), (-8.8, -.2)]
    mark = ['....###....',
            '..#######..',
            '###########',
            '##..#....#.',
            '###.#..###.',
            '##########.',
            '#####.####.',
            '#####.####.',
            '##########.']
    return {'o': [s.ring(o)], 'p': p, 'v': 318, 'g': mark}
