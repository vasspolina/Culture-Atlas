"""Musee departemental Matisse, Palais Fenelon, Le Cateau-Cambresis: the old palace of the archbishops of Cambrai around a court open to
the street, with modern red brick galleries beside it and the old covered market next door, taken in for the
extension that opened on 22 November 2024 (culture.gouv.fr).

The stone and brick palace closes the court to the north and returns on both sides under slate roofs. East of the court a brick gallery
hangs over a glazed ground floor and joins a brick school-like block with a steep roof on the square; west of it a small stone
pavilion stands beside the market hall, whose stepped gable faces the street. A stone gateway stands between them.

Sources: photographs of the court, garden front, street and market gable (tourism, press, Beaudouin architectes); OpenStreetMap's
and IGN's outlines; IGN's aerial photograph and its photo-matched surface less terrain. Measured, to about a metre: the plan, palace
11.8 m at the eaves and 15.8 m at the ridge, market hall 12.2 and 16 m, brick galleries 9.4 m, block on the square 10.3 and 15.1 m,
stone pavilion 9.7 and 13.6 m, gateway 7.7 m. Estimated: the stepped gable's height, the garden front's attic, the overhang of the
brick gallery. Left out: chimneys, dormers, railings, roof plant and the houses west of the market.

Frame: h.site(86.6) at 50.1062, 3.5410 (in the court): `along` runs east along the palace, `out` south to the street, in metres.
"""


def draw(h):
    s = h.site(86.6, 50.1062, 3.5410)
    P, b, r = h.part, s.box, s.ring

    def lean(ring, base, top, roof, down):
        q = P(ring, base, top, roof, 'skillion')
        q[5] = down
        return q
    p = [
        # palace
        P(b(-22.9, 19.5, -26.6, -17.4), 0, 11.8),
        P(b(-22.9, 19.5, -26.6, -17.4), 11.8, 15.8, 4, 'hipped'),
        P(b(-11.5, -1.5, -27.3, -25.6), 0, 15),                                     # attic of the garden front
        lean(b(-5.2, 0, -21, -17.2), 11.8, 14, 2.2, 266.6),                          # pediment on the court
        lean(b(0, 5.2, -21, -17.2), 11.8, 14, 2.2, 86.6),
        P(b(-23, -15, -24, -11), 0, 15.7, 3.9, 'hipped'),                            # returns
        P(b(16.6, 23.6, -23, -11.2), 0, 15.1, 4, 'hipped'),
        P(b(13.9, 19.5, -29.8, -20), 0, 15.2, 3.6, 'gabled'),
        # west side of the court: brick link, stone pavilion
        P(b(-23.4, -16.4, -11, 1.8), 0, 10.4),
        P(b(-16.4, -15, -11, 1.8), 0, 7.5),
        P(r([(-23.5, 1.8), (-15, 1.8), (-15.1, 16.3), (-23.5, 11.9)]), 0, 9.7),
        P(r([(-23.5, 1.8), (-15, 1.8), (-15.1, 16.3), (-23.5, 11.9)]), 9.7, 13.6, 3.9, 'hipped'),
        # market hall
        P(r([(-30.9, -29.5), (-24.4, -29.6), (-23, -25.5), (-23.5, 11.9), (-33.9, 6), (-34.3, -11), (-32.7, -20.4)]), 0, 12.2),
        P(r([(-32.9, -26), (-23.8, -26), (-23.8, 3.4), (-34, 3.4)]), 12.2, 16, 3.8, 'hipped'),
        # brick galleries east of the court
        P(b(17.4, 36.1, -11.2, 12), 0, 9.4),
        P(b(15.9, 17.4, -9.8, 11.5), 3.5, 9.6),
        P(b(36.1, 38.1, -11.2, 12), 0, 5.8),
        P(b(23.6, 37.9, -29.8, -11.2), 0, 9.7),
        P(b(19.5, 23.6, -23.2, -11.2), 0, 10.7),
        P(b(35.3, 37.8, -34.8, -29.8), 0, 8),
        # block on the square
        P(r([(12.4, 11.6), (37, 11.8), (35.8, 22.8), (12.1, 22.1)]), 0, 10.3),
        P(r([(12.4, 11.6), (37, 11.8), (35.8, 22.8), (12.1, 22.1)]), 10.3, 15.1, 4.8, 'hipped'),
        # gateway
        P(b(-4.3, -1.6, 19.7, 22), 0, 5.9), P(b(1.8, 4.5, 19.7, 22), 0, 5.9),
        P(b(-4.3, 4.5, 19.7, 22), 5.9, 7.7)]
    # stepped gable of the market, along the slanting street line
    A, B = (-33.9, 6), (-23.5, 11.9)
    n = (.49, -.87)                                                                  # into the building
    for f, z in ((.5, 11.4), (.4, 12.6), (.3, 13.3), (.2, 14), (.1, 14.8)):
        q = [(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t) for t in (.5 - f, .5 + f)]
        p.append(P(r([(q[0][0] - .2 * n[0], q[0][1] - .2 * n[1]), (q[1][0] - .2 * n[0], q[1][1] - .2 * n[1]),
                      (q[1][0] + .7 * n[0], q[1][1] + .7 * n[1]), (q[0][0] + .7 * n[0], q[0][1] + .7 * n[1])]), 0, z))
    o = [(-30.9, -29.5), (-24.4, -29.6), (-22.9, -26.6), (-11.5, -26.6), (-11.5, -27.3), (-1.5, -27.3), (-1.5, -26.6), (13.9, -26.6), (13.9, -29.8), (19.5, -29.8), (19.5, -23.2),
         (23.6, -23.2), (23.6, -29.8), (35.3, -29.8), (35.3, -34.8), (37.8, -34.8), (38.1, 12), (37, 11.8), (35.8, 22.8), (12.1, 22.1),
         (12.4, 11.6), (15.9, 11.5), (16.6, -17.4), (-15, -17.4), (-15.1, 16.3), (-33.9, 6), (-34.3, -11), (-32.7, -20.4)]
    return {'o': [r(o), b(-4.3, 4.5, 19.7, 22)], 'p': p, 'v': 350, 'g': [
        '.#.......#.',
        '###.....###',
        '####.#.####',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '...#####...',
        '...#...#...',
        '...#...#...']}
