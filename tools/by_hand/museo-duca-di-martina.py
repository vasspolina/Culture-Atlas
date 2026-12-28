"""Museo Duca di Martina, Naples: the Villa Floridiana, a white U-shaped villa at the top of a garden stair.

The plan is OpenStreetMap's (way 36769618, "Villa Floridiana"): a front 45.8 m long to the south-south-east and two wings
running back 28 m around an entrance court. The Esri satellite view confirms it once its lean is taken off. Its odd notch
in the court front is left out: photographs show that wall straight. Seen on photographs (napoliving.it, arte.it,
finestresullarte.info, infosannio.com): two tall storeys and an attic, a pediment and a porch on the court, a balustrade
towards the garden, and below it the dark stone terrace with an arched recess between two curving flights.
Estimated: all heights. Scaled from the plan's 31 m court front, the court walls stand 12.8 m to the cornice, the pediment
4 m more, the porch 6.8 m. The garden side starts about 4.2 m lower: the lean of the roof edge in the satellite view is half
as long again there as at the court. Heights here count from the garden side, so the court floor is drawn at 4.2 m.
The depth of the porch, the curve of the flights and the low roofs behind the cornice are judged by eye.
`along` runs east-north-east down the garden front from its west corner, `out` towards the garden; the front is at out = 0.
"""


def draw(h):
    s = h.site(76.2, 40.839313, 14.229842)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    L, W, D, M = 45.8, 7.4, -28.0, -16.3     # length, wing width, end of the wings, court front
    G, C = 4.2, 17.0                         # court floor, cornice
    outline = s.ring([(0, 0), (L, 0), (L, D), (L - W, D), (L - W, M), (W, M), (W, D), (0, D)])
    p.append(h.part(outline, 0, C))
    # The court floor between the wings.
    box(W, L - W, D, M, 0, G)
    # The cornice, a little proud, and the low tiled roofs behind it.
    p.append(h.part(s.ring([(-.5, .5), (L + .5, .5), (L + .5, D - .5), (L - W - .5, D - .5), (L - W - .5, M - .5),
                            (W + .5, M - .5), (W + .5, D - .5), (-.5, D - .5)]), C - 0.6, C))
    box(0.4, L - 0.4, -10.0, -0.8, C, C + 2.0, 2.0, 'hipped')
    box(0.4, W - 0.3, D + 0.4, -7.0, C, C + 1.8, 1.8, 'hipped')
    box(L - W + 0.3, L - 0.4, D + 0.4, -7.0, C, C + 1.8, 1.8, 'hipped')
    # The balustrade along the garden front, with its raised middle.
    box(-0.3, L + 0.3, -0.4, 0.3, C, C + 0.9)
    box(21.4, 24.4, -0.4, 0.3, C + 0.9, C + 2.0)
    # The pediment and the porch on the court.
    box(13.4, 32.4, M - 0.4, M + 4.0, C, C + 4.0, 4.0, 'gabled', 1)
    box(18.7, 20.7, M - 3.4, M, G, G + 6.8)
    box(25.1, 27.1, M - 3.4, M, G, G + 6.8)
    box(18.7, 27.1, M - 3.4, M, G + 5.0, G + 6.8)
    # The garden terrace over its arched recess, and the two flights curving down from it.
    c = L / 2
    box(c - 5.2, c - 3.0, 0, 5.0, 0, G)
    box(c + 3.0, c + 5.2, 0, 5.0, 0, G)
    box(c - 5.2, c + 5.2, 0, 1.5, 0, G)
    box(c - 5.2, c + 5.2, 0, 5.0, G - 1.0, G)
    line = [(5.2, 1.6), (7.0, 1.9), (8.8, 2.6), (10.4, 3.7), (11.7, 5.1), (12.6, 6.8), (13.1, 8.6)]
    inner = [(5.2, 4.6), (6.4, 4.8), (7.6, 5.3), (8.6, 6.0), (9.4, 6.9), (9.9, 7.9), (10.2, 8.9)]
    for i in range(6):
        top = round(G * (6 - i) / 7, 2)
        for k in (-1, 1):
            q = [line[i], line[i + 1], inner[i + 1], inner[i]]
            p.append(h.part(s.ring([(c + k * a, o) for a, o in q]), 0, top))
    # Its mark: the long garden front with its raised middle, over the terrace and its arch.
    mark = ['.....#.....',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...##.##...',
            '..##...##..',
            '.##.....##.']
    # From the garden stair, looking up at the front.
    return {'o': [outline], 'p': p, 'v': 346, 'g': mark}
