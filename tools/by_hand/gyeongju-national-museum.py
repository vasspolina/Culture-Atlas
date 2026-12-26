"""Gyeongju National Museum (the Silla History Gallery by Lee Hee-tae, 1975; the Silla Art Gallery, 2002).

A walled precinct of separate halls. The Silla History Gallery, the one it is known by: a square two-storey hall inside a
colonnade of ten columns a side, under one wide pyramid roof that curves in to a finial like a pagoda's. To its south-east
the taller stone-clad Silla Art Gallery, a pyramid roof over the main block, a plain white box in front and a long wing
behind; then the special exhibition hall, the long low Wolji Gallery, the bell's pavilion and three smaller tiled houses.
Sources: OpenStreetMap's footprints, the Esri aerial for the roofs, and photographs of each hall (Wikimedia Commons,
category "External views of the Gyeongju National Museum"). Measured: every plan position and the ten columns. No height
is published; all are estimated from the photographs against people, doors and the 64 m side of the History Gallery: its
eave 11 m, roof 18.5 m, finial 25 m; the Art Gallery's eave 12 m and roof 20 m. The heights of the western house, the pond
pavilion and the cafeteria are the least certain. Left out: the museum's store 250 m to the south, the gate, the pagodas.
`along` runs east, `out` south, from 35.829, 129.2283.
"""


def draw(h):
    s = h.site(87.5, 35.829, 129.2283)
    part = h.part
    p = []

    def house(a0, a1, o0, o1, eave, top, shape='hipped', inset=2.5, base=0.0):
        """A tiled hall: walls set in under a roof that spreads past them."""
        if base:
            p.append(part(s.box(a0, a1, o0, o1), 0, base))
        p.append(part(s.box(a0 + inset, a1 - inset, o0 + inset, o1 - inset), base, eave))
        p.append(part(s.box(a0, a1, o0, o1), eave, top, top - eave - 0.6, shape))

    # Silla History Gallery: the walls well inside, the balcony at the upper floor, the columns, the deep eave, the roof.
    a, o = -34.4, -50.0
    p.append(part(s.box(a - 24, a + 24, o - 24, o + 24), 0, 9.6))
    p.append(part(s.box(a - 27.4, a + 27.4, o - 27.4, o + 27.4), 3.6, 4.8))
    for k in range(10):
        x = -26.1 + 5.8 * k
        for c in ((x, 26.1), (x, -26.1)) + (((26.1, x), (-26.1, x)) if 0 < k < 9 else ()):
            p.append(part(s.circle(a + c[0], o + c[1], 0.8, 8), 0, 9.6))
    p.append(part(s.box(a - 30, a + 30, o - 30, o + 30), 9.6, 10.4))
    p.append(part(s.box(a - 32, a + 32, o - 32, o + 32), 10.4, 16.8, 5.2, 'pyramidal'))
    p.append(part(s.box(a - 17, a + 17, o - 17, o + 17), 13.0, 18.5, 4.8, 'pyramidal'))
    p.append(part(s.circle(a, o, 1.3, 10), 17.5, 20.5))
    p.append(part(s.circle(a, o, 0.7, 8), 20.5, 25.0, 4.0, 'cone'))
    p.append(part(s.box(a - 3, a + 3, o + 26, o + 31), 0, 3.0))          # the stair in the middle of the south front
    p.append(part(s.box(a - 3, a + 3, o + 31, o + 35), 0, 1.5))
    # Silla Art Gallery: the main block, the white box to the south, the wing along the east.
    p.append(part(s.box(8, 45, -4, 39), 0, 12.0))
    p.append(part(s.box(5, 47.5, -7, 42.4), 12.0, 18.0, 5.2, 'pyramidal'))
    p.append(part(s.box(15, 37.5, 5, 30.5), 14.6, 20.0, 4.8, 'pyramidal'))
    p.append(part(s.circle(26.2, 17.7, 0.9, 8), 19.0, 21.5))
    p.append(part(s.box(15.8, 44.1, 39, 53), 0, 11.5))
    p.append(part(s.box(47.5, 65, -10, 62), 0, 10.0))
    p.append(part(s.box(45.6, 67, -12, 64), 10.0, 14.5, 4.0, 'hipped'))
    # The special exhibition hall on its terrace, the Wolji Gallery, and the western house.
    house(21, 50.7, -67, -23.5, 7.5, 12.5, inset=4, base=2.0)
    p.append(part(s.box(15.5, 21, -49, -42), 0, 1.4))
    house(-106.8, -86, -22.8, 33.2, 5.2, 9.0, inset=3)
    house(-137.8, -118.5, -51, -18.8, 5.0, 8.5)
    # The bell of King Seongdeok under its open roof: four corner posts and the bell.
    for x in (-91.5, -81.5):
        for y in (-106.3, -97.0):
            p.append(part(s.circle(x, y, 0.6, 8), 0, 5.0))
    p.append(part(s.circle(-86.5, -101.7, 1.3, 12), 0.6, 4.0))
    p.append(part(s.box(-94, -79, -108.8, -94.7), 5.0, 9.5, 4.0, 'pyramidal'))
    # The pavilion on the pond, and the cafeteria.
    house(-126, -103, 35.8, 47, 4.2, 7.5, inset=1.8)
    house(-90.5, -70.9, 93, 110.1, 4.0, 6.8, inset=1.5)
    # The History Gallery from the south: the finial, the wide curved roof, the colonnade with its balcony.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.']
    return {'o': [s.box(a - 32, a + 32, o - 32, o + 32)], 'p': p, 'v': 357, 'g': mark}
