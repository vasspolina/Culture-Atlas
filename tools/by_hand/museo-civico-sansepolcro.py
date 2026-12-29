"""Museo Civico di Sansepolcro, in the old Palazzo della Residenza: a group of joined houses at the corner of Via Aggiunti and Via Matteotti. The stone
palace with its small tower stands at the corner; the low range with the museum's door runs along Via Aggiunti; the hall with the double stair faces Via
Matteotti; a terrace on the vault of the Arco della Pesa, with a thin arch above its street side, reaches the next palace, which is not the museum's.

Measured, from Tuscany's open data: the walls and eaves (building survey of 2005; the 2019 and 2022 aerials agree) and the roofs (2021 1 m surface model),
counted from the paving at the corner, 331.2 m above the sea: palace eaves 14.4, ridge 16.8, tower 19.9; range on Via Aggiunti 7.9 and 9.1; stair hall
10.0, ridge 10.7; low bay beside it 8.3 to 11.
Scaled from photographs against those heights: the terrace (8.2), its vault (crown about 7.5), the thin arch (13.9), the stair's landing (2.7) and size.
Taken as the museum's: every unit of the survey between the two streets and the alley behind; the museum's site names the palace, the pawn house joined to
it and the terrace, but gives no plan. The arches are drawn square, and
stand at the far side on two thin piers in place of the next palace's wall; the small roofs over the court as flat blocks.

`along` runs north-east to Via Aggiunti (bearing 31), `out` south-east to Via Matteotti.
"""


def draw(h):
    s = h.site(31, 43.571547, 12.141497)
    r, b, part = s.ring, s.box, h.part

    def lean(ring, base, high, low, falls):
        q = part(r(ring), base, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    UP, DOWN, FRONT, BACK = 31, 211, 121, 301
    # palace at the corner, with its tower
    p = [part(r([(-1.2, 2.6), (-.6, 19.1), (-19, 18.7), (-20.6, 3.3)]), 0, 14.4),
         lean([(-10, 2), (-9.3, 19.2), (.2, 19.4), (-.4, 1.9)], 14.4, 16.8, 14.4, UP),
         lean([(-10, 2), (-9.3, 19.2), (-19.8, 18.9), (-21.4, 2.6)], 14.4, 16.8, 14.4, DOWN),
         part(b(-10.7, -6.2, 15, 19.7), 0, 19), part(b(-11.2, -5.7, 14.5, 20.2), 19, 19.9, .9, 'pyramidal')]
    # range on Via Aggiunti
    p += [part(r([(-2.2, -25), (-1.2, 2.6), (-10.6, 3), (-13, -24.1)]), 0, 7.9),
          lean([(-6.9, -25), (-5.7, 2.7), (-.5, 2.6), (-1.5, -25.2)], 7.9, 9.1, 7.9, UP),
          lean([(-6.9, -25), (-5.7, 2.7), (-10.8, 2.9), (-13.2, -24.3)], 7.9, 9.1, 7.9, DOWN)]
    # behind it, round the roofed court
    p += [part(r([(-13, -24.1), (-12.4, -15.7), (-23.4, -15.7), (-23.5, -24.2)]), 0, 7),
          lean([(-13, -20), (-23.5, -20), (-23.5, -24.4), (-13, -24.3)], 7, 8.1, 7, BACK),
          lean([(-13, -20), (-23.5, -20), (-23.4, -15.5), (-12.4, -15.5)], 7, 8.1, 7, FRONT),
          part(r([(-20.4, -15.7), (-12.4, -15.7), (-11.8, -9), (-20.4, -9)]), 0, 5.6),
          part(r([(-20.4, -9), (-11.8, -9), (-10.6, 3), (-20.6, 3.3)]), 0, 7.3),
          part(r([(-20.4, -15.7), (-20.6, 3.3), (-25.1, 3.4), (-23.4, -13)]), 0, 7.7)]
    # stair hall on Via Matteotti, its front wall carried up straight
    p += [part(r([(-33.8, -24.2), (-23.5, -24.2), (-23.4, -13.1), (-25.1, 3.4), (-26.2, 14.5), (-24, 14.4), (-24, 19), (-36.8, 19)]), 0, 9.7),
          lean([(-28.7, -24.4), (-29.8, 19), (-37.4, 19), (-34.4, -24.4)], 9.7, 10.7, 9.7, DOWN),
          lean([(-28.7, -24.4), (-29.8, 19), (-24, 19), (-25.4, 14.4), (-24.5, 3.4), (-22.8, -13.1), (-22.9, -24.4)], 9.7, 10.7, 9.7, UP),
          part(r([(-36.9, 19), (-24, 19), (-24, 19.4), (-36.9, 20)]), 0, 10.5), lean([(-37.5, 18.6), (-23.8, 18.4), (-23.8, 20.2), (-37.5, 20.8)], 10.5, 10.9, 10.5, FRONT)]
    # low bay between hall and palace
    p += [part(r([(-20.6, 3.3), (-19, 18.8), (-24, 19.3), (-24, 14.4), (-26.2, 14.5), (-25.1, 3.4)]), 0, 8.3),
          lean([(-19.8, 9), (-18.9, 19.6), (-24, 19.9), (-24, 14.4), (-26.2, 14.5), (-25.7, 9)], 8.3, 11, 8.3, FRONT),
          lean([(-19.8, 9), (-25.7, 9), (-25.1, 3.2), (-20.7, 3.1)], 8.3, 11, 9.2, BACK)]
    # double stair
    p += [part(b(-33.6, -29.8, 19.6, 21.9), 0, 2.7)]
    for i in range(4):
        z = round(2.7 - (i + 1) * .54, 2)
        p += [part(b(-29.8 + i * .9, -28.9 + i * .9, 20.3, 21.9), 0, z), part(b(-34.5 - i * .9, -33.6 - i * .9, 20.3, 21.9), 0, z)]
    # Arco della Pesa: vault, terrace, thin arch
    p += [part(b(-14, -.8, 19, 25), 7.5, 8.2), part(b(-14, -.8, 19, 20.1), 6, 7.5), part(b(-14, -.8, 23.9, 25), 6, 7.5), part(b(-14, -13.2, 24.6, 25), 0, 6), part(b(-1.6, -.8, 24.6, 25), 0, 6),
          part(b(-1.9, -1, 19, 25), 13, 13.9), part(b(-1.9, -1, 19, 19.9), 11.3, 13), part(b(-1.9, -1, 24.1, 25), 11.3, 13), part(b(-1.9, -1, 24.6, 25), 8.2, 11.3)]
    o = [(-2.2, -25), (-1.2, 2.6), (-.6, 19.1), (-.8, 25), (-14, 25), (-14, 19), (-24, 19.4), (-29, 19.8), (-29, 21.9), (-34, 21.9), (-34, 20), (-36.9, 20), (-33.8, -24.2)]
    return {'o': [r(o)], 'p': p, 'v': 262,
            'g': ['....##.....',
                  '....##.....',
                  '..#######..',
                  '..#######..',
                  '..#.##.#...',
                  '###########',
                  '###########',
                  '#.#####.#.#',
                  '#.#####.###',
                  '#.#####.#.#',
                  '#.#####.#.#']}
