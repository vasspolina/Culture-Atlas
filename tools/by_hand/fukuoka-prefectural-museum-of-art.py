"""Fukuoka Prefectural Museum of Art, Tenjin, Fukuoka (opened in 1964 as the prefecture's cultural hall, a museum since 1985).

A square, windowless box of dark tile lifted on a ring of columns over a glazed, set-back ground floor, with a slab tower
standing clear of its north-west corner. The opening dates are the prefecture's. The plan, the columns and the set-back are
OpenStreetMap's and agree with the GSI aerial. The city's model (PLATEAU, 2024) measures the box at 16.5 m and the walled
plant yard on its roof at 20.8 m. Its 22.5 m for the tower cannot be right: in the photograph from the north-east the tower
stands nearly three times as high as the box, and its shadow is three times as long, so it is drawn at 44 m, give or take 4.
The set-back's height, 5 m, is read off the same photograph.
`along` runs east (bearing 94.7, with the north front), `out` runs south.
"""


def draw(h):
    s = h.site(94.7, 33.597306, 130.39875)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The box, on its columns and glazed core.
    add(s.box(-22.8, 20, -19.7, 23.2), 5, 16.5)
    add(s.box(-14.3, 11.4, -11.3, 14.6), 0, 5)
    for i in range(6):
        for j in range(6):
            if i in (0, 5) or j in (0, 5):
                a, o = -19.6 + i * 7.25, -16.6 + j * 7.3
                add(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 0, 5)
    # The plant room and the walled yard on the roof.
    add(s.box(-7, 9, -9.5, -1.5), 16.5, 20.8)
    add(s.box(-7, -6.4, -1.5, 14), 16.5, 20.3)
    add(s.box(8.4, 9, -1.5, 14), 16.5, 20.3)
    add(s.box(-6.4, 8.4, 13.4, 14), 16.5, 20.3)
    # The tower and the link to it.
    add(s.box(-37.4, -27.6, -17.1, -1.5), 0, 44)
    add(s.box(-27.6, -22.8, -9.3, -3.3), 0, 16.5)
    o = [s.ring([(-22.8, -19.7), (20, -19.7), (20, 23.2), (-22.8, 23.2), (-22.8, -3.3), (-27.6, -3.3), (-27.6, -1.5), (-37.4, -1.5),
                 (-37.4, -17.1), (-27.6, -17.1), (-27.6, -9.3), (-22.8, -9.3)])]
    mark = ['........##.',
            '........##.',
            '........##.',
            '........##.',
            '........##.',
            '######..##.',
            '##########.',
            '##########.',
            '##########.',
            '#.#.#.#.##.',
            '#.#.#.#.##.']
    # From the street corner to the north-east.
    return {'o': o, 'p': p, 'v': 222, 'g': mark}
