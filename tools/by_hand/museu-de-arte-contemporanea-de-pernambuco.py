"""Museu de Arte Contemporânea de Pernambuco (MAC-PE), Rua Treze de Maio 149, Varadouro, Olinda.

A white colonial block of two storeys with stone piers at its corners, four barred windows with carved stone frames
above and two plain ones below, a coat of arms in the middle, and a hipped roof of old tiles. A walled stair beside
it climbs from the street gate to the entrance. From five photographs of the front, one of the garden side (Flickr) and
four dated satellite pictures.

Which roof it is: OpenStreetMap draws the museum on the neighbour to the north-west, a long low house under a gabled
roof. The photographs show a roof hipped at both street corners, the low house beyond the gate, and the chapel of São
Pedro hiding the far end when seen from the north; only the next roof to the south-east fits all three.

Measured on the satellite pictures, to about a metre: the plan (18 by 13 m) and the hips. Estimated from the
photographs against the street gate: heights (eaves 8 m, ridge 11 m, windows, gate 4.2 m). How far back the stair runs
is a guess.

`along` runs down the street from the gate's corner to the south-east, `out` goes back from the street.
"""


def draw(h):
    s = h.site(143.5, -8.016238, -34.853367)
    part = h.part

    def quad(a0, a1, o0, o1):          # the side walls run back at a slant
        k = -0.096
        return s.ring([(a0 + k * o0, o0), (a1 + k * o0, o0), (a1 + k * o1, o1), (a0 + k * o1, o1)])

    p = []
    L, D = 18.6, 13.4
    p.append(part(quad(0.4, L - 0.4, 0.4, D - 0.4), 0, 8.0))
    p.append(part(quad(0, L, 0, D), 7.8, 11.0, 3.1, 'hipped'))
    # The stone piers at the street corners.
    for a in (0.3, L - 1.4):
        p.append(part(s.box(a, a + 1.1, 0.2, 1.2), 0, 7.8))
        p.append(part(s.box(a - 0.12, a + 1.22, 0.08, 1.2), 0, 1.7))
    # The stone frames: four windows above, two below, and the coat of arms between.
    for t in (0.15, 0.36, 0.64, 0.86):
        a = 0.9 + (L - 1.8) * t
        p.append(part(s.box(a - 0.8, a + 0.8, 0.15, 0.5), 4.0, 4.9))
        p.append(part(s.box(a - 0.65, a + 0.65, 0.25, 0.5), 4.9, 6.4))
        p.append(part(s.box(a - 0.8, a + 0.8, 0.15, 0.5), 6.4, 7.0))
    for t in (0.26, 0.73):
        a = 0.9 + (L - 1.8) * t
        p.append(part(s.box(a - 0.55, a + 0.55, 0.28, 0.5), 1.1, 2.6))
    p.append(part(s.box(L / 2 - 0.4, L / 2 + 0.4, 0.2, 0.5), 4.7, 6.9))
    # The gate wall, and the stair behind it between the house and its neighbour.
    p.append(part(s.box(-1.9, 0.4, 0.4, 0.8), 2.6, 4.2))
    p.append(part(s.box(-1.9, -1.55, 0.4, 0.8), 0, 2.6))
    p.append(part(s.box(-0.35, 0.4, 0.4, 0.8), 0, 2.6))
    for i in range(8):
        p.append(part(quad(-1.6, 0.4, 1.6 + 0.7 * i, 2.3 + 0.7 * i), 0, round(0.42 * (i + 1), 2)))
    p.append(part(quad(-1.6, 0.4, 7.2, 10.5), 0, 3.4))
    p.append(part(quad(-1.9, -1.6, 0.8, 10.5), 0, 4.4))
    k = -0.096
    o = s.ring([(-1.9, 0.4), (0, 0), (L, 0), (L + k * D, D), (k * D, D), (k * 10.5, 10.5), (-1.9 + k * 10.5, 10.5)])
    # Its mark: the white front with its hipped roof, the four windows and the arms.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '#..#...#..#',
            '#..#...#..#',
            '#.........#',
            '###########']
    return {'o': [o], 'p': p, 'v': 208, 'g': mark}
