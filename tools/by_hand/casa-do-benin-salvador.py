"""Casa do Benin, Largo do Pelourinho / Rua Padre Agostinho Gomes, Salvador.

Three old houses made into a cultural centre by Lina Bo Bardi in 1987 (Arquitectura Viva). The main house is a long narrow
block whose long side, nine windows wide, carries the gable: ground floor, two storeys of arched windows and an attic
under a ridge that runs across the block. Its three-bay end faces the side street, and there a lower house joins it and
turns the corner with a diagonal front; behind, a metal-clad wall closes the garden, where a thatched meeting hut stands.
Drawn from OpenStreetMap's outlines for the place and the main block, and from the architect's plan, section and gable
elevation (Arquitectura Viva) with photographs of the street corner and the garden (Flickr) and
satellite views (Esri). The section carries a scale:
eaves 13.6 m, ridge 18.7 m, block about 23 m long; the map gives 26 m, so heights are raised slightly to 13.9 and 19.0 m.
The lower house's eaves (11.8 m) are scaled from the corner photograph; its roof, the diagonal part (8.4 m, seen lower and
flat from the garden and from above) and the hut's height (4.2 m) are estimates.
`along` runs east with the gabled front, from its south-west corner; `out` runs away from that front, north, as minus.
"""


def draw(h):
    b = 96.2
    s = h.site(b, -12.970643, -38.508081)            # the south-west corner of the main house
    p = []

    def add(pts, base, top, roof=0, shape='', falls=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        if falls is not None:
            q[5] = falls % 360
        p.append(q)

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    L, D, EAVE, RIDGE = 25.8, 7.4, 13.9, 19.0
    main = [(0, -1.2), (0.35, -0.35), (1.2, 0), (L, 0), (L, -D), (0, -D)]      # the street corner is rounded
    add(main, 0, EAVE)
    add([(-0.3, -1.2), (0.1, -0.1), (1.2, 0.3), (L + 0.2, 0.3), (L + 0.2, 0), (0, 0), (0, -D), (-0.3, -D)], 4.6, 5.0)   # the string course
    # The gable: two slopes from a ridge across the middle.
    m = L / 2
    add(box(-0.7, m, -D - 0.1, 0.4), EAVE - 0.05, RIDGE, RIDGE - EAVE, 'skillion', b + 180)
    add(box(m, L + 0.4, -D - 0.1, 0.4), EAVE - 0.05, RIDGE, RIDGE - EAVE, 'skillion', b)
    # The balconies of the first floor.
    add(box(1.4, L - 0.6, 0, 0.7), 5.0, 5.9)
    add(box(-0.7, 0, -D + 0.4, -1.3), 5.0, 5.9)

    # The lower house on the side street, under tiles that rise towards the garden; then the diagonal, lower and flat.
    wing = [(0, -D), (-0.6, -15.6), (0.2, -17.2), (8.4, -25.2), (13.4, -20.8), (8.0, -15.2), (6.2, -15.6), (6.4, -D)]
    house = [(0, -D), (-0.6, -15.6), (6.2, -15.6), (6.4, -D)]
    low = wing[1:7]
    add(house, 0, 11.6)
    add([(-0.6, -D), (-1.2, -15.8), (6.5, -15.8), (6.6, -D)], 11.6, 13.0, 1.2, 'skillion', b + 180)
    add(low, 0, 7.4)
    p.append([[s.ring(low), s.ring([(0.4, -16.0), (0.7, -16.9), (8.4, -24.6), (12.7, -20.8), (7.8, -15.8), (6.2, -16.0)])],
              7.4, 8.4, 0, '', None, 0])                    # its parapet
    add(box(-0.8, -0.1, -15.0, -8.0), 5.0, 5.9)
    # The thatched hut in the garden: an oval of clay walls under a deep roof.
    import math
    def oval(ra, rb):
        t = math.radians(40)
        return [(17.2 + ra * math.cos(x) * math.cos(t) - rb * math.sin(x) * math.sin(t),
                 -13.4 + ra * math.cos(x) * math.sin(t) + rb * math.sin(x) * math.cos(t))
                for x in (2 * math.pi * i / 20 for i in range(20))]
    add(oval(3.9, 2.3), 0, 2.3)
    for i, k in enumerate((1.0, 0.8, 0.6, 0.4)):
        add(oval(4.6 * k + 0.2, 2.9 * k), round(1.9 + i * 0.58, 2), round(1.9 + (i + 1) * 0.58, 2))

    # Its mark: the wide gable with its rows of arched windows.
    mark = ['.....#.....',
            '...#####...',
            '.###.#.###.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Opens from the foot of the Largo, on the rounded corner with the gable to the right.
    return {'o': [s.ring(main), s.ring(wing), s.ring(oval(4.8, 2.9))], 'p': p, 'v': 32, 'g': mark}
