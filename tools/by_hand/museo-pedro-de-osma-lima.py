"""Museo Pedro de Osma, Barranco, Lima: the Osma family's summer house of 1906, by Santiago Basurco (Google Arts & Culture), and
the second white pavilion at the far end of its garden, both of which the museum shows.

Plan: the Esri satellite view, moved about 2 m north because the roofs lean that way in it (the pavilion's roof against its own
terrace); so moved it agrees with OpenStreetMap's outline of the house. OpenStreetMap's block for the pavilion is too small. Photographs on
Flickr show the street front with its two domed corner pavilions, and both long sides of the garden pavilion with
their terraces and stairs. Heights are estimates scaled from the doors and the widths: attic 8.8 m, corner pavilions 9.6 m, domes 12.4 m,
garden pavilion 8.9 m. The garden side of the house, with its round bay, has been seen only from above.
`along` runs from the street into the garden (bearing 68), `out` to the right (south).
"""


def draw(h):
    s = h.site(68)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append([[ring], base, top, roof, shape, None, 0])

    b = s.box
    # The house: a plinth, the body, the entrance front between the two corner pavilions.
    add(b(-9.6, 10, -11.9, 12.5), 0, 8.0)
    add(b(-9.8, -7.4, -5.2, 5.8), 0, 8.8)
    for i in range(6):                                          # columns of the entrance front
        o = -4.5 + i * 1.92
        add(b(-10.15, -9.8, o - 0.22, o + 0.22), 1.3, 6.6)
    add(b(-10.2, -9.6, -5.2, 5.8), 6.6, 7.1)
    for i in range(4):                                          # steps to the door
        add(b(-13.0 + i * 0.7, -9.8, -2.1 + i * 0.12, 2.7 - i * 0.12), 0, 0.33 * (i + 1))
    for o0, o1 in ((-12.2, -5.2), (5.8, 12.8)):
        m = (o0 + o1) / 2
        add(b(-12.7, -5.6, o0, o1), 0, 1.2)
        add(b(-12.5, -5.8, o0 + 0.2, o1 - 0.2), 1.2, 7.2)
        add(b(-12.9, -5.4, o0 - 0.2, o1 + 0.2), 7.2, 7.7)       # cornice
        add(b(-12.5, -5.8, o0 + 0.2, o1 - 0.2), 7.7, 9.6)
        add(b(-12.75, -12.5, m - 1.9, m + 1.9), 7.7, 8.5)       # the curved pediment over the window
        add(b(-12.0, -6.3, o0 + 0.7, o1 - 0.7), 9.6, 12.4, 2.8, 'dome')
        add(b(-10.3, -8.0, m - 1.15, m + 1.15), 11.7, 12.7)
        add(b(-10.6, -7.7, m - 1.45, m + 1.45), 12.7, 13.1)     # the crest on the dome
        add(s.circle(-9.15, m, 0.3, 8), 13.1, 14.6, 1.5, 'cone')
    # The garden side: two short wings and the round bay between them.
    add(b(10, 14.6, -11.9, -7.6), 0, 8.0)
    add(b(10, 14.6, 8.4, 12.5), 0, 8.0)
    add(s.ring([(10, -3.7), (12.2, -3.7), (13.8, -2.6), (14.8, -0.9), (14.9, 0.6), (14.2, 2.4), (12.8, 3.8), (10, 4.4)]), 0, 7.2)

    # The pavilion at the end of the garden, in the same directions.
    t = h.site(68, -12.15448, -77.02217)
    c = t.box
    add(c(-0.4, 5.8, -11.8, 9.2), 0, 7.5)
    add(c(-0.7, 6.1, -12.0, 9.4), 7.5, 8.0)
    add(c(-0.4, 5.8, -11.8, 9.2), 8.0, 8.9)
    for o0, o1 in ((-11.8, -6.0), (3.4, 9.2)):
        m = (o0 + o1) / 2
        add(c(-1.1, 1.5, o0, o1), 0, 7.5)
        add(c(-1.4, 1.5, o0 - 0.2, o1 + 0.2), 7.5, 8.0)
        add(c(-1.1, 1.5, o0, o1), 8.0, 8.9)
        add(c(-1.1, -0.6, m - 1.6, m + 1.6), 8.9, 9.5)          # curved pediments
        add(c(-1.1, -0.6, m - 1.0, m + 1.0), 9.5, 9.9)
    # Its terraces: towards the garden two platforms with stairs falling to the middle, towards the paved court one long one.
    for d, o0 in ((1, -12.4), (-1, 9.8)):
        q = lambda a0, a1, x0, x1: c(a0, a1, *sorted((o0 + d * x0, o0 + d * x1)))
        add(q(-4.4, -1.1, 0, 6.2), 0, 2.2)
        add(q(-4.4, -4.1, 0, 6.2), 2.2, 3.0)
        for i in range(2):
            add(q(-4.4, -1.1, 6.2 + i * 1.5, 7.7 + i * 1.5), 0, 1.7 - i * 0.5)
    add(c(-5.4, -1.1, -3.4, 0.8), 0, 0.7)
    add(c(6.1, 9.8, -11.0, 8.4), 0, 2.2)
    add(c(9.5, 9.8, -11.0, 8.4), 2.2, 3.0)
    for i in range(2):
        add(c(6.1, 9.8, -11.9 - i * 0.9, -11.0 - i * 0.9), 0, 1.5 - i * 0.7)
        add(c(6.1, 9.8, 8.4 + i * 0.9, 9.3 + i * 0.9), 0, 1.5 - i * 0.7)
    outline = [s.ring([(-12.7, -12.2), (14.6, -11.9), (14.6, -7.6), (10, -7.6), (10, -3.7), (12.2, -3.7), (14.8, -0.9), (14.9, 0.6), (12.8, 3.8),
                       (10, 4.4), (10, 8.4), (14.6, 8.4), (14.6, 12.5), (-12.7, 12.8), (-12.7, 5.8), (-9.8, 5.8), (-9.8, -5.2), (-12.7, -5.2)]),
               c(-4.4, 9.8, -12.4, 9.8)]
    # Its mark: two domes with their crests, the low front with its door between them.
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '###########',
            '#.###.###.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 80, 'g': mark}
