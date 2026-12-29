"""Museo Nacional de Artes Escenicas, Almagro, in the old palace of the masters of Calatrava, restored as the theatre museum between
1994 and 2001 (the museum's site) and reworked since by Donaire Milans Arquitectos (metalocus.es).

A long two-storey range of ochre plaster runs along Calle Gran Maestre to a square tower on the corner. A lower range turns the corner
along the square; behind them lie the cloister, two storeys of galleries on brick arches round a square court, and north of it a
deeper block with a glass pyramid over its middle hall.

Sources: photographs of the corner, both fronts and the court (press, tourism, festivaldealmagro.com); the Catastro's outline and
court; IGN's aerial photograph and lidar heights. Measured, to about a metre: the plan, tower 13.8 m, street range 11.5 m at the
ridge, ranges round the court 9.4 to 10.3 m, north block 10 m. Estimated: eaves, roof slopes, the glass pyramid (newer than the
lidar). Left out: the arches of the court, its canvas awnings, balconies, banners.

Frame: h.site(153.6) at 38.88878, -3.71295: `along` runs south-south-east down the street to the corner, `out` to the street, in metres.
"""


def draw(h):
    s = h.site(153.6, 38.88878, -3.71295)
    P, b, r = h.part, s.box, s.ring

    def lean(ring, base, top, roof, down):
        q = P(ring, base, top, roof, 'skillion')
        q[5] = down
        return q
    p = [
        # range on the street
        P(b(-38.7, 0, .2, 7.3), 0, 10),
        P(b(-38.9, 0, 0, 7.8), 10, 11.5, 1.5, 'gabled'),
        # corner tower
        P(b(0, 6.2, .5, 7.4), 0, 12.6),
        P(b(-.4, 6.6, .1, 7.8), 12.6, 14, 1.4, 'hipped'),
        # north block and its glass pyramid
        P(r([(-38.3, .2), (-38.2, -7.4), (-37.9, -18.9), (-34.2, -18.6), (-23.2, -18), (-20.6, -17.9), (-20.6, .2)]), 0, 10),
        P(b(-35.6, -25.3, -15, -4.2), 10, 10.6),
        P(b(-34.8, -26.1, -14.2, -5), 10.6, 12, 1.4, 'pyramidal'),
        # ranges round the court
        P(b(-20.6, -14.6, -15, .2), 0, 8.2), lean(b(-20.6, -14.6, -15, .2), 8.2, 9.7, 1.5, 153.6),
        P(b(-14.6, .6, -3.8, .2), 0, 8.2), lean(b(-14.6, .6, -3.8, .2), 8.2, 9.4, 1.2, 63.6),
        P(r([(-18.6, -20.6), (5.6, -18.8), (5.6, -14.4), (-18.6, -15.4)]), 0, 8.5),
        P(r([(-18.6, -20.6), (5.6, -18.8), (5.6, -14.4), (-18.6, -15.4)]), 8.5, 10.2, 1.7, 'gabled'),
        P(b(.6, 5.9, -14.6, .5), 0, 8), P(b(.6, 6.3, -14.6, .5), 8, 9.5, 1.5, 'gabled')]
    o = [(6.2, .4), (6.3, 7.4), (-38.9, 7.3), (-38.2, -7.4), (-37.9, -18.9), (-34.2, -18.6), (-23.2, -18), (-18.6, -17.8), (-18.6, -20.6), (5.6, -18.8)]
    q = [(.6, -3.8), (.6, -14.4), (-14.6, -15.2), (-14.6, -3.8)]
    return {'o': [r(o), r(q)], 'p': p, 'v': 15, 'g': [
        '.....###...',
        '....#####..',
        '....#...#..',
        '....#.#.#..',
        '#####.#.#..',
        '#...#...###',
        '#.#.#...#.#',
        '#...#...#.#',
        '#.#.#...#.#',
        '#.#.#...#.#',
        '###########']}
