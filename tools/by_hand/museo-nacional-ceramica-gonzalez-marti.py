"""Museo Nacional de Ceramica Gonzalez Marti, Carrer del Poeta Querol 2, Valencia: the palace of the Marques de Dos Aguas.

A three-storey palace round a glazed court, with three square towers standing out of its roof at the corners of the two show
fronts: the north front, which has the carved alabaster portal, and the east front on Poeta Querol. A second glazed court lies
behind, then a two-storey wing to the south street.

Sources: the cadastre's parts (parcel 5927703YJ2752F) and its street photograph of 2014 from the north-east corner; tourism
photographs of both fronts (Comunitat Valenciana) and the museum's own of the portal; IGN's aerial and its lidar of about 2010.
Measured: outline, courts and towers; street eaves 19.6 m, inner edge of the street roofs 21.6 to 22 m, towers 26.5 m (north) and 25.4 m
(south-east), south-east wing 19 m, low south wing 10 m. Estimated: the level of the two glass roofs, which the lidar passes
through. The portal's carving, balconies, statues and tower crests are left out.

Frame: h.site(117) at 39.472694, -0.374722: `along` runs east-south-east along the portal front, `out` south-south-west into the
plot, in metres. The portal front is at out -5.
"""


def draw(h):
    s = h.site(117, 39.472694444, -.374722222)

    def P(pts, base, top, roof=0, shape='', fall=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = fall
        return q
    o = [(-21.7, -.9), (-12.9, -1.6), (-13.1, -5.6), (11.9, -4.1), (13.8, 2.9), (21.1, 28.8), (17.4, 31.8), (21.7, 37.3), (8.1, 47.5), (-3.9, 54.3),
         (-7.8, 45), (-8.8, 45.3), (-10.2, 38.5), (-10.6, 34.3), (-12, 23.2), (-12.6, 18.8), (-20.4, 19.3), (-20.4, 10.5), (-21.4, 10.5)]
    return {'o': [s.ring(o)], 'p': [
        # the three towers
        P([(-13.1, -5.6), (-8.2, -5.4), (-8.4, -.8), (-12.8, -.6)], 0, 26.5),
        P([(6.7, -4.5), (11.9, -4.1), (13.8, 2.9), (6.3, 2.5)], 0, 26.4),
        P([(12.2, 26.8), (19, 21.4), (21.1, 28.8), (17.4, 31.8), (16.6, 32.4)], 0, 25.4),
        # street wings, each roof falling to its street
        P([(-8.2, -5.4), (6.7, -4.5), (6.3, 2.4), (-8.3, 1.7)], 0, 21.6, 2, 'skillion', 27),
        P([(6.3, 2.5), (13.8, 2.9), (19, 21.4), (12.2, 26.8), (10.4, 25.9), (9.2, 18.7), (6.6, 9.7)], 0, 22, 2.4, 'skillion', 102),
        # west side: glazed strip, wing, and the raised rooms behind
        P([(-21.7, -.9), (-14.6, -1.5), (-14.6, 10.4), (-14.5, 15), (-20.2, 15), (-20.4, 10.5), (-21.4, 10.5)], 0, 19.6),
        P([(-20.2, 15), (-14.5, 15), (-14.5, 19), (-20.4, 19.3)], 0, 22.9),
        P([(-14.6, -1.5), (-12.8, -.6), (-8.3, -.8), (-7.5, 18.5), (-14.5, 19)], 0, 22.3, 1.1, 'skillion', 117),
        # first court under its round glass roof, and the rooms round both courts
        P([(-8.3, 1.7), (-3.6, 1.9), (-3.2, 10.1), (6.6, 9.7), (8.4, 16), (2.4, 16), (-7.6, 16.4)], 0, 21.2),
        P([(-3.6, 1.9), (6.3, 2.4), (6.6, 9.7), (-3.2, 10.1)], 0, 17.6),
        P([(1.4 + 4 * x, 6 + 4 * y) for x, y in [(1, 0), (.87, .5), (.5, .87), (0, 1), (-.5, .87), (-.87, .5), (-1, 0), (-.87, -.5), (-.5, -.87),
                                               (0, -1), (.5, -.87), (.87, -.5)]], 17.6, 19.8, 1.6, 'cone'),
        P([(1.8, 10), (6.8, 9.9), (9.6, 21), (3.2, 22.4)], 21.2, 24.5, 1.7, 'gabled'),                   # raised hall between the courts
        P([(-7.6, 16.4), (2.4, 16), (3.3, 23.4), (-6.6, 26.4)], 0, 18.6),                                # second court, glazed
        P([(2.4, 16), (8.4, 16), (9.2, 18.7), (10.4, 25.9), (3.3, 23.4)], 0, 21.4),
        P([(-12.6, 18.8), (-7.5, 18.5), (-6.6, 26.4), (3.3, 23.4), (10.4, 25.9), (.1, 28.6), (-11, 31.6), (-12, 23.2)], 0, 21.3),
        P([(.1, 28.6), (10.4, 25.9), (12.2, 26.8), (16.6, 32.4), (9.2, 32.2), (8.5, 30.6), (1.3, 32.8)], 0, 21),
        # south-east wing, and the low wing to the south street
        P([(9.2, 32.2), (16.6, 32.4), (17.4, 31.8), (21.7, 37.3), (8.1, 47.5), (6, 42.7), (12.2, 40.1)], 0, 19.8, 1.3, 'skillion', 153),
        P([(-11, 31.6), (.1, 28.6), (1.3, 32.8), (8.5, 30.6), (12.2, 40.1), (6, 42.7), (8.1, 47.5), (-3.9, 54.3), (-7.8, 45), (-7, 44.7),
           (-8.7, 35.7), (-10.4, 36)], 0, 10.2),
        P([(-10.4, 36), (-8.7, 35.7), (-7, 44.7), (-8.8, 45.3), (-10.2, 38.5)], 0, 5.7)],
        'v': 237, 'g': [
        '....###....',
        '##..###..##',
        '##..###..##',
        '###########',
        '#.#.###.#.#',
        '###########',
        '#.#.###.#.#',
        '#.#.###.#.#',
        '###########',
        '#.#.###.#.#',
        '#######.###']}
