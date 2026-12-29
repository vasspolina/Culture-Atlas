"""Centro Portugues de Fotografia, Porto: the former court of appeal and prison (Cadeia da Relacao), 18th century.

One heavy three-cornered granite block of four window rows under a low tiled roof, its long front on the square, its narrow cut corner
towards the Clerigos. Diario da Republica (decree 6/2017) lists it as a national monument.
Plan: OpenStreetMap's outline. Ridges, the glazed court, the lantern roof and the light wells are off the aerial (Esri).
Height: cornice 19 m, scaled from a square-on photograph of the front against its mapped length of about 79 m; good to about 1 m.
Estimated: ridges 3.4 m above the cornice, from the aerial's shading and street photographs that hardly show the roof; the depth of the wells.
Left out: the statues and vases on the corner, the balcony, the bent wall on the square, chimneys.
`along` runs north-east with the front (bearing 51), `out` runs south-east, from the pin the drawing was measured from.
"""


def draw(h):
    s = h.site(51, 41.144626, -8.615831)
    p = []
    E, R = 19, 22.4
    FRONT, CORNER, BACK, WEST = 323, 12, 102, 199      # the way each slope falls

    def slope(pts, fall, low=E, high=R):
        q = h.part(s.ring(pts), 0, high, round(high - low, 2), 'skillion')
        q[5] = fall
        p.append(q)

    out = [(-44.7, -17.8), (-11.4, 33.1), (-10.1, 33), (37.6, -6.5), (30.3, -15.4), (6, -16.6), (6, -18), (-11, -19), (-11.2, -17.7),
           (-44, -20.2), (-44.8, -19.4)]
    well = [(-9.5, -5.5), (-3.9, 1.2), (-10.9, 7.1), (-14.8, 7.3), (-18.7, 2.5), (-16.5, -1.2)]
    # The walls up to the cornice, a gutter's width all round
    p.append(h.part(s.ring(out), 0, E))
    # The front slope, the cut corner, the long back, the west side
    slope([(-42, -18.2), (29.8, -14.6), (26.5, -10), (-29, -10.8)], FRONT)
    slope([(29.8, -14.6), (36.2, -6.6), (27.2, -8), (26.5, -10)], CORNER)
    slope([(36.2, -6.6), (-10.8, 31.8), (-8.6, 23), (8.5, 9.5), (13, -1), (27.2, -8)], BACK)
    slope([(-10.8, 31.8), (-42, -18.2), (-29, -10.8), (-18, -2), (-18.7, 2.5), (-12, 11), (-8.6, 23)], WEST)
    # The low roofs in the middle, round the glazed court
    p.append(h.part(s.ring([(-29, -10.8), (-9, -10.6), (-9.5, -5.5), (-16.5, -1.2), (-18, -2)]), 0, E + 2))
    p.append(h.part(s.ring([(-14.8, 7.3), (-10.9, 7.1), (-3.9, 1.2), (2, 7), (8.5, 9.5), (-8.6, 23), (-12, 11)]), 0, E + 2.4))
    p.append(h.part(s.ring([(4, -10.4), (26.5, -10), (27.2, -8), (13, -1), (8.5, 9.5), (2, 7), (8, -2)]), 0, E + 2.2))
    p.append(h.part(s.ring(well), 0, E + .8, .8, 'pyramidal'))
    # The square roof between the wells, open in the middle under its skylight
    c = h.site(96, *reversed(s.at(1.6, -1.4)))
    p.append(h.part(c.box(-5, 5, -5, 5), 0, R + .6, 2.4, 'pyramidal'))
    p.append(h.part(c.box(-1.6, 1.6, -1.6, 1.6), E, R + 1))
    # The middle of the front, brought forward, and its parapet
    p.append(h.part(s.ring([(-11, -19), (6, -18), (6, -15.8), (-11.2, -16.8)]), 0, E + .9))

    # The front on the square, seen past the narrow corner.
    mark = ['###........',
            '#########..',
            '#########..',
            '#.#######.#',
            '###########',
            '###.#.#.#.#',
            '#.#########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    return {'o': [s.ring(out)], 'p': p, 'v': 190, 'g': mark}
