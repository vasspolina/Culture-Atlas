"""Cook Islands National Museum, Avarua: the northern of the two long halls of the national culture centre (opened 1992).

OpenStreetMap maps neither hall; its museum point stands on the northern one and its library point on the southern, and a
Commons photograph shows the museum's name on the east end, with the red-roofed house that stands north of it. The plan
is read off Esri's aerial picture, good to about half a metre: a roof 53 by 12.9 m whose ridge runs out past the eaves at
both ends. No height is published: the ridge (9.8 m) and eaves (4 m) are scaled from a photograph of the matching library
taken nearly square to its end, good to about 0.7 m. The depth of the porch, the columns' spacing and the west end, which
no photograph shows, are estimates. The covered ways that join the hall to the rest of the centre are left out.

`along` runs with the hall, to the east; `out` runs to the south.
"""


def draw(h):
    s = h.site(79.9, -21.2067895, -159.7697626)
    C, H = 3.05, 6.45          # the ridge line, and half the roof's width
    W, E = -27.0, 26.3         # the eaves' two ends
    p = []

    def end(d, x):             # the roof's end `d` from the ridge: it leans out towards the ridge
        return x + (1.9 if x > 0 else -1.4) * (1 - d / H)

    # The roof, one steep sweep each side to a rounded ridge: (distance from the ridge, height).
    line = [(6.45, 4.0), (5.2, 5.24), (3.95, 6.48), (2.7, 7.72), (1.45, 8.96), (0.7, 9.6), (0.0, 9.8)]
    for side, down in ((1, 169.9), (-1, 349.9)):
        for (d0, z0), (d1, z1) in zip(line, line[1:]):
            ring = s.ring([(end(d0, W), C + side * d0), (end(d0, E), C + side * d0), (end(d1, E), C + side * d1), (end(d1, W), C + side * d1)])
            p.append([[ring], round(z0 - 0.35, 2), z1, round(z1 - z0, 2), 'skillion', down, 0])
    # The hall under it: walls set back from the eaves, the ends rising into the gable.
    a0, a1 = -24.0, 21.0
    for d, z in ((5.2, 4.8), (3.95, 6.1), (2.7, 7.3), (1.45, 8.5)):
        p.append(h.part(s.box(a0, a1, C - d, C + d), 0, z))
    # The columns along both sides and at the two ends.
    for k in range(13):
        a = -25.0 + k * 50.0 / 12
        for o in (C - 5.95, C + 5.95):
            p.append(h.part(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 0, 4.1))
    # The tie beam across the open gable, and the low entrance under it.
    p.append(h.part(s.box(25.0, 25.3, C - 4.4, C + 4.4), 5.7, 6.0))
    p.append(h.part(s.box(a1, 22.8, C - 2.6, C + 2.6), 0, 3.0))
    p.append(h.part(s.box(a1, 23.6, C - 3.0, C + 3.0), 3.0, 3.3))
    for o in (C - 2.7, C + 2.7):
        p.append(h.part(s.box(23.1, 23.5, o - 0.2, o + 0.2), 0, 3.0))
    o = [s.ring([(W, C - H), (E, C - H), (E + 1.9, C), (E, C + H), (W, C + H), (W - 1.4, C)])]
    # Its mark: the steep round-topped gable on its columns.
    mark = ['....###....',
            '...#####...',
            '..##...##..',
            '..#..#..#..',
            '.##.###.##.',
            '##..###..##',
            '#.#.....#.#',
            '..#.###.#..',
            '..#.###.#..']
    # Seen from the turning circle at its east end.
    return {'o': o, 'p': p, 'v': 285, 'g': mark}
