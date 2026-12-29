"""Oluf Host Museum, Gudhjem: the painter's home, made of two fishermen's houses joined into one (visitdenmark.com and
bolius.dk); a museum since 1998.

A long tiled house stands on the street, on a tall base. A box-shaped studio dormer rises from its street side and
another from its garden side. Behind it two gabled wings reach towards the garden: a broad one to the west, joined by a
short cross roof, and a narrow two-storey one to the east with a low flat annex beside it.

From the map: the outline. From a sharp dated aerial (2016): the ridges, dormers and wings, moved about 1.8 m to fit
the map. Estimated from photographs of the street and garden sides: all heights. Zero is the street at the lower,
western end; the garden's slope is not drawn. Left out: roof windows, the walled yard to the west, the weather vane and
the garden studios.

`along` runs down the street front to the east-south-east (bearing 116), `out` runs back to the garden.
"""


def draw(h):
    s = h.site(116, 55.21371, 14.96657)
    b, part = s.box, h.part
    p = [part(b(-6.95, 10.2, -4.2, 4.2), 0, 8.0, 4.0, 'gabled'),              # the street house
         [[b(-6.0, 0.0, -4.2, 0)], 3.9, 7.7, 1.3, 'skillion', 26, 0],         # the dormer to the street
         [[b(-3.0, 5.8, 0, 4.2)], 3.9, 7.7, 1.3, 'skillion', 206, 0],         # the dormer to the garden
         part(b(-6.9, -3.0, -0.5, 5.2), 0, 7.8, 2.6, 'gabled'),               # the cross roof
         [[b(-10.75, -3.0, 2.6, 11.7)], 0, 8.4, 4.4, 'gabled', None, 1],      # the west wing
         part(b(5.8, 10.4, 0, 8.6), 0, 8.0, 2.4, 'gabled'),                   # the east wing
         part(b(10.4, 13.1, 2.6, 8.6), 0, 2.9)]                               # its annex
    outline = s.ring([(-6.95, -4.2), (10.2, -4.2), (10.2, 0), (10.4, 0), (10.4, 2.6), (13.1, 2.6), (13.1, 8.6), (5.8, 8.6),
                      (5.8, 4.2), (-3.0, 4.2), (-3.0, 11.7), (-10.75, 11.7), (-10.75, 2.6), (-6.95, 2.6)])
    # Its mark: the garden side, the broad roof on the left and the narrow gable on the right.
    mark = ['####.......',
            '#####....#.',
            '#####...###',
            '###########',
            '####...#.##',
            '#.########.',
            '#.##.#.#.#.',
            '########.#.']
    # From the garden.
    return {'o': [outline], 'p': p, 'v': 8, 'g': mark}
