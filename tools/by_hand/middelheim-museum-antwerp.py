"""Middelheim Museum, Antwerp: Middelheim castle on its moated island, at 63 Middelheimlaan.

The museum is a sculpture park with small buildings hundreds of metres apart (the Braem pavilion 300 m to the south, Het
Huis 260 m to the north-west). Only the castle, the house at its centre that holds the cafe, is drawn, with the gloriette
on the moat, the round bar on the terrace and the terrace itself. The pin stands on the outbuilding at number 61, 60 m
north-east of it, which is not drawn.

Measured: plan from OpenStreetMap; heights from the 1 m surface model of Flanders (DHMV II), above the water of the moat
(13 m above sea level): terrace 2 m, castle eaves about 12 m, roof 15 m, chimneys 18 m, bar 5.5 m. Estimated from the
photographs of the Flemish heritage inventory (front over the moat, north side): the pediment, the dormers, the gloriette
(trees hide it from the surface model). `along` runs east-north-east with the front, `out` to the south-south-east, the
side of the pediment and the terrace; the origin is 51.1811, 4.4129.
"""
import math


def draw(h):
    s = h.site(69, 51.1811, 4.4129)
    p = []

    def b(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # The terrace: a straight back along the castle and a round front over the water.
    t = [(-25.5, -4.5), (0.8, -4.5), (0.8, 22)]
    t += [(-12.6 + 13.4 * math.cos(math.radians(d)), 24 + 13.8 * math.sin(math.radians(d))) for d in range(0, 181, 15)]
    t += [(-27, 20)]
    terrace = s.ring(t)
    p.append(h.part(terrace, 0, 2))
    # The house: two tall floors, cornice, and a roof that slopes on four sides to a sunken middle.
    a0, a1, o0, o1 = -23.4, -4.0, -3.8, 10.9
    b(a0, a1, o0, o1, 0, 11.6)
    b(a0 - .5, a1 + .5, o0 - .5, o1 + .5, 11.6, 12.2)
    for i in range(5):
        k = .3 + .8 * i
        b(a0 + k, a1 - k, o0 + k, o1 - k, 12.2 + .55 * i, 12.75 + .55 * i)
    # Its four chimneys, the pediment over the middle of the front, and the dormers.
    for a in (-19.2, -7.9):
        for o in (0.2, 6.6):
            b(a - .6, a + .6, o - .6, o + .6, 12.2, 17.4)
            b(a - .3, a + .3, o - .3, o + .3, 17.4, 18.6)
    for i in range(4):
        w = 3.7 * (1 - i / 4)
        b(-13.7 - w, -13.7 + w, 8, 11.2, 12.2 + .6 * i, 12.8 + .6 * i)
    for a in (-17.2, -12.6, -7.8):
        b(a - .8, a + .8, -2.9, -.4, 12.2, 14.4)
    # The round bar on the terrace, and the gloriette on the west bank.
    p.append(h.part(s.ring([(-26.6, 19.2), (-23.7, 16.8), (-20.3, 16.9), (-17.7, 19), (-16.5, 23.6), (-17.2, 27), (-18.9, 29.9), (-22.7, 30.5),
                            (-25.5, 29.5), (-27, 24.3)]), 2, 5.5))
    g = (-46.6, -41.1, -17.5, -13.2)
    b(*g, 0, 5.8)
    b(g[0] - .3, g[1] + .3, g[2] - .3, g[3] + .3, 5.8, 7.8, 1.6, 'pyramidal')
    # Its mark: the front over the round terrace wall, with the pediment and two chimneys.
    mark = ['.#.......#.',
            '.#...#...#.',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '###########']
    # Seen over the moat from the south-south-east.
    return {'o': [terrace, s.box(*g)], 'p': p, 'v': 339, 'g': mark}
