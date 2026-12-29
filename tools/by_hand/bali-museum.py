"""Bali Museum, Denpasar: walled courts, split gate, great gate, drum tower and pavilions of a Balinese palace and temple.

From the street a split gate leads to the outer court, and a tall brick and stone gate, narrowing upward in tiers, to the
inner one. There three thatched pavilions stand in a row on plinths, with verandas on posts; the southern one has a
second, smaller roof above the first. A stone drum tower with an open top stands in the court to the south, and beyond it
lie the two-storey galleries and offices with hipped roofs.
Built by the local master builders I Gusti Gede Ketut Kandel and I Gusti Ketut Rai with the German architect Curt Grundler
(also written Gundler); opened as a museum on 8 December 1932 (Detik).

Measured: the plan, from OpenStreetMap (ways 311676978, 311676982 to 311676984, 448646486, 1502278471) and Esri's aerial view.
Estimated: all heights, from doors, railings and people in the photographs: great gate 9.5 m, drum tower 12 m, court walls
2.6 m, thatched roofs 9 to 11 m, two-storey wings 11 m. The place of the stone gate beside the drum tower is read from a
photograph taken along the court.
Seen: the great gate from the front and at an angle, the drum tower from three sides, two of the pavilions, the courts from
above and along (one picture of 1932), an aerial view. The two-storey wings are seen only from afar.

`along` runs north with the courts, `out` runs east; the street is to the west.
"""


def draw(h):
    s = h.site(5.6, -8.6575, 115.21875)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape='hipped'):
        p.append([[ring], base, top, rise, shape, None, 0])

    # Court walls.
    def wall(a0, a1, o0, o1):
        p.append(part(box(a0, a1, o0, o1), 0, 2.6))
    for a0, a1 in ((-16, 26.6), (33.4, 60.5)):
        wall(a0, a1, -28.3, -27.7)
    for a0, a1 in ((-2, 26.8), (33.2, 60.5)):
        wall(a0, a1, -14.8, -14.2)
    for a, o1 in ((60.5, 17.6), (44.6, 17), (-2, 1)):
        wall(a - .3, a + .3, -28, o1)
    wall(14.3, 14.9, -28, -22.6)
    wall(14.3, 14.9, -18.4, 17)
    wall(-1, 60.5, 17, 17.6)

    def tiers(a, o, steps):
        """A gate or tower narrowing upward: (half-size along, half-size out, base, top)."""
        for ha, ho, z0, z1 in steps:
            p.append(part(box(a - ha, a + ha, o - ho, o + ho), z0, z1))
    # The great gate, with its door.
    for q in (-1, 1):
        p.append(part(box(*sorted((30 + q * .6, 30 + q * 2.1)), -16, -13), 0, 4.6))
        p.append(part(box(*sorted((30 + q * 2.1, 30 + q * 3.4)), -15.6, -13.4), 0, 3.6))
    p.append(part(box(29.4, 30.6, -16.6, -12.4), 0, .9))
    tiers(30, -14.5, [(2.6, 1.6, 4.1, 5.4), (2, 1.3, 5.4, 6.5), (1.4, 1, 6.5, 7.6), (.9, .7, 7.6, 8.6), (.35, .35, 8.6, 9.8)])
    # The split gate on the street: two halves with straight inner faces.
    for q in (-1, 1):
        for w, z0, z1 in ((2.6, 0, 3.4), (2, 3.4, 5), (1.4, 5, 6.5), (.8, 6.5, 8)):
            p.append(part(box(*sorted((30 + q * .9, 30 + q * (.9 + w))), -29, -27), z0, z1))
    # The stone gate between the outer courts.
    for q in (-1, 1):
        p.append(part(box(13.6, 15.6, *sorted((-20.5 + q * .6, -20.5 + q * 2.1))), 0, 3.6))
    tiers(14.6, -20.5, [(1, 2.1, 3.3, 4.4), (.8, 1.5, 4.4, 5.4), (.6, .9, 5.4, 6.4)])

    # The drum tower: stone tiers, an open room with four posts, a thatched roof.
    ta, to = 4, -19
    tiers(ta, to, [(2.7, 2.7, 0, 2.8), (2.2, 2.2, 2.8, 5), (1.8, 1.8, 5, 7.2), (1.6, 1.6, 7.2, 7.9)])
    for i in (-1, 1):
        for j in (-1, 1):
            tiers(ta + i * 1.35, to + j * 1.35, [(.12, .12, 7.9, 10)])
    roof(box(ta - 2.7, ta + 2.7, to - 2.7, to + 2.7), 10, 12.2, 2.1, 'pyramidal')

    # The thatched pavilions: plinth, closed room, posts, roof.
    def pavilion(a0, a1, o0, o1, eave, top, rise):
        p.append(part(box(a0 + .8, a1 - .8, o0 + .8, o1 - .8), 0, 1.3))
        p.append(part(box(a0 + 3.6, a1 - 3.6, o0 + 3.6, o1 - 3.6), 1.3, eave + .4))
        n = round((a1 - a0) / 5)
        for i in range(n + 1):
            a = a0 + 1.3 + (a1 - a0 - 2.6) * i / n
            p.append(part(box(a - .15, a + .15, o0 + 1.2, o0 + 1.5), 1.3, eave + .3))
        roof(box(a0, a1, o0, o1), eave, top, rise)
    pavilion(16.8, 43.5, -.5, 16.4, 4.6, 11.4, 6.5)
    pavilion(45.6, 59, -1.8, 14.5, 4.4, 10, 5.3)
    pavilion(-.4, 13.6, 1.8, 15.2, 4.3, 7.4, 2.9)
    p.append(part(box(3.4, 9.8, 5.4, 11.6), 6, 7.6))
    roof(box(2.4, 10.8, 4.4, 12.6), 7.6, 10.2, 2.4)

    # The two-storey wings to the south.
    for a0, a1, o0, o1, eave, top in ((-30.8, -1.2, 4.6, 16.6, 7, 11), (-57, -38, 4.8, 16, 7, 10.8), (-38, -30.8, 5.2, 16, 6.6, 8.8),
                                      (-70, -37.2, -25, -10.6, 7, 11), (-70, -56.8, -10.6, 14.6, 7, 11)):
        p.append(part(box(a0 + .9, a1 - (.9 if a1 != -38 else 0), o0 + .9, o1 - .9), 0, eave))
        roof(box(a0, a1, o0, o1), eave, top, top - eave - .3)
    # The open hall and the small office by the street.
    p.append(part(box(-30, -18.8, -20.6, 1), 0, .5))
    for a in (-29.2, -19.6):
        for o in (-19.8, -13, -6.6, .2):
            p.append(part(box(a - .2, a + .2, o - .2, o + .2), .5, 4))
    roof(box(-30.6, -18.2, -21.2, 1.6), 4, 7.6, 3.4)
    p.append(part(box(-16.6, -6.2, -25.2, -19.6), 0, 3.2))
    roof(box(-17.2, -5.6, -25.8, -19), 3.2, 5.6, 2.2)

    outline = [box(-1, 60.8, -28.3, 17.6), box(-30.6, -1, -28.3, 16.6), box(-70, -30.6, -25, 16)]
    # The great gate: tiers that narrow to a point over a tall door.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '....###....',
            '..#######..',
            '...#####...',
            '.#########.',
            '..###.###..',
            '..###.###..',
            '#####.#####',
            '#####.#####']
    return {'o': outline, 'p': p, 'v': 115, 'g': mark}
