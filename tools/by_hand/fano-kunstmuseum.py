"""Fanø Kunstmuseum, Sønderho: Kromann's merchant house with its white shop gable on the lane, and the extension behind it.

The old house was built in 1868 (museum's text at aeldresagen.dk; lex.dk says 1886); the new building was opened in 2013
(Fanø Posten, 13 Feb 2021). Measured: the plans of both houses, OpenStreetMap; the flat link between them is placed from Esri's
aerial, moved 3 m to fit the mapped outlines. Read off a square-on photograph (min-danmark.dk) against the mapped width of the
gable, 11.2 m: eaves 4.0 m, ridge 8.6 m, corner piers and the coping on the gable. Estimated: the extension (eaves 2.7 m, ridge
6.6 m) and the link (2.6 m). Chimneys and the flagpole are left out.
`along` runs from the shop gable to the back, east by south (bearing 98.7), `out` south.
"""


def draw(h):
    s = h.site(98.7, 55.34908333, 8.47111111)
    a0, a1, o0, o1 = -13.5, 7.7, -4.9, 6.3
    m = (o0 + o1) / 2
    p = [h.part(s.box(a0 + .3, a1 - .3, o0, o1), 0, 8.5, 4.5, 'gabled')]

    def plane(b0, b1, q0, q1, base, top, drop, down):
        q = h.part(s.box(b0, b1, q0, q1), base, top, drop, 'skillion')
        q[5] = down
        p.append(q)
    # The two gable walls stand a little over the roof and end in square piers.
    for b0, b1 in ((a0, a0 + .4), (a1 - .4, a1)):
        plane(b0, b1, o0 + 1.1, m, 0, 8.8, 4.3, 8.7)
        plane(b0, b1, m, o1 - 1.1, 0, 8.8, 4.3, 188.7)
        for q0, q1 in ((o0 - .1, o0 + 1.1), (o1 - 1.1, o1 + .1)):
            p.append(h.part(s.box(b0, b1, q0, q1), 0, 4.3))
    # The extension to the north and the flat link to it.
    p.append(h.part(s.box(-11.1, 4.8, -20.7, -12.7), 0, 6.6, 3.9, 'gabled'))
    p.append(h.part(s.box(-3.6, 4.4, -12.7, -4.9), 0, 2.6))
    o = [(a0, o0), (-3.6, o0), (-3.6, -12.7), (-11.1, -12.7), (-11.1, -20.7), (4.8, -20.7), (4.8, -12.7), (4.4, -12.7), (4.4, o0), (a1, o0), (a1, o1), (a0, o1)]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##.#.##..',
            '.###.#.###.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # From the west-south-west: the shop gable, and the long side with the sun on it.
    return {'o': [s.ring(o)], 'p': p, 'v': 65, 'g': mark}
