"""Galatasaray Museum, in the former Galatasaray post office, İstiklal Caddesi 90: a 19th-century stone house of four
storeys, five arches wide, with a bay and balconies in the middle and a medallion over the cornice.

Sources: two Flickr photographs of the front on Galatasaray Square, a night photograph from the south-west, four dated
Esri satellite pictures (one shows the row of fronts from the south) and OpenStreetMap's outlines. It is the second house
from the Hamalbaşı corner, beside the cream corner building in the photographs.
Measured: the front (12 m) and the plan of the roofs. OpenStreetMap cuts the rear differently, so the line between this
house and its neighbour behind the front block is read from the satellite pictures. Estimated: every height, from the
doors and storeys in the photographs (cornice 19.5 m, medallion 22 m) and the rear block (15 m).

`along` runs up İstiklal (bearing 64.3) from the front's west corner, `out` runs into the street; the house has out < 0.
"""


def draw(h):
    s = h.site(64.3, 41.03376 - 11.5 / 111320, 28.97749 - 6.9 / 83970.0)
    P, b, r = h.part, s.box, s.ring
    p = [
        P(r([(0, 0), (12, 0), (12.35, -4.6), (1.1, -4.6)]), 0, 19.2),
        P(r([(1.1, -4.6), (12.35, -4.6), (12.9, -10), (2.3, -10)]), 0, 20.6, 2.2, 'hipped'),
        # the rear, lower, with its skylights
        P(r([(2.3, -10), (12.9, -10), (14.2, -23.7), (4.9, -23.1)]), 0, 15.0),
        P(b(5.2, 8.0, -21.5, -15.5), 15.0, 16.0), P(b(9.4, 12.2, -21.5, -15.5), 15.0, 16.0),
        # piers between the five arches
        P(b(0, 0.7, 0, 0.35), 0, 5.6), P(b(2.3, 2.8, 0, 0.35), 0, 5.6), P(b(4.4, 4.9, 0, 0.35), 0, 5.6),
        P(b(7.1, 7.6, 0, 0.35), 0, 5.6), P(b(9.2, 9.7, 0, 0.35), 0, 5.6), P(b(11.3, 12, 0, 0.35), 0, 5.6),
        # first-floor balcony, the bay over the door and the balcony on it
        P(b(0, 12, 0, 0.6), 5.6, 7.0),
        P(b(4.0, 8.0, 0, 1.3), 5.8, 10.6),
        P(b(3.8, 8.2, 0, 1.5), 10.6, 11.7),
        P(b(0, 12, 0, 0.35), 10.6, 11.0),
        P(b(0, 12, 0, 0.35), 14.8, 15.2),
        # pilasters
        P(b(0, 0.6, 0, 0.3), 7.0, 18.8), P(b(3.4, 4.0, 0, 0.3), 7.0, 18.8), P(b(8.0, 8.6, 0, 0.3), 7.0, 18.8),
        P(b(11.4, 12, 0, 0.3), 7.0, 18.8),
        # cornice, medallion and chimney
        P(b(-0.2, 12.2, -0.4, 0.7), 18.8, 19.6),
        P(b(4.4, 7.6, -0.4, 0.2), 19.6, 20.5), P(b(5.0, 7.0, -0.4, 0.2), 20.5, 21.6), P(b(5.5, 6.5, -0.4, 0.2), 21.6, 22.0),
        P(b(2.6, 3.8, -3.6, -2.6), 19.2, 21.6),
    ]
    o = [r([(0, 0), (12, 0), (12.9, -10), (14.2, -23.7), (4.9, -23.1), (2.3, -10)])]
    g = ['....###....',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.###.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#']
    return {'o': o, 'p': p, 'v': 318, 'g': g}
