"""Museu de Arte da Bahia (Palácio da Vitória), Avenida Sete de Setembro 2340, Corredor da Vitória, Salvador.

A neocolonial front of two tall storeys over a basement, with a curved gable over the door and a smaller one over each
half; the museum has been here since the early 1980s (A Tarde; the state heritage institute). Drawn from OpenStreetMap's
outline, a satellite view (Esri World Imagery) that shows two long gabled roofs side by side with a square skylight in
the valley between them, and photographs of the front (A Tarde, 1998 and undated; bahia.ws). No height is published:
the cornice at 11.4 m and the middle gable's top at 15.4 m are estimated from the people and cars at the door. The
sides and back are not seen in any photograph found; their plan is the mapped one, the low side wings are a guess in height.
`along` runs with the front, north-northeast up the avenue; `out` runs away from the avenue, the front at out = -15.6.
"""


def draw(h):
    s = h.site(23)
    p = []

    def add(box, base, top, roof=0, shape=''):
        p.append(h.part(s.box(*box), base, top, roof, shape))

    mid = -3.2
    # The main block, 28 m along the avenue and 32 m deep, under two gabled roofs that run back from the front.
    add((-17.3, mid, -14.6, 16.0), 0, 13.6, 2.2, 'gabled')
    add((mid, 10.9, -14.6, 16.0), 0, 13.6, 2.2, 'gabled')
    add((-17.3, 10.9, -15.6, -14.6), 0, 11.0)                        # the front wall
    add((-17.7, 11.3, -16.0, -14.2), 11.0, 11.7)                     # its cornice
    # The skylight in the valley.
    add((mid - 2.6, mid + 2.6, -4.4, 1.2), 11.4, 14.0, 1.0, 'pyramidal')
    # The side wings, lower than the block.
    add((10.9, 16.0, -8.2, 7.5), 0, 10.4, 1.0, 'hipped')
    add((-20.5, -17.3, -7.9, 8.8), 0, 10.4, 0.8, 'hipped')
    # The middle bay, a little forward, and its gable: shoulders, a narrowing neck and a flat cap.
    add((mid - 3.6, mid + 3.6, -16.2, -14.6), 0, 11.7)
    for half, z0, z1 in ((3.3, 11.7, 12.5), (2.7, 12.5, 13.2), (1.9, 13.2, 14.6), (2.2, 14.6, 15.0), (1.2, 15.0, 15.4)):
        add((mid - half, mid + half, -16.0, -15.0), z0, z1)
    for a in (mid - 3.7, mid + 3.7):                                 # urns beside it
        p.append(h.part(s.circle(a, -15.5, 0.5, 8), 11.7, 13.5, 0.8, 'dome'))
    # The low curved gables over the two halves.
    for a in (mid - 9.0, mid + 9.0):
        for half, z0, z1 in ((3.0, 11.7, 12.3), (2.4, 12.3, 12.9), (1.3, 12.9, 13.3)):
            add((a - half, a + half, -15.9, -15.1), z0, z1)
    # The balcony and the door's surround.
    add((mid - 2.7, mid + 2.7, -17.1, -16.2), 6.6, 7.7)
    add((mid - 1.9, mid + 1.9, -16.6, -16.2), 0, 5.6)

    outline = s.ring([(10.9, -15.8), (10.9, -8.2), (16.0, -8.2), (16.1, 7.5), (11.2, 7.6), (11.3, 15.9), (-15.6, 16.3),
                      (-15.8, 8.8), (-20.2, 8.9), (-20.6, -7.9), (-17.2, -8.0), (-17.3, -15.5)])
    # Its mark: the front with its three gables, the tall one over the door.
    mark = ['....###....',
            '.....#.....',
            '....###....',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    # Opens from across the avenue, square to the front.
    return {'o': [outline], 'p': p, 'v': 113, 'g': mark}
