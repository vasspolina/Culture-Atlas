"""National Gallery of Slovenia, Ljubljana: the Narodni dom (Frantisek Skabrout, 1896) on the south, Edvard Ravnikar's
extension (1993) on the north, and the glass entrance hall between them (Sadar + Vuga, 2001).

Plan: OpenStreetMap's outline and parts, a corner at a time; satellite imagery shows the same roofs. Heights are
estimates, no published figure was found: read off photographs (culture.gov.si, "National Gallery of Slovenia 2006
Exterior", Bojan Salaj; the hall's street sides at archiweb.cz) with the mapped widths as the scale. That gives the side
wings about 13.5 m, the front pavilion's cornice 17 m and its copper roof about 21.5 m, the glass hall 12 m and
Ravnikar's walls 14.5 m. `along` runs from the front on the south to the north, `out` runs east.
"""


def draw(h):
    s = h.site(16, 46.0540237, 14.5002606)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    # The Narodni dom. The front pavilion: walls to the cornice, a curb roof and the railed platform on it.
    box(-70.5, -57, -10.3, 6.5, 0, 16.2)
    box(-71, -56.6, -10.8, 7, 16.2, 17)
    box(-69.6, -61.5, -8.9, 5.2, 17, 19.6)
    box(-68.7, -62.4, -8, 4.3, 19.6, 21)
    box(-67.7, -63.4, -7, 3.3, 21, 21.8)
    # The tall middle range with its hipped roof, and the lower wings on both sides with their corner blocks.
    box(-57, -12.4, -9.8, 7.3, 0, 19.5, 3.3, 'hipped')
    for sign in (1, -1):
        def side(a0, a1, o0, o1, *r):
            # the plan is symmetrical about out = -1.6
            box(a0, a1, *sorted((-1.6 + sign * o0, -1.6 + sign * o1)), *r)
        side(-61.4, -16, 8.4, 14.9, 0, 13.5)
        side(-68.7, -61.2, 8.4, 15.9, 0, 15.2, 1.7, 'pyramidal')
        side(-47.6, -37, 8.4, 17.4, 0, 15.2, 1.7, 'hipped')
        side(-23.5, -15.8, 8.4, 16, 0, 15.2, 1.7, 'pyramidal')
    # The glass hall: the high box, the lower box on Presernova and the low glass strip on the east.
    box(-14, 21, -9.6, 11, 0, 12)
    add([(-12, -14.3), (9.5, -13.8), (9.4, -9.6), (-12.1, -9.8)], 0, 11.2)
    box(-15.8, 20.7, 11, 13.9, 0, 7.3)
    # Ravnikar's extension: the block, the loggias that stand out from its upper walls, the glass roofs.
    add([(21.1, -15.7), (24.7, -15.7), (24.8, -18.2), (57.1, -17.4), (56.4, 18.9), (23.7, 18.5), (23.8, 16.1), (20.5, 16)], 0, 14.5)
    for a0, a1, o0, o1 in ((24.8, 31.7, -19.5, -18), (45.7, 55.8, -19.1, -17.6), (23.7, 31, 18.4, 19.8), (45.1, 54.8, 18.7, 20.2),
                           (56.4, 57.7, 10.8, 17.8), (57, 58.3, -16.2, -9.1)):
        box(a0, a1, o0, o1, 7, 14.5)
    add([(55.8, -16.2), (54.9, 17.7), (43.4, 17.4), (44.3, -16.5)], 14.5, 17, 2.5, 'hipped')
    for a0, a1, o0, o1 in ((29, 41.2, 10.4, 17.2), (29.5, 41.7, -16.5, -9.7), (22, 26.8, 10.2, 14.7), (22.8, 27.4, -14.4, -10)):
        box(a0, a1, o0, o1, 14.5, 16.2, 1.7, 'hipped')
    o = s.ring([(-68.4, -17.8), (-68.5, -10.4), (-70.4, -10.5), (-70.8, 6.5), (-68.9, 6.5), (-69.1, 13.9), (-61.4, 14.1), (-61.4, 13.2),
                (-48, 13.5), (-48, 15.8), (-37.5, 16), (-37.4, 13.7), (-23.9, 14.1), (-23.9, 14.9), (-16.2, 15.1), (-16.2, 13.8),
                (20.6, 14.3), (20.5, 16), (23.8, 16.1), (23.7, 19.5), (30.9, 19.8), (31, 18.5), (45.1, 18.8), (45.1, 20), (54.8, 20.3),
                (54.8, 19), (57.6, 17.8), (57.7, 10.8), (56.5, 10.7), (56.9, -9), (58.2, -9.1), (58.4, -16.2), (57.1, -16.3), (57.1, -17.6),
                (55.8, -18.8), (45.7, -19.1), (45.7, -17.9), (31.7, -18.2), (31.7, -19.3), (24.8, -19.5), (24.7, -15.7), (21.2, -15.8),
                (21.1, -9.5), (9.4, -9.7), (9.5, -13.8), (-12, -14.3), (-12.1, -12.5), (-15.5, -12.5), (-15.4, -16.7), (-23.1, -16.9),
                (-23.1, -15.9), (-36.7, -16.2), (-36.7, -18.4), (-47.3, -18.6), (-47.4, -16.4), (-60.8, -16.7), (-60.8, -17.6)])
    # Its mark: the front pavilion under its curb roof, between the lower wings.
    mark = ['...#####...',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # Seen from the park in front, looking north at the Narodni dom, a little from its right.
    return {'o': [o], 'p': p, 'v': 2, 'g': mark}
