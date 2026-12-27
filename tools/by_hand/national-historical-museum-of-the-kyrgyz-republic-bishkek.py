"""National Historical Museum of the Kyrgyz Republic, Ala-Too Square, Bishkek (R. Asylbekov, K. Ibraev, S. Abyshev,
V. Ivanov and others, 1984, as the Frunze branch of the Lenin Museum; rebuilt inside from 2016).

A square marble-faced block on a paved terrace, each seen face cut by a great stepped frame round a recessed glass wall,
with a low square lantern in the middle of the roof.

The plan is OpenStreetMap's (53.6 x 54.6 m), and the satellite picture agrees; the lantern (19 x 25 m), the stair heads
at the corners of the roof and the terrace are read from the satellite picture. Photographs seen: the south front with
the east side (two), and the entrance block. Estimated: the height, about 22 m above the terrace, from the proportions
in one photograph and from the shadow, which also gives the lantern about 3 m; the terrace 1.2 m; the depth of the
recesses. OpenStreetMap's "10 levels" is wrong. The west side is drawn like the east one and the north side plain:
neither was seen.
`along` runs east (94 degrees), `out` south, towards the square.
"""


def draw(h):
    s = h.site(94, 42.877723, 74.603828)
    part, box = h.part, s.box
    g, top = 1.2, 23.2
    x, y = 26.8, 27.3
    p = [part(box(-32, 33.5, -40, 43), 0, g),
         part(box(-x + 3.5, x - 3.5, -y, y - 6), g, 18.5),            # the body, with the glass walls on its faces
         part(box(-x, x, -y, y - 2.2), 18.5, top),
         part(box(-x, x, y - 2.2, y), 19.4, top)]
    for m in (-1, 1):
        def side(a0, a1, o0, o1, z0, z1):
            p.append(part(box(min(m * a0, m * a1), max(m * a0, m * a1), o0, o1), z0, z1))
        side(21.5, x, y - 6, y, g, 18.5)           # the south front's outer frame
        side(21.5, x, y - 2.2, y, 18.5, 19.4)
        side(14.5, 21.5, y - 6, y - 2.2, g, 18.5)                     # and the frame set back inside it
        side(x - 3.5, x, -y, -19, g, 18.5)                            # the piers of the east and west sides
        side(x - 3.5, x, 17, y - 6, g, 18.5)
    p.append(part(box(-14.5, 14.5, y - 6, y - 2.2), 15.6, 18.5))
    p.append(part(box(-3.6, 3.6, y - 6, y - 3.4), g, g + 5.4))        # the entrance
    for i in range(3):                                               # steps up to the terrace
        p.append(part(box(-14, 16, 43 + 0.7 * i, 43.7 + 0.7 * i), 0, 0.9 - 0.3 * i))
    # The roof: the lantern and the four stair heads.
    p.append(part(box(-9.5, 9.5, -12.2, 12.8), top, top + 3.0))
    p.append(part(box(-0.5, 3.6, -3.5, 5.5), top + 3.0, top + 4.2))
    for a, o in ((-20.5, -23.5), (17.6, -23.5), (-24, 18.4), (20.6, 18.4)):
        p.append(part(box(a, a + 2.3, o, o + 3.2), top, top + 1.4))
    mark = ['...#####...',
            '###########',
            '###########',
            '##.......##',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#####.##',
            '###########']
    return {'o': [box(-x, x, -y, y)], 'p': p, 'v': 325, 'g': mark}
