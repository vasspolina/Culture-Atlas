"""Museo Nacional de las Culturas del Mundo, Moneda 13, Mexico City: the old Casa de Moneda (the mint), at the north-east
corner of the Palacio Nacional block: two tall storeys of dark stone round a garden court, a scrolled gable over the door.

The outline is OpenStreetMap's (its relation of that name). The ranges, the garden court, the small south court and the two
white skylit galleries are read off Esri's aerial picture, which lies up to 3 m from that outline, so places are good
to about 3 m. The front comes from one frontal photograph (programadestinosmexico.com): portal, three rows of windows, an
undulating parapet with a peak between bays. The portal is set on the axis of the court's fountain, where the aerial
shows a pale stretch of parapet. No height is published: cornice (14.6 m) and gable (19.4 m) are scaled from the door in
that photograph, good to about 2 m; roofs behind, and the number of bays away from the portal, are estimates.

`along` runs east with the front on Calle Moneda, `out` south into the block.
"""


def draw(h):
    s = h.site(96.8, 19.4333657, -99.1305999)
    p = []

    def b(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The north range on Calle Moneda and the east range on Correo Mayor.
    b(0, 64.4, 0.6, 9, 13.8)
    b(0, 40, 9, 15, 13.8)
    b(22, 33, 9, 15, 14.8, 13.8)
    b(55, 64, 9, 57.5, 13.8)
    b(63.3, 63.9, 9, 84.5, 14.6, 12.4)
    # The two skylit galleries.
    b(40, 55, 9, 57.5, 13.8)
    for a0, a1 in ((41, 46.2), (47.2, 54.4)):
        p.append(h.part(s.box(a0, a1, 13, 47), 13.8, 15.8, 1.0, 'gabled'))
    b(43, 50.5, 47, 57, 14.8, 13.8)
    # Round the garden court.
    b(-3, 40, 15, 22, 13)
    b(-12.9, 2.6, 20, 57.5, 13)
    b(-7, 0, 6.7, 20, 13)
    b(-12.9, -7, 13.5, 20, 13)
    b(2.6, 40, 45.6, 53, 13)
    b(36.2, 40, 22, 45.6, 13)
    # The southern part, round its small court.
    b(-12.9, 63.3, 57.5, 64.6, 12.4)
    b(25, 34.8, 64.6, 84.7, 12.4)
    b(47, 63.3, 64.6, 84.7, 12.4)
    b(34.8, 47, 64.6, 66.6, 12.4)
    b(34.8, 47, 79, 84.7, 12.4)
    b(51.5, 54.3, 58, 84.5, 13.2, 12.4)
    # The front: wall, belt, cornice, and the parapet that rises to a peak between the bays.
    b(0, 64.4, 0, 0.6, 14.6)
    b(0, 64.4, -0.25, 0, 8.7, 8.2)
    b(0, 64.4, -0.45, 0, 14.6, 14.0)
    axis = 21.2
    bays = [axis + d for d in (-17.4, -11.7, -6, 6, 11.7, 17.4, 23.1, 28.8, 34.5, 40.2)]
    for a in bays:
        b(a - 1.1, a + 1.1, -0.25, 0, 12.9, 4.4)
        b(a - 1.3, a + 1.3, -0.6, 0, 9.5, 8.7)
    for a in [axis + d for d in (-20.2, -14.5, -8.8, 8.8, 14.5, 20.2, 25.9, 31.6, 37.3, 42.6)]:
        b(a - 1.6, a + 1.6 if a < 63 else 64.4, -0.1, 0.5, 15.2, 14.6)
        b(a - 0.5, a + 0.5, -0.1, 0.5, 16.2, 15.2)
    # The portal in three bays and its scrolled gable.
    b(axis - 4.4, axis - 2.1, -0.9, 0, 15.2)
    b(axis + 2.1, axis + 4.4, -0.9, 0, 15.2)
    b(axis - 2.1, axis + 2.1, -0.9, 0, 15.2, 6.4)
    b(axis - 2.3, axis + 2.3, -1.6, -0.9, 9.6, 8.7)
    for w, z0, z1 in ((4.7, 15.2, 15.8), (3.4, 15.8, 16.6), (2.4, 16.6, 17.5), (1.8, 17.5, 18.8), (2.2, 18.8, 19.1), (1.2, 19.1, 19.4)):
        b(axis - w, axis + w, -0.9, 0.5, z1, z0)
    o = [s.ring([(0, 0), (64.6, 0), (63.4, 84.7), (25, 84.7), (25, 64.6), (-13.1, 64.6), (-13.1, 13.5), (-7, 13.5), (-7, 6.7), (0, 6.7)])]
    # Its mark: the gable, the wavy parapet, the windows either side of the great door.
    mark = ['.....#.....',
            '....###....',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the north-east, from the corner of Moneda and Correo Mayor.
    return {'o': o, 'p': p, 'v': 200, 'g': mark}
