"""Pinacoteca e Museo Civico, Volterra: Palazzo Minucci-Solaini (late 15th century, by tradition designed by Antonio da
Sangallo the Elder), a tall palace front on Via dei Sarti with a lower building round a small arcaded court behind it.

Plan: Regione Toscana's building survey of 2010, which agrees with OpenStreetMap's outline of the museum to about a metre.
Heights, above the street in front: the survey's eaves (18.6 m for the palace front, 14.9 m for the court building) and the
region's 1 m surface model of 2021: the front's ridge 20.3 m, hipped at the west corner; the roofs round the court fall
inward from 14.9 to 13.8 m; the west wing's ridge 15.6 m. Photographs seen: the front and its west corner under deep
wooden eaves, from both ends of the street, and the court with its columns (Flickr, volterratur.it, Urbipedia, Ciao
Italia); the region's aerial shows the roofs. The surface model blurs the court, whose size is the survey's. Estimated:
the reach of the eaves (1 m). The street falls gently to the west and the ground falls away behind; it is drawn level.
The alabaster museum next door shares the ticket; the lower houses on both sides are left out.
`along` runs east on the front; `out` runs south, to the street.
"""


def draw(h):
    s = h.site(80.6, 43.402926, 10.859477)
    part = h.part
    E, S, W, N = 80.6, 170.6, 260.6, 350.6

    def slope(pts, base, top, roof, down):
        return [[s.ring(pts)], base, top, roof, 'skillion', down, 0]
    front = s.ring([(-7.2, 4.2), (9.6, 4), (9.5, 18.8), (-5.9, 19.7)])
    outer = s.ring([(-16.5, -29.1), (-11.2, -30.1), (-8.4, -12.9), (9.5, -13.3), (9.3, .3), (9.6, 4), (-7.2, 4.2),
                    (-8.2, 4.2), (-8.5, -.9), (-13.8, -.6), (-15.3, -13.6)])
    court = s.ring([(-2.6, -.7), (3.7, -.9), (3.5, -7.3), (-2.8, -7)])
    p = [[[outer, court], 0, 13.8, 0, '', None, 0],
         part(front, 0, 18.4),
         # the palace roof: ridge along the street, hipped at the west corner
         slope([(-8.2, 3.2), (9.6, 3), (9.6, 11.4), (.6, 11.6)], 18.3, 20.3, 1.8, N),
         slope([(.6, 11.6), (9.6, 11.4), (9.5, 19.8), (-6.8, 20.7)], 18.3, 20.3, 1.8, S),
         slope([(-8.2, 3.2), (.6, 11.6), (-6.8, 20.7)], 18.3, 20.3, 1.8, W + 4),
         # round the court, all falling inward
         slope([(-8.4, -12.9), (9.5, -13.3), (3.5, -7.3), (-2.8, -7)], 13.7, 14.9, 1.1, S),
         slope([(9.5, -13.3), (9.4, 4), (3.7, -.9), (3.5, -7.3)], 13.7, 14.9, 1.1, W),
         slope([(9.4, 4), (-8.2, 4.2), (-2.6, -.7), (3.7, -.9)], 13.7, 14.9, 1.1, N),
         slope([(-8.2, 4.2), (-8.4, -12.9), (-2.8, -7), (-2.6, -.7)], 13.7, 14.9, 1.1, E),
         # the west wing
         part(s.ring([(-16.5, -29.1), (-11.2, -30.1), (-8.4, -12.9), (-15.3, -13.6)]), 13.7, 15.3, 1, 'gabled'),
         part(s.ring([(-15.3, -13.6), (-8.4, -12.9), (-8.5, -.9), (-13.8, -.6)]), 13.7, 15.6, 1.1, 'gabled')]
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.####.####.',
            '.####.####.']
    # Seen from the street, looking north-north-east at the front and its west corner.
    return {'o': [outer, front], 'p': p, 'v': 20, 'g': mark}
