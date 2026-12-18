"""Galleria degli Uffizi, Florence (Giorgio Vasari, 1560 to 1574; finished by Buontalenti and Parigi, 1581).

OpenStreetMap outlines the whole block well (the two wings, the short range on the Arno, the rooms behind, the
Tribuna's octagon and its lantern, the Vasari Corridor) but stands all of it at one height, 12.8 m, with no open
ground floor, so it read as a slab with a slot in it. Here the positions are taken from that outline and the heights
and the massing from two photographs (Wikimedia Commons, "Torre di arnolfo, veduta uffizi 21.JPG", the roofs seen from
the tower of Palazzo Vecchio, and "Galleria degli Uffizi.jpg", the court seen from the Signoria end): two long wings
under low tiled roofs, an open colonnade at their feet, a slightly lower range with a terrace closing the court at
the river, open at the ground through the Serlian arch; the Tribuna's tiled octagon and lantern above the east
wing's roofs; the corridor leaving the west end of the river range on arches along the Arno.

Nothing here is a published figure. The plan sizes are OpenStreetMap's (court 142 m long and 14 m wide between the
walls); every height is an estimate from the photographs, by storeys and by the people in the court: eaves 25 m,
ridges 27 m, the river range 23 m, the colonnade 8 m, the Tribuna 32 m and its lantern 35 m, the corridor 6 to 11 m.

`along` runs up the court from the Arno to Piazza della Signoria (bearing 18); `out` runs east. The court lies between
out = -13.9 and out = 0, from along = 0 to 142; the river range from along = -11.9 to 0.
"""


def draw(h):
    s = h.site(18.2, 43.767846, 11.255373)
    part = h.part
    eave, ridge, loggia = 25.0, 27.0, 8.0
    p = []
    # The east wing: the gallery bar on the court, carried over the colonnade, and the deeper rooms behind it.
    p.append(part(s.box(0, 142, 0, 14), loggia, ridge, ridge - eave, 'hipped'))
    p.append(part(s.box(0, 142, 5, 14), 0, loggia))
    p.append(part(s.box(0, 128, 14, 33), 0, 26.0, 2.5, 'hipped'))
    p.append(part(s.box(128, 142, 14, 28), 0, 22.0))
    # The west wing the same; its colonnade stops short of the Signoria end, where the ground floor is walled.
    p.append(part(s.box(0, 140, -25, -13.9), loggia, ridge, ridge - eave, 'hipped'))
    p.append(part(s.box(0, 140, -25, -18.9), 0, loggia))
    p.append(part(s.box(105, 140, -18.9, -13.9), 0, loggia))
    p.append(part(s.box(21, 95, -34.3, -25), 0, 26.0, 2.5, 'hipped'))
    p.append(part(s.box(21, 56, -46.4, -34.3), 0, 22.0))
    # The end towards the Loggia dei Lanzi, with its terrace, and the block on the Arno west of the river range.
    p.append(part(s.ring([(101.8, -25), (111.3, -41.1), (122.3, -38.1), (124.7, -37.9), (122.1, -25)]), 0, 21.0))
    p.append(part(s.ring([(-3.9, -26.8), (21, -27), (21.2, -46.6), (24.8, -59.6), (3.3, -63.7), (1.4, -49.5)]), 0, 20.0))
    # The colonnade's piers, one to each bay of three openings.
    for i in range(13):
        a = 5 + i * 10.4
        p.append(part(s.box(a - 1, a + 1, 0, 2), 0, loggia))
        if a < 104:
            p.append(part(s.box(a - 1, a + 1, -13.9, -11.9), 0, loggia))
    # The river range: solid either side of the court, open across it at the ground (the Serlian arch) on two piers.
    top = 23.0
    p.append(part(s.box(-11.9, 0, -26.9, -13.9), 0, top))
    p.append(part(s.box(-11.9, 0, 0, 26.1), 0, top))
    p.append(part(s.box(-11.9, 0, -13.9, 0), 10.0, top))
    for o in (-9.9, -4.0):
        p.append(part(s.box(-11.9, -9.9, o - 0.8, o + 0.8), 0, 10.0))
        p.append(part(s.box(-2, 0, o - 0.8, o + 0.8), 0, 10.0))
    # The Tribuna: the octagon and the lantern as mapped, standing out of the east wing's roofs.
    mapped = h.mapped['p']
    p.append([mapped[1][0], 0, 32.0, 5.0, 'pyramidal', None, 0])
    p.append([mapped[2][0], 32.0, 35.0, 1.5, 'dome', None, 0])
    # The Vasari Corridor: out of the west end of the river range, then on arches along the Arno towards the Ponte
    # Vecchio; and its short bridge at the other end, across Via della Ninna to Palazzo Vecchio.
    p.append(part(s.ring([(-9, -27), (-4, -27), (-0.4, -64.6), (-6, -59.7)]), 6.0, 11.0))
    p.append(part(s.ring([(-6, -59.7), (-0.4, -64.6), (6, -98), (16.9, -162.4), (10.5, -163.2)]), 6.0, 11.0))
    for i in range(7):
        t = i / 6
        a, o = -2.5 + t * 16.0, -64 - t * 97.5
        p.append(part(s.box(a - 1.5, a + 1.5, o - 1.5, o + 1.5), 0, 6.0))
    p.append(part(s.box(140, 149, 21.5, 29), 12.0, 18.0))
    # Its mark: the river range between the two wings, with the arch and its two side openings.
    mark = ['##.......##',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '###.....###',
            '#.#.....#.#',
            '#.#.....#.#']
    # Seen from Piazza della Signoria, down the court to the arch and the Arno.
    return {'o': h.mapped['o'], 'p': p, 'v': 198, 'g': mark}
