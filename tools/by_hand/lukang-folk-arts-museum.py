"""Lukang Folk Arts Museum, the Koo family's mansion (built 1913 to 1919; architect Moriyama Matsunosuke, as Wikipedia gives
it): a two-storey front block with a domed octagonal tower at each end and a tall gabled pavilion in the middle under a
mansard roof, and a second block behind it, joined by two links round a small court. A round two-storey porch stands on the
north side, before a pavilion with its own steep roof.

Plan: OpenStreetMap's two blocks and links. Its front block stops short: on the Esri picture of 11 December 2025 the front
wall lies about 5 m further out, as drawn, once the roofs' lean is taken off. No height is published: the walls (8.5 m), the
towers (11 to the eaves, 13 to the top) and the middle pavilion (11.3, its roof 13.8) are scaled on a square-on photograph
of the front against a width of 27 m, good to about 1 m. The low hipped roofs behind the parapets, the place of the north
porch along the wall and the back of the rear block are estimates. The old houses to the south and the garden pavilions
are left out.
`along` runs 16.7 degrees, up the front from its south end; `out` runs 106.7 degrees, towards the front garden.
"""


def draw(h):
    s = h.site(16.7, 24.054035, 120.436125)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The front block, the rear block and the two links round the court.
    add(0, 24.4, -13.4, 5, 0, 8.5)
    add(1, 23.4, -12.4, 4, 8.5, 10.3, 1.8, 'hipped')
    add(0, 24.4, -33.3, -21.5, 0, 8.5)
    add(1, 23.4, -32.3, -22.5, 8.5, 10.3, 1.8, 'hipped')
    add(0, 6, -21.5, -13.4, 0, 8)
    add(18.4, 24.4, -21.5, -13.4, 0, 8)
    # The middle pavilion: its gabled front and the mansard roof with a flat top.
    add(8.9, 15.5, 2, 8, 0, 11.3)
    add(9.4, 15, 7.2, 8, 11.3, 12.4)
    add(10.6, 13.8, 7.2, 8, 12.4, 13.1)
    add(8.9, 15.5, -1, 7.2, 8.5, 11.3)
    add(8.9, 15.5, -1, 7.2, 11.3, 13.8, 2.5, 'mansard')
    # The towers.
    for a in (1.2, 23.2):
        p.append(h.part(s.circle(a, 5.4, 2.6, 8), 0, 10.7))
        p.append(h.part(s.circle(a, 5.4, 3, 8), 10.7, 11.1))
        p.append(h.part(s.circle(a, 5.4, 2.7, 16), 11.1, 13.2, 2.1, 'dome'))
    # The north side: a pavilion with a steep roof and the round porch before it, open below and above.
    add(18.6, 25, -20.4, -14.4, 8, 9.6)
    add(18.6, 25, -20.4, -14.4, 9.6, 12.4, 2.8, 'pyramidal')
    p.append(h.part(s.arc(25, -17.4, 0, 2.5, -90, 90, 12), 3.7, 4.6))
    p.append(h.part(s.arc(25, -17.4, 0, 2.5, -90, 90, 12), 7.2, 8.4))
    for a, o in ((25.6, -19.3), (27, -18.3), (27, -16.5), (25.6, -15.5)):
        add(a - .25, a + .25, o - .25, o + .25, 0, 7.2)
    mark = ['....###....',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    o = [(0, -33.3), (24.4, -33.3), (24.4, -20), (27.3, -18.5), (27.3, -16.3), (24.4, -14.8), (24.4, 2.8), (25.8, 5.4), (23.2, 8), (20.6, 5),
         (15.5, 5), (15.5, 8), (8.9, 8), (8.9, 5), (3.8, 5), (1.2, 8), (-1.4, 5.4), (0, 2.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 300, 'g': mark}
