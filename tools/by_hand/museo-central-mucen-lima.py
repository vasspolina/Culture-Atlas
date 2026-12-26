"""Museo Central (MUCEN), Lima: the first own building of the Banco Central de Reserva, on the corner of Lampa and Ucayali.

The bank's magazine Moneda says the works ended in December 1928 and the building opened on 2 January 1929.
Position: the cut corner is OpenStreetMap's. Its outline is too short along both streets, so the two fronts are lengthened to what
the Esri satellite view shows, corrected for its lean (about 21 m on Ucayali, 17.5 m on Lampa). The photographs on Wikimedia
Commons show the corner, both fronts and the plain side wall. Estimated from people at the door: cornice 16.5 m, parapet 18 m,
crest 21 m (OpenStreetMap's 30 m cannot be right). The cream single-storey house beside it on Lampa carried the museum's
banners and exhibition and is drawn for its street front only; how deep the museum goes behind it is not known.
`along` runs south-east down Ucayali, `out` south-west across it.
"""


def draw(h):
    s = h.site(121.8)
    k = 111320 * 0.97797
    pt = lambda e, n: s.of([h.pin[1] + e / k, h.pin[0] + n / 111320])
    a1, front = pt(-1.3, -9.7)         # where the Ucayali front meets the cut corner
    side, o1 = pt(6.2, -9.4)           # where the Lampa front begins
    back, west = o1 - 17.5, a1 - 20.5
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def block(d):                      # the whole block with its cut corner, d metres larger all round
        c = 0.414 * d
        return s.ring([(west, front + d), (a1 + c, front + d), (side + d, o1 + c), (side + d, back), (west, back)])

    core = -1.6
    add(block(core), 0, 13.2)
    # The solid piers: the corner, the end of each front, and the plinth.
    add(block(0), 0, 1.6)
    add(s.ring([(a1 - 2.6, front), (a1, front), (side, o1), (side, o1 - 2.6), (side - 5, o1 - 2.6), (a1 - 2.6, front - 5)]), 1.6, 13.2)
    add(s.box(west, west + 5.6, front - 4, front), 1.6, 13.2)
    add(s.box(side - 4, side, back, back + 3.2), 1.6, 13.2)
    # The tall columns between them.
    u0, u1 = west + 5.6, a1 - 2.6
    for i in range(1, 4):
        add(s.circle(u0 + (u1 - u0) * i / 4, front - 0.8, 0.75, 10), 1.6, 13.2)
    v0, v1 = back + 3.2, o1 - 2.6
    for i in range(1, 4):
        add(s.circle(side - 0.8, v0 + (v1 - v0) * i / 4, 0.75, 10), 1.6, 13.2)
    # The door case with its gable, on the cut corner.
    am, om = (a1 + side) / 2, (front + o1) / 2
    n = h.site(76.8 + 90, *reversed(s.at(am, om)))      # out of the corner, to the south
    add(n.box(-0.6, 0.35, -2.2, 2.2), 0, 7.2)
    # Frieze, cornice, parapet, and the crest over the corner.
    add(block(0), 13.2, 15.6)
    add(block(1.0), 15.6, 16.5)
    add(block(-0.4), 16.5, 18.0)
    add(n.box(-2.2, -0.2, -3.2, 3.2), 18.0, 19.6)
    add(n.box(-1.6, -0.5, -1.1, 1.1), 19.6, 21.0)
    # The house beside it on Lampa.
    add(s.box(side - 12, side, back - 16.5, back), 0, 6.6)
    add(s.box(side - 0.5, side + 0.3, back - 16.5, back), 6.6, 7.6)
    outline = [s.ring([(west, front), (a1, front), (side, o1), (side, back - 16.5), (side - 12, back - 16.5), (side - 12, back), (west, back)])]
    # Its mark: the cut corner with its crest and door, a row of columns on each side.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the crossing: the cut corner faces south.
    return {'o': outline, 'p': p, 'v': 350, 'g': mark}
