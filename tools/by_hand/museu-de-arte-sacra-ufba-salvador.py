"""Museu de Arte Sacra da UFBA, Rua do Sodré, Salvador: the former convent and church of Santa Teresa.

A 17th-century convent of Discalced Carmelites; the church opened in 1697 (bahia.ws). The church lies along the north side
with its front to a yard on the east: three arches, a tall middle under a triangular gable, lower side parts joined to it
by curved shoulders, and a small bell-cote behind. South of it stands an arcaded cloister, with long ranges round it and a
wing towards the bay. Drawn from OpenStreetMap's outline with its cloister, photographs of the front and of the cloister
(Flickr; bahia.ws), and a satellite view (Esri World Imagery) for the roofs, the cross of the church and the ranges.
No height is published: the side parts at 7.3 m, the front's cornice at 12.3 m and the gable's top at 15.8 m are scaled from
the front's mapped width of 19.9 m; the cloister and range heights are estimates. The ground falls towards the bay and the
west ranges stand on lower floors there; that is not seen in the photographs found and not drawn. The church's north side
is known only from above.
`along` runs east with the church, from the north-west corner; `out` runs south.
"""


def draw(h):
    b = 94.9
    s = h.site(b, -12.978840, -38.516437)            # the north-west corner
    p = []

    def add(box, base, top, roof=0, shape=''):
        p.append(h.part(s.box(*box), base, top, roof, shape))

    def lean(pts, base, low, high, falls):
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = falls % 360
        p.append(q)

    N, E, S, W = b + 270, b, b + 90, b + 180
    # The church: nave and choir under one ridge, the transept across it.
    add((7.0, 41.4, 5.6, 14.3), 0, 15.2, 3.2, 'gabled')
    add((14.5, 23.5, 1.6, 19.0), 0, 15.2, 3.2, 'gabled')
    # Side chapels, lower, along the nave and the choir.
    add((23.5, 41.4, 0.2, 5.6), 0, 7.6)
    add((23.5, 41.4, 14.3, 19.7), 0, 7.6)
    add((7.0, 14.5, 1.6, 5.6), 0, 7.6)
    add((7.0, 14.5, 14.3, 19.0), 0, 7.6)
    # The front: side parts, the middle with its arches left open, cornice, gable.
    add((41.4, 42.2, 0, 5.6), 0, 7.3)
    add((41.4, 42.2, 14.3, 19.9), 0, 7.3)
    add((41.4, 42.2, 5.6, 14.3), 4.9, 12.3)
    for o0, o1 in ((5.6, 6.8), (8.6, 9.0), (10.9, 11.3), (13.1, 14.3)):
        add((41.4, 42.2, o0, o1), 0, 4.9)
    add((41.2, 42.5, -0.2, 5.6), 7.0, 7.5)
    add((41.2, 42.5, 14.3, 20.1), 7.0, 7.5)
    add((41.2, 42.6, 5.3, 14.6), 11.8, 12.4)
    for i in range(6):                               # the gable, stepped
        half = 4.6 * (1 - i / 6) - 0.2
        add((41.4, 42.2, 9.95 - half, 9.95 + half), round(12.4 + i * 0.58, 2), round(12.4 + (i + 1) * 0.58, 2))
    add((41.7, 41.9, 9.85, 10.05), 15.9, 17.4)       # the cross
    add((41.7, 41.9, 9.4, 10.5), 16.6, 16.8)
    for w, z0, z1 in ((4.2, 7.5, 8.2), (2.6, 8.2, 9.0), (1.5, 9.0, 10.0), (0.7, 10.0, 11.2)):   # the curved shoulders
        add((41.4, 42.0, 5.6 - w, 5.6), z0, z1)
        add((41.4, 42.0, 14.3, 14.3 + w), z0, z1)
    # The bell-cote behind the gable, to the north.
    add((34.5, 36.5, 5.6, 7.6), 10.0, 17.0)
    add((34.9, 36.1, 6.0, 7.2), 17.0, 18.2)

    # The north range, a lean-to along the church, and the west range.
    lean([(4.4, 0), (23.5, 0), (23.5, 1.6), (4.4, 1.6)], 0, 7.4, 8.2, N)
    add((0, 7.0, 0, 38.0), 0, 11.0, 2.2, 'gabled')
    # The cloister: the arcade under its lean-to roof round the garden, the storey above set back from it.
    c0, c1, o0, o1 = 15.7, 23.8, 24.8, 33.4
    g = 3.0
    lean([(c0, o0), (c1, o0), (c1 + g, o0 - g), (c0 - g, o0 - g)], 0, 5.0, 6.0, S)
    lean([(c0, o1), (c1, o1), (c1 + g, o1 + g), (c0 - g, o1 + g)], 0, 5.0, 6.0, N)
    lean([(c0, o0), (c0, o1), (c0 - g, o1 + g), (c0 - g, o0 - g)], 0, 5.0, 6.0, E)
    lean([(c1, o0), (c1, o1), (c1 + g, o1 + g), (c1 + g, o0 - g)], 0, 5.0, 6.0, W)
    lean([(7.0, 19.0), (26.8, 19.0), (26.8, 21.8), (7.0, 21.8)], 0, 8.4, 9.2, S)
    lean([(7.0, 21.8), (12.7, 21.8), (12.7, 36.4), (7.0, 36.4)], 0, 8.4, 9.6, E)
    # The east and south ranges, and the wing towards the bay.
    add((26.8, 35.9, 19.7, 38.0), 0, 10.8, 2.4, 'gabled')
    add((7.0, 35.9, 36.4, 45.4), 0, 10.8, 2.4, 'gabled')
    add((-22.4, 7.0, 36.2, 45.4), 0, 11.0, 2.4, 'gabled')
    add((-22.4, -11.2, 45.4, 49.4), 0, 9.6, 1.0, 'hipped')

    outline = s.ring([(0, 0), (42.2, 0), (42.2, 19.9), (35.9, 19.9), (35.9, 45.4), (-11.2, 45.4), (-11.2, 49.4), (-22.4, 49.4),
                      (-22.4, 36.2), (0, 36.2)])
    # Its mark: the church front, gable, curved shoulders, three arches.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '.#########.',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Opens from the yard on the east, a little from the south so that the convent shows beside the church.
    return {'o': [outline, s.box(c0, c1, o0, o1)], 'p': p, 'v': 290, 'g': mark}
