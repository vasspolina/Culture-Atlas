"""Museo Castagnino+macro, Av. Pellegrini 2202, Rosario: the Museo Municipal de Bellas Artes Juan B. Castagnino
(Hilarion Hernandez Larguia and Juan Manuel Newton, 1937). The macro, the same museum's silos by the river, is another
building and is not drawn.

The plan of the roofs, with the four small courts, the raised middle gallery and its lanterns, is measured on an aerial
photograph (Esri World Imagery, 0.25 m to the pixel); OpenStreetMap's outline has the same size and gives the position
(its three mapped courts do not match the aerial and are not used). The entrance front follows a photograph on Wikimedia
Commons (MuseoCastagnino.jpg). Heights are estimates: the front block, 21 m wide on the aerial, is about 14 m high in the
photograph and the wings about 12 m; the roofs behind are set against them by the length of their shadows.
`along` runs up the building's back wall (bearing 58), `out` runs to the avenue. `a` takes the roof's pixels on the
aerial once it is turned square, 25.7 to the metre.
"""


def draw(h):
    s = h.site(58, -32.953818, -60.65687)
    part, box = h.part, s.box

    def a(x0, x1, y0, y1):
        return box((x0 - 30) / 25.7, (x1 - 30) / 25.7, (y0 - 35) / 25.7, (y1 - 35) / 25.7)

    outline = s.ring([(0, 0), (10, 0), (10, -0.9), (28.2, -0.9), (28.2, 0), (37.2, 0), (37.2, 11), (38.3, 11), (38.3, 26.5),
                      (37.2, 26.5), (37.2, 38), (29.6, 38), (29.6, 40.7), (7.8, 40.7), (7.8, 38), (0, 38), (0, 26.6),
                      (-1.1, 26.6), (-1.1, 11), (0, 11)])
    courts = [a(150, 385, 225, 385), a(700, 905, 225, 385), a(150, 365, 665, 830), a(680, 905, 665, 830)]
    link = a(385, 700, 225, 385)
    front = 40.7
    mid = 18.5
    p = [
        # The wings round the courts, with their thin cornice; the lower link across the back court.
        [[outline, courts[0], courts[1], courts[2], courts[3], link], 0, 12.0, 0, '', None, 0],
        part(link, 0, 8.5),
        part(box(-0.4, 7.8, 37.6, 38.4), 11.7, 12.2),
        part(box(29.6, 37.6, 37.6, 38.4), 11.7, 12.2),
        # The long gallery from front to back, a little higher, and its four roof lanterns.
        part(a(370, 680, 385, 1040), 12.0, 13.2),
        part(a(475, 550, 475, 550), 13.2, 14.0),
        part(a(475, 550, 697, 770), 13.2, 14.0),
        part(a(475, 550, 925, 995), 13.2, 14.0),
        part(a(497, 572, 305, 362), 8.5, 9.3),
        # The front block, open in the middle for the porch, under one cornice.
        part(box(7.8, 29.6, 34.5, front - 3.2), 12.0, 14.0),
        part(box(7.8, mid - 5.9, front - 3.2, front), 0, 14.0),
        part(box(mid + 5.9, 29.6, front - 3.2, front), 0, 14.0),
        part(box(mid - 5.9, mid + 5.9, front - 3.2, front), 10.6, 14.0),
        part(box(mid - 5.9, mid + 5.9, front - 3.2, front), 0, 1.0),
        part(box(7.4, 30, 34.1, front + 0.4), 13.8, 14.2),
        # The stone frame of the porch: two piers, two pillars, the lintel and its slab.
        part(box(mid - 6.3, mid + 6.3, front, front + 1.0), 10.6, 12.0),
        part(box(mid - 6.7, mid + 6.7, front, front + 1.4), 12.0, 12.4),
        # The steps.
        part(box(8.9, 27.6, front, front + 1.8), 0, 1.0),
        part(box(8.5, 28, front + 1.8, front + 2.8), 0, 0.65),
        part(box(8.1, 28.4, front + 2.8, front + 3.8), 0, 0.3),
    ]
    for x in (-5.9, -1.9, 1.9, 5.9):
        p.append(part(box(mid + x - 0.4, mid + x + 0.4, front, front + 0.9), 1.0, 10.6))
    # The front: the tall block with its porch of four pillars, the lower wings with their slits.
    mark = ['..#######..',
            '..#.....#..',
            '###.....###',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline] + courts, 'p': p, 'v': 328, 'g': mark}
