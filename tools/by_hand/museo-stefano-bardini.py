"""Museo Stefano Bardini, Via dei Renai 37 and Piazza de' Mozzi, Florence: the palace the dealer Stefano Bardini made from the former convent of San
Gregorio in and after 1880 (firenzemadeintuscany.com, museologyreviews.ldminstitute.com). A tall front of five bays on the square, a wing back along
Via dei Renai, and in the angle behind them lower rooms with a glazed roof light.

Measured, from Tuscany's open data: the plan (building survey of 2011, four units) and the roofs (2021 1 m surface model). Heights count from the
square before the door, 50.0 m above the sea (the square is level to 0.6 m along the front): roof 22.3 at the front wall and 24.9 along its rear edge;
the wing falls from 24.9 to 21.5 on Via dei Renai; rooms behind 14.5 and 15.5, roof light 18.4, small tiled piece beside it 21.5.
Photographs seen: the front and its north corner (weekendinitaly.com, niceplaces.it, meticulousmeanderings.com by way of an image search,
guardafirenze.com) and an old view with the whole north side (collezionedatiffany.com). No view of the back: it follows the aerial and the
surface model.
Estimated: the exact outline of the roof light.
Left out, as OpenStreetMap maps them as separate buildings and no source seen gives them to the museum: the wing behind the south end of the front (apartments
there, though the survey joins it to the front) and the glass-roofed hall to the east.

Frame: h.site(199.5, 43.7649, 11.25834): `along` runs south with the front, `out` west to the square; the front faces `out`.
"""


def draw(h):
    s = h.site(199.5, 43.7649, 11.25834)

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), 0, high, high - low, 'skillion')
        q[5] = falls
        return q
    return {
        'o': [s.ring([(-19.9, 9.9), (24.8, 10.4), (25.1, .7), (12, .7), (12.5, -8.5), (-7, -8.8), (-7, -11.2), (-13.3, -11.3), (-23.2, -9.3)])],
        'p': [
            lean([(-19.9, 9.9), (24.8, 10.4), (25.1, .7), (4.2, .7), (-9.8, .1)], 24.9, 22.3, 289.5),       # front on the square
            lean([(-19.9, 9.9), (-9.8, .1), (-11.8, -11.2), (-13.3, -11.3), (-23.2, -9.3)], 24.9, 21.5, 11),   # wing on Via dei Renai
            h.part(s.ring([(-9.8, .1), (4.2, .7), (3.4, -8.7), (-7, -8.8), (-7, -11.2), (-11.8, -11.2)]), 0, 15.5),
            h.part(s.box(-6, -1.5, -4, .2), 15.5, 18.4),                                                      # roof light
            h.part(s.ring([(3.9, -2.7), (12.7, -2.8), (12.5, -8.5), (3.4, -8.7)]), 0, 14.5),
            h.part(s.ring([(4.2, .7), (12, .7), (11.7, -2.8), (3.9, -2.7)]), 0, 21.5),
        ],
        'v': 142,
        'g': ['###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#####.#####'],
    }
