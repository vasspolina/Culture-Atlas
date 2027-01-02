"""Musee de la Visitation, 4 place de l'Ancien Palais, Moulins: the old Musee du Folklore, a 17th-century front on the square
joined round a narrow court to a 15th-century house on rue des Orfevres (ministry of culture, listed-building record PA00093225).

Which houses: the address point and the listing both fall on one plot of the land register, AP 175, which runs from the
square through to rue des Orfevres. Everything on that plot is drawn and nothing else; the small house on rue des
Orfevres that bites into it (AP 176) and the corner house with the patterned brick (AP 177) belong to others.

From the square, left to right: a two-bay house with a small attic tower behind it, a lower house with a steep roof, the
gap with the museum's gate, and a one-bay brick house under a lean-to roof. Behind: a range with its ridge along the
street, and the tall steep roof of the old house.

Measured: plot and walls from the land register; roof heights and slopes from IGN's LiDAR HD, taken as absolute heights
less the pavement of the square at the gate (219.4 m). Checked on photographs of the front (whichmuseum, brithotel) and
IGN's aerial. Estimated: the gallery that crosses the court and the walls round the court, which the survey blurs.
Left out: chimneys, dormers' windows, the gate, the timber stair and balustrades of the court.

Frame: h.site(355) at 46.566, 3.3321: `along` runs north along the front, `out` east, away from the square.
"""


def draw(h):
    s = h.site(355, 46.566, 3.3321)
    P, r, x = h.part, s.ring, s.box

    def sl(edge, line, low, high):      # a block from the ground up under one sloping roof
        q = s.slope(edge, line, low, high)
        q[1] = 0
        return q
    hip = sl([(-5.1, -1.3), (-.9, -2)], [(-5.2, .8), (-5.2, .8)], 10.1, 12.8)
    hip[0] = [r([(-5.1, -1.3), (-.9, -2), (-5.2, .8)])]
    p = [
        # brick house south of the gate: one roof falling to the court, hipped towards the square
        sl([(-.9, -2), (-.9, 7.9)], [(-5.2, .8), (-5.4, 7.9)], 10.1, 12.8),
        hip,
        P(r([(-5.4, 7.9), (-.9, 7.9), (-.5, 10.8), (-5.6, 10.5)]), 0, 9.9),
        # lower house with the steep front roof
        sl([(1.6, -2.5), (4.9, -3)], [(1.6, -.6), (4.9, -.6)], 8.2, 10.9),
        P(x(1.6, 4.9, -.6, 2.3), 0, 10.9, 1.8, 'gabled'),
        # two-bay house, the attic tower behind it
        sl([(4.9, -3.1), (9.5, -3.1)], [(4.9, 0), (9.5, 0)], 9.1, 11.7),
        P(x(4.9, 7.2, 0, 2.3), 0, 11.1),
        sl([(7.2, -.2), (9.6, -.2)], [(7.2, 1.7), (9.6, 1.7)], 14.4, 16.1),
        sl([(7.2, 5.6), (9.8, 5.6)], [(7.2, 1.7), (9.6, 1.7)], 12.1, 16.1),
        # gallery across the court, and the strip along the north wall
        P(x(1.9, 7.2, 2.3, 6.6), 0, 9.9),
        P(r([(5.6, 5.6), (9.8, 5.6), (9.9, 7.8), (5.6, 7.8)]), 0, 12.3),
        # range behind the court, ridge along the street
        sl([(-.9, 6.6), (5.6, 6.6)], [(.2, 12), (5.6, 12)], 10.5, 14.3),
        sl([(.4, 17.7), (5.6, 17.5)], [(.2, 12), (5.6, 12)], 10.8, 14.3),
        # the tall old house on rue des Orfevres
        sl([(5.6, 7.8), (9.9, 7.8)], [(5.6, 12.3), (10.1, 12.3)], 13.6, 19.4),
        sl([(5.6, 17.5), (10.3, 17.3)], [(5.6, 12.3), (10.1, 12.3)], 12.9, 19.4),
    ]
    outer = [(-4.9, -1.3), (-.9, -2), (-.9, 6.6), (1.9, 6.6), (1.9, 2.3), (1.6, 2.3), (1.6, -2.5), (5.2, -3.1), (9.5, -3.1), (10.2, 15.6),
             (10.3, 17.3), (.3, 17.7), (.1, 10.8), (-5.6, 10.5), (-5.4, 7.9)]
    # steep roof behind, two houses, the gap with the gate, the brick house
    return {'o': [r(outer)], 'p': p, 'v': 85, 'g': [
        '.####......',
        '.#####.....',
        '######.....',
        '####.###...',
        '########...',
        '#.##.###.##',
        '########.##',
        '#.##.#.#.##',
        '########.##',
        '#.##.#.#.##',
        '########.##']}
