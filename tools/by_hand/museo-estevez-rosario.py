"""Museo Municipal de Arte Decorativo Firma y Odilo Estevez, Santa Fe 748, Rosario: a single tall storey of marble with
Corinthian pilasters and a balustrade, facing Plaza 25 de Mayo.

The house runs through the block to San Lorenzo. Measured: OpenStreetMap's outline, 19 m wide and 50 to 53 m deep, with its
court; the raised roof light over the hall, 6 by 9 m, on an aerial photograph (Esri World Imagery), which lies about 3 m to
the west of the map here. Read from a photograph of the front on Flickr, scaled by its width: the cornice at 8.5 m, the
balustrade at 9.7 m, the arched door in the middle. Estimated: everything behind the front, seen only from above. The rear
block throws a short shadow on the front one, so it is drawn a little higher. No photograph of the San Lorenzo side was found.

`along` runs east-south-east along Santa Fe, `out` runs south-south-west to the square.
"""


def draw(h):
    s = h.site(106, -32.9467, -60.6331)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The front block, in two halves either side of the arched door.
    box(-4.3, 4.1, -5.5, -1.0, 8.0)
    box(6.6, 15.0, -5.5, -1.0, 8.0)
    box(4.1, 6.6, -5.5, -1.0, 8.0, 6.2)
    box(4.1, 6.6, -5.5, -3.0, 6.2)
    # Pilasters, cornice and balustrade.
    for a in (-4.1, -0.5, 3.0, 7.0, 10.6, 14.1):
        box(a, a + 0.7, -1.0, -0.75, 7.2, 1.4)
    box(-4.5, 15.2, -1.4, -0.3, 8.6, 8.0)
    box(-4.3, 15.0, -1.2, -0.7, 9.7, 8.6)
    # The hall and the rooms round it, and the raised roof light.
    p.append(h.part(s.ring([(-4.3, -5.5), (15.0, -5.5), (14.8, -28), (-5.1, -28)]), 0, 8.2))
    box(1.0, 7.4, -23.5, -13.8, 10.2, 8.2)
    p.append(h.part(s.box(1.9, 6.6, -21.2, -17.0), 10.2, 11.4, 1.2, 'hipped'))
    # The rear block round its court.
    rear = s.ring([(-5.1, -28), (14.8, -28), (14.4, -51.0), (-5.3, -54.2), (-5.6, -43.2)])
    court = s.box(0.6, 8.2, -42.2, -32.6)
    p.append([[rear, court], 0, 9.4, 0, '', None, 0])
    ground = s.ring([(-4.3, -0.8), (15.0, -0.9), (14.4, -51.0), (-5.3, -54.2), (-5.6, -43.2)])
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '.#..###..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.####.####.',
            '.####.####.']
    # Seen from the square, from the south.
    return {'o': [ground, court], 'p': p, 'v': 5, 'g': mark}
