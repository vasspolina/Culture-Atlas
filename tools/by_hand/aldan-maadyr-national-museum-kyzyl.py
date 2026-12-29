"""National Museum of Tuva named after the Aldan-Maadyr, Kyzyl, in its own new building since 2008: a white, almost square
block on a grassed mound, with cut corners, a taller block jutting over the entrance in the middle of each side, and in the
centre a gilded roof in two tiers that curve up to a point like a tent.

Plan: OpenStreetMap's outline (47 x 45 m). The mound, the steps and the roof tiers are read on an Esri satellite picture.
No height is published. The terrace (3.2 m), the corner blocks (15.7), the entrance blocks (18.3) and the tiers (eaves 19.6
and 23.3, point 29.1) are scaled on two photographs, from the south and from the north-west, against the 12.3 m width of an
entrance block; the point may be 2 m out. The west and east entrances are drawn like the two photographed ones. The front
with the deer emblem looks south.
`along` runs 80.8 degrees, east; `out` runs 170.8 degrees, south, both from the middle of the building.
"""


def draw(h):
    s = h.site(80.8, 51.719005, 94.42936)
    p = []

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    def eight(r, c):     # a square with cut corners
        return s.ring([(-r, -r + c), (-r + c, -r), (r - c, -r), (r, -r + c), (r, r - c), (r - c, r), (-r + c, r), (-r, r - c)])

    def sq(r):
        return s.box(-r, r, -r, r)

    # The mound, and a flight of steps to each side; the one on the east is long and shallow.
    for r, base, top in ((35, 0, 1.1), (31.5, 1.1, 2.2), (28, 2.2, 3.2)):
        add(eight(r, 10), base, top)
    for f, reach in ((lambda a, o: (a, o), 38), (lambda a, o: (a, -o), 40), (lambda a, o: (-o, a), 35.5), (lambda a, o: (o, a), 51)):
        def box(a0, a1, o0, o1, base, top):
            add(s.ring([f(a0, o0), f(a1, o0), f(a1, o1), f(a0, o1)]), base, top)

        d = (reach - 27) / 4
        for i in range(4):
            box(-5, 5, 27, reach - d * i, .8 * i, .8 * (i + 1))
        for q in (-1, 1):
            box(*sorted((q * 5, q * 8)), 27, reach - d, 0, 3.4)
    # The block with its cut corners, set back beside the entrances.
    core = [(-14.5, -19.1), (-6.8, -19.1), (-6.8, -16), (6.8, -16), (6.8, -19), (16.2, -19), (21, -14.1), (21, -6.4), (18, -6.4),
            (18, 6.4), (20.9, 6.4), (20.7, 15.5), (15.5, 20.4), (6.8, 20.4), (6.8, 17), (-6.8, 17), (-6.8, 20.5), (-14.9, 20.5),
            (-20.1, 15.4), (-20, 6.4), (-17, 6.4), (-17, -6.4), (-20, -6.4), (-20, -14)]
    add(s.ring(core), 3.2, 15.7)
    # The four entrance blocks: a recessed doorway below, the blank upper part above it.
    for a0, a1, o0, o1, da, do in ((-6.2, 6.2, 13, 22.4, 0, 1), (-6.2, 6.2, -22.5, -13, 0, -1),
                                   (14, 23.4, -6, 5.9, 1, 0), (-23.5, -14, -5.9, 6, -1, 0)):
        add(s.box(a0 + (2.5 if da < 0 else 0), a1 - (2.5 if da > 0 else 0),
                  o0 + (2.5 if do < 0 else 0), o1 - (2.5 if do > 0 else 0)), 3.2, 5.9)
        add(s.box(a0, a1, o0, o1), 5.9, 18.3)
    # The gilded roof: each curved tier is pyramids inside one another.
    add(sq(8.7), 15.7, 19.4)
    add(sq(9.5), 19.4, 23.8, 4.2, 'pyramidal')
    add(sq(7.6), 19.6, 27, 7.4, 'pyramidal')
    add(sq(5.2), 19.6, 23.2)
    for r, top in ((5.8, 26.3), (4, 27.7), (2.2, 29.1)):
        add(sq(r), 23.1, top, top - 23.3, 'pyramidal')
    # The front from the south: pointed roof, the tall middle block, lower wings, the mound.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#...#...',
            '####.#.####',
            '#..#.#.#..#',
            '#..#...#..#',
            '#..#####..#',
            '####.#.####',
            '###########']
    o = [(-14.5, -19.1), (-6.2, -19.1), (-6.2, -22.5), (6.3, -22.5), (6.3, -19), (16.2, -18.9), (21.1, -14.1), (21, -6.1), (23.5, -6),
         (23.3, 5.8), (20.9, 5.7), (20.7, 15.5), (15.5, 20.3), (5.7, 20.4), (5.7, 22.3), (-6.4, 22.4), (-6.4, 20.5), (-14.9, 20.6),
         (-20.1, 15.4), (-20, 6), (-23.6, 6), (-23.5, -5.8), (-20, -5.9), (-19.9, -13.9)]
    return {'o': [s.ring(o)], 'p': p, 'v': 351, 'g': mark}
