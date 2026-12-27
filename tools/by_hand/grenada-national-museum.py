"""Grenada National Museum, on the corner of Monckton and Young Streets, St. George's: the two-gabled building with the museum's door.

Its foundation is of the mid 1700s; from about 1850 to 1880 it was made over as the Home Hotel (museum.gd). Measured: the plan, from
OpenStreetMap, whose outline (14 x 20 m) also takes in the brick house with the iron balcony next to it on Monckton Street; the line between
them follows the change of roof in Esri World Imagery and the photographs. From photographs (museum.gd, 1902 and 2021; GPSmyCity): the
twin gables with their shoulders on Monckton Street, one long wall on Young Street. Estimated: heights, from people at the
door: eaves 7 m, gables 10 m. The ground rises about a metre up Young Street; it is drawn level. Left out: the brick house and the
other buildings of the block, whose use by the museum was not established. The back has not been seen.
`along` runs down Monckton Street from the corner (bearing 200), `out` runs up Young Street.
"""


def draw(h):
    s = h.site(200.5, 12.050606, -61.752621)
    b = s.box
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    L, D = 10.3, 13.7
    add(b(-.06, L, -.06, D), 0, 1.2)                                # dark plinth
    add(b(0, L, 0, D), 1.2, 6.9)
    for a0, a1, top in ((0, 5.3, 9.9), (5.3, L, 9.6)):              # a roof and a gable wall for each half
        m, w = (a0 + a1) / 2, (a1 - a0) / 2
        add(b(a0, a1, .3, D), 6.9, top - .4, top - 7.3, 'gabled')
        for i in range(6):
            q = w * (1 - i / 6) - .12
            add(b(m - q, m + q, -.05, .35), 6.9 + (top - 6.9) * i / 6, 6.9 + (top - 6.9) * (i + 1) / 6)
        add(b(m - 1.25, m + 1.25, -.14, 0), 7.25, 7.4)              # sill of the three small lights
    add(b(-.25, .45, -.2, .4), 6.7, 7.2)                            # shoulder at the corner
    add(b(-.2, 0, .3, D), 6.7, 6.9)                                 # eaves on Young Street
    add(b(2.9, 4.6, -.12, 0), 3.0, 3.7)                             # the museum's sign over the door
    for i in range(4):                                              # sun hoods over the first windows on Young Street
        o = 1.5 + i * 2.3
        add(b(-.6, 0, o - .55, o + .55), 5.5, 6.2)
    mark = ['...#...#...',
            '..###.###..',
            '.####.####.',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    return {'o': [s.box(0, L, 0, D)], 'p': p, 'v': 242, 'g': mark}
