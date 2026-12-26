"""Château de Compiègne: the royal and later imperial palace rebuilt for Louis XV by Ange-Jacques Gabriel from 1751 and
finished by his pupil Louis Le Dreux de La Châtre by 1788, a triangle of ranges between the town and the park.

Sources: wall lines from the mapped outline and its courts (OpenStreetMap relation 194640, one flat block, no heights);
heights measured in the national laser survey of France (IGN LiDAR HD, surface model at 0.5 m) above the paving of the
Cour d'Honneur (45.3 m); photographs on Wikimedia Commons (the entrance front on the square, the garden front, an aerial
view from the south-east). Measured: 18 to 18.5 m to the balustrade and 21 to 22 m to the ridges in the main ranges, the
lower town-side ranges 9 and 13 m, the glazed-over court of the carriage museum 8 to 13 m, the north service range
11 and 16 m, the gate in the colonnade 7.5 m. The park lies about 6 m higher than the court: seen from the garden the
palace has one storey fewer than these heights give; the map is flat, so the ranges are drawn from the court's level.
Estimated: the height of the colonnade's sides (6.4 m) and the depth of the garden portico, from photographs.
The Théâtre Impérial across the street and the stables are other buildings and are left out.

`along` runs north-east from the place du Général de Gaulle through the Cour d'Honneur (bearing 50.3); `out` runs to the
south-east, toward the park.
"""


def draw(h):
    s = h.site(50.3)
    p = []

    def add(pts, eave, top, shape='gabled'):
        p.append(h.part(s.ring(pts), 0, top, round(top - eave, 2), shape))

    def rng(a0, a1, o0, o1, eave=18.2, top=21.2, shape='gabled'):
        add([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], eave, top, shape)

    # The town side: the range on the street, high in the south and low beyond, and the ranges that cross to it.
    rng(-81.5, 6.3, -54.0, -41.5)
    rng(-81.7, -68.2, -53.5, -8, top=21.5)
    rng(-10.8, 0.0, -44, -12, 16.8, 18.8)
    rng(6.3, 38.2, -53.2, -41.6, 9.0, 12.8)
    rng(37.6, 49.1, -53.8, -2)
    rng(49.1, 83.4, -53.2, -41.4, 9.0, 12.8)
    rng(83.0, 95.0, -53.6, -12)
    # The covered court with the carriage museum.
    rng(0.0, 38.0, -41.6, -13.1, 8.0, 13.2, 'hipped')
    # The north service range, with its bent end.
    rng(95.0, 128.7, -53.6, -39.0, 11.0, 16.0)
    add([(120.2, -53.6), (120.7, -66.4), (129.6, -73.7), (134.7, -68.1), (128.7, -62.5), (128.2, -53.6)], 11.0, 11.6, '')
    # The long range at the back of the first courts, from the left pavilion of the entrance to the garden.
    rng(-76, 96, -15.4, -3.2, 18.2, 21.0)
    # The two pavilions on the square, each with a pediment to the front.
    rng(-86.2, -72.0, -21.6, 1.5, 19.6, 22.2, 'hipped')
    rng(-86.2, -72.0, 42.5, 65.4, 19.6, 22.2, 'hipped')
    for o0, o1 in ((-16.4, -2.8), (47.0, 61.5)):
        q = h.part(s.box(-87.4, -76.0, o0, o1), 0, 21.8, 2.8, 'gabled')
        q[6] = 1
        p.append(q)
    # The colonnade that closes the Cour d'Honneur, and its gate.
    p.append(h.part(s.box(-81.7, -76.4, 1.4, 42.6), 5.0, 6.4))
    p.append(h.part(s.box(-83.0, -75.8, 18.0, 27.0), 5.0, 7.6))
    for o in (3.5, 7.0, 10.5, 14.0, 17.8, 26.8, 30.2, 33.6, 37.0, 40.5):
        p.append(h.part(s.box(-81.5, -76.6, o - 0.6, o + 0.6), 0, 5.0))
    # The south range of the court and the body between the court and the garden.
    rng(-78, -8, 47.5, 59.5, 18.2, 20.8)
    rng(-10.2, -1.0, -4, 60, 18.4, 21.8)
    add([(-1.0, -4.0), (17.0, -4.0), (17.0, 15.2), (15.4, 32.1), (11.4, 41.0), (-1.0, 41.0)], 18.0, 20.2, 'hipped')
    p.append(h.part(s.box(4.0, 12.5, 1.5, 6.0), 19.0, 25.0, 1.5, 'hipped'))
    rng(38.3, 49.0, -4, 24, 18.2, 21.0)
    # The garden front, a straight line of two hundred metres: south end, middle with its advanced ends, north end.
    add([(-76.2, 61.5), (-62.1, 92.7), (-51.5, 86.6), (-61.6, 71.9), (-64.8, 58.0)], 18.6, 21.8)
    add([(-62.1, 92.7), (-9.4, 63.6), (-15.6, 50.5), (-61.6, 71.9)], 18.6, 21.6)
    add([(-46.0, 58.0), (-46.0, 64.0), (-15.0, 52.0), (-15.0, 47.5)], 18.2, 19.6, '')
    add([(-9.4, 71.1), (58.4, 30.9), (50.5, 17.6), (11.4, 40.4), (-10.0, 47.4), (-16.5, 58.0)], 18.8, 22.0)
    add([(54.2, 23.5), (102.6, -6.4), (95.0, -19.5), (49.0, 9.4)], 18.6, 21.8)
    # The pedimented portico in the middle of the garden front.
    w = ((46.8 - 0.6) ** 2 + (36.2 - 63.7) ** 2) ** 0.5
    ua, uo = (46.8 - 0.6) / w, (36.2 - 63.7) / w
    ca, co = 24.5, 49.6
    q = h.part(s.ring([(ca - 8 * ua + 1.6 * -uo, co - 8 * uo + 1.6 * ua), (ca + 8 * ua + 1.6 * -uo, co + 8 * uo + 1.6 * ua),
                       (ca + 8 * ua + 9 * uo, co + 8 * uo - 9 * ua), (ca - 8 * ua + 9 * uo, co - 8 * uo - 9 * ua)]), 0, 22.4, 3.6, 'gabled')
    q[6] = 1
    p.append(q)

    outline = s.ring([(-81.2, -53.9), (120.2, -53.5), (120.7, -66.4), (129.6, -73.7), (134.7, -68.1), (128.7, -62.5),
                      (129.1, -38.7), (95.3, -39.0), (94.9, -20.5), (102.6, -6.4), (54.2, 23.5), (58.4, 30.9), (-9.4, 71.1),
                      (-13.9, 63.8), (-62.1, 92.7), (-76.2, 65.3), (-87.3, 65.4), (-87.3, 42.6), (-81.7, 42.6), (-81.7, 1.4),
                      (-87.4, 1.4), (-87.4, -21.6), (-81.7, -21.7)])
    # Its mark: the entrance on the square, two pedimented pavilions and the colonnade between them.
    mark = ['...........',
            '.#.......#.',
            '###.....###',
            '###########',
            '###.....###',
            '#.#.....#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # From the square, looking north-east through the colonnade into the Cour d'Honneur.
    return {'o': [outline], 'p': p, 'v': 50, 'g': mark}
