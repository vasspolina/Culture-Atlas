"""Museu de Arte Contemporânea da Bahia (MAC Bahia), Rua da Graça 284, Salvador: the Palacete Bernardo Martins Catharino.

A villa of 1912 by Rossi Baptista (as Portuguese-language guides give it), long home of the Rodin museum, and the concrete
wing in its garden. The villa stands on a high basement: a two-storey columned loggia with a terrace on its short
north-east front, a long veranda with an outside stair and a glass canopy on its south-east side, a steep roof with rooms
in it, and a concrete lift tower added at the south-west end. The wing is a windowless concrete box, raised over the open
cafe at its near end. Drawn from OpenStreetMap's two outlines, photographs of the north-east front, the south-east side,
the tower and the wing (Flickr), and a satellite view (Esri World Imagery) for the roofs. No height is published: basement
3.9 m, terrace 10.2 m and cornice 14 m are scaled from the loggia's mapped width of 7.1 m; the roof tops (16.4 and 17.6 m),
the tower (12.5 m) and the wing (7.2 m) are estimates. The north-west side is not seen.
`along` runs north-east with the villa, from its south-west end; `out` runs to its right, towards the veranda.
"""


def draw(h):
    b = 29.4
    s = h.site(b, -12.998039, -38.525717)            # the villa's west corner
    p = []

    def add(box, base, top, roof=0, shape=''):
        p.append(h.part(s.box(*box), base, top, roof, shape))

    # The villa's body: the wide part, the narrower south-west end, the step at the north corner.
    add((4.8, 31.2, 0, 12.4), 0, 14.0)
    add((0, 4.8, 0, 11.3), 0, 14.0)
    add((25.3, 32.1, 2.7, 7.9), 0, 14.0)
    add((24.5, 31.4, 7.9, 14.2), 0, 14.0)            # the corner bay behind the loggia
    add((-0.3, 25.5, -0.3, 12.7), 13.4, 14.0)        # cornice
    add((24.2, 31.8, 2.4, 14.5), 13.4, 14.0)
    # Roofs: red tiles at the south-west end, the steep dark roof over the rest.
    add((0.4, 11.0, 0.4, 11.0), 14.0, 16.4, 2.4, 'hipped')
    add((11.0, 30.6, 1.0, 12.4), 14.0, 17.6, 3.6, 'mansard')
    # The curved gable over the loggia front.
    add((30.8, 31.6, 8.2, 14.0), 14.0, 14.9)
    add((30.8, 31.6, 9.6, 12.6), 14.9, 15.7)
    # The loggia: basement, columns, terrace with its parapet.
    add((31.4, 34.9, 7.9, 15.0), 0, 5.0)
    for o in (8.5, 9.7, 13.2, 14.4):
        p.append(h.part(s.circle(34.3, o, 0.35, 10), 5.0, 9.4))
    add((31.4, 35.0, 7.8, 15.1), 9.4, 10.2)
    p.append([[s.box(31.4, 34.9, 7.9, 15.0), s.box(31.5, 34.6, 8.2, 14.7)], 10.2, 11.2, 0, '', None, 0])
    # The veranda on the long side: basement, columns, roof terrace, the glass canopy over it; the stair at its end.
    add((4.8, 19.5, 12.4, 15.0), 0, 4.9)
    for a in (5.2, 8.7, 12.2, 15.7, 19.1):
        p.append(h.part(s.circle(a, 14.6, 0.3, 10), 4.9, 8.9))
    add((4.7, 19.7, 12.4, 15.1), 8.9, 9.6)
    p.append([[s.box(4.8, 19.6, 12.3, 15.0), s.box(5.1, 19.3, 12.4, 14.7)], 9.6, 10.5, 0, '', None, 0])
    add((5.0, 19.4, 12.4, 14.8), 12.7, 12.9)
    for n in range(6):
        add((19.5 + n * 0.8, 20.3 + n * 0.8, 12.4, 14.8), 0, 3.9 - n * 0.65)
    # The lift tower.
    add((-4.0, 0, 7.6, 11.2), 0, 12.5)

    # The wing in the garden: 33.4 by 15.6 m, its first 11 m raised over the cafe.
    t = h.site(b, -12.998465, -38.525849)            # its south corner
    wing = t.box(0, 33.4, -15.6, 0)
    p += [h.part(t.box(0, 22.2, -15.6, 0), 0, 7.2),
          h.part(t.box(22.2, 33.4, -15.6, 0), 3.0, 7.2)]
    for o in (-14.8, -0.8):
        p.append(h.part(t.box(32.2, 33.0, o - 0.4, o + 0.4), 0, 3.0))

    outline = s.ring([(-4.0, 7.6), (0, 7.6), (0, 0), (25.3, 0), (25.3, 2.7), (32.1, 2.7), (32.1, 7.9), (34.9, 7.9), (34.9, 15.0),
                      (4.8, 15.0), (4.8, 11.3), (-4.0, 11.3)])
    # Its mark: the loggia front, columns over a basement and the curved gable above.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.',
            '.##.....##.',
            '.##.....##.']
    # Opens from the gate side, on the corner of the loggia and the veranda.
    return {'o': [outline, wing], 'p': p, 'v': 255, 'g': mark}
