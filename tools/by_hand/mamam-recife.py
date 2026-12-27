"""Museu de Arte Moderna Aloísio Magalhães (MAMAM), Rua da Aurora 265, Boa Vista, Recife.

A narrow town house of three storeys in the row along the Capibaribe: five arched bays, a balcony across the first
floor, a cornice and parapet with a small crest in the middle, and a tiled roof that climbs behind it to a ridge well back from the street. From two photographs of the front (Flickr) and
four dated satellite pictures; the back is seen only from above.

Measured on OpenStreetMap's outline and the satellite pictures: the plan (9.6 m wide, 27 m deep, splayed to the
south) and the line of the ridge. Estimated from the photographs against people and the width of the front: the
storeys (4.8, 4.4 and 3.9 m), parapet 14.1 m, crest 16 m. The ridge, 17.6 m, is a guess from the slope of the
neighbouring roofs.

`along` runs down the front from its north corner to the south, `out` goes back from the river.
"""


def draw(h):
    s = h.site(212.7, -8.061417, -34.881339)
    part = h.part
    p = []
    W = 9.6
    front = [(0, 0), (W, 0), (11.37, 16.4), (0, 16.4)]
    back = [(0, 16.4), (11.37, 16.4), (12.46, 26.5), (2.8, 27.2), (2.4, 19.1), (0, 19.1)]
    # The house in two depths, each under one slope of the tiled roof.
    q = part(s.ring(front), 0, 17.6, 4.6, 'skillion')
    q[5] = 122.7
    p.append(q)
    q = part(s.ring(back), 0, 17.6, 4.6, 'skillion')
    q[5] = 302.7
    p.append(q)
    # The front: base course, balcony and its rail, the floor line, cornice, parapet with its piers.
    p.append(part(s.box(-0.02, W + 0.02, -0.12, 0.3), 0, 4.6))
    p.append(part(s.box(0, W, -0.85, 0), 4.6, 4.85))
    p.append(part(s.box(0, W, -0.85, -0.77), 4.85, 5.85))
    p.append(part(s.box(0, W, -0.25, 0.2), 9.0, 9.3))
    p.append(part(s.box(0, W, -0.45, 0.4), 12.9, 13.3))
    p.append(part(s.box(0, W, -0.05, 0.35), 13.3, 14.0))
    # The pilasters between the bays, on both upper storeys.
    for i in range(6):
        a = 0.35 + (W - 0.7) * i / 5
        p.append(part(s.box(a - 0.25, a + 0.25, -0.14, 0.2), 4.85, 12.9))
        p.append(part(s.box(a - 0.2, a + 0.2, -0.1, 0.4), 14.0, 14.25))
    # The crest.
    m = W / 2
    p.append(part(s.box(m - 1.1, m + 1.1, -0.1, 0.4), 14.0, 14.5))
    p.append(part(s.box(m - 0.65, m + 0.65, -0.1, 0.4), 14.5, 15.6))
    p.append(part(s.box(m - 0.8, m + 0.8, -0.2, 0.5), 15.6, 16.0))
    o = s.ring([(0, 0), (W, 0), (12.46, 26.5), (2.8, 27.2), (2.4, 19.1), (0, 19.1)])
    # Its mark: the tall front with its crest, five arched windows on two floors, three doors below.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##',
            '##.##.##.##']
    return {'o': [o], 'p': p, 'v': 282, 'g': mark}
