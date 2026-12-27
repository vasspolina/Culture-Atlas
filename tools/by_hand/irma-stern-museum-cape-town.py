"""Irma Stern Museum, Cape Town: The Firs, the painter's house on Cecil Road, Rosebank.

A white two-storey house on a T: a north-south range under a dark tiled roof, crossed at its south end by a gabled
front with a flat-roofed room pushed out at its corner. Single-storey wings under tin roofs run north and west of it,
one with a white parapet gable on the garden, and a low range follows the street wall round a planted court.

Measured: the plan of every roof, on Esri's aerial photograph (about 5 cm a pixel, set on the pin; the street falls
where OpenStreetMap has it). OpenStreetMap's own outline is a computer tracing and leaves half of it out.
Seen in photographs: the garden side (Flickr) and the entrance front (South African History Online).
Estimated: all the heights, from doors and storeys in those photographs; and the size of the flat-roofed room, which
trees hide from above.

`along` runs north; `out` runs east, both from the pin.
"""


def draw(h):
    s = h.site(0, -33.9528616, 18.469505)
    part = h.part
    b = lambda e0, e1, n0, n1: s.box(n0, n1, e0, e1)
    q = lambda *pts: s.ring([(n, e) for e, n in pts])
    gable = part(b(7.4, 7.9, 6.2, 12.6), 0, 6.0, 2.5, 'gabled')
    gable[6] = 1    # its ridge runs across this thin slice of wall
    street = [(-20.0, 18.4), (-5.4, 17.8), (-5.7, 13.2), (-15.3, 13.3), (-16.3, 1.6), (-21.1, 1.7)]
    p = [
        # The two-storey house: the long range, the gabled front across its south end, the chimney.
        part(b(-2.2, 5.2, -5.0, 7.6), 0, 8.7, 3.0, 'gabled'),
        part(b(-3.9, 7.8, -8.2, -2.2), 0, 8.8, 3.0, 'gabled'),
        part(b(0.9, 2.3, 6.4, 7.4), 6.0, 10.0),
        # The flat-roofed room at the corner of the front.
        part(b(3.9, 9.5, -13.2, -7.5), 0, 4.2),
        # The veranda on the garden, the tin-roofed additions on the court.
        part(b(5.2, 7.8, -2.2, 6.3), 0, 3.0),
        part(b(-4.5, -2.2, 1.8, 6.6), 0, 3.0),
        part(b(-8.4, -1.0, -2.6, 1.8), 0, 5.7),
        part(b(-8.3, -3.9, -7.3, -2.6), 0, 3.8),
        part(b(-11.8, -8.4, -7.1, 0.1), 0, 2.8),
        # The single-storey wings, with the parapet gable on the garden.
        part(b(-11.4, 7.4, 6.5, 12.6), 0, 5.3, 1.8, 'gabled'),
        gable,
        part(b(-5.0, 1.2, 12.0, 20.9), 0, 5.2, 1.7, 'gabled'),
        # The range along the street and its wall, the low shed and the outbuilding.
        part(q(*street), 0, 3.4),
        part(q((-20.0, 18.4), (-19.6, 18.4), (-20.7, 1.7), (-21.1, 1.7)), 3.4, 3.9),
        part(b(-15.3, -10.2, 18.0, 20.8), 0, 3.0),
        part(q((-21.1, 1.6), (-17.9, 1.5), (-18.4, -9.8), (-22.0, -9.7)), 0, 2.9),
        part(q((-22.0, -9.8), (-19.1, -10.0), (-19.1, -11.2), (-10.2, -11.5), (-10.4, -15.3), (-22.3, -14.8)), 0, 3.0),
    ]
    o = [
        q((-20.0, 18.4), (-15.3, 18.2), (-15.3, 20.8), (-10.2, 20.8), (-10.2, 18.0), (-5.4, 17.8), (-5.0, 17.8), (-5.0, 20.9),
          (1.2, 20.9), (1.2, 12.6), (7.9, 12.6), (7.8, -7.5), (9.5, -7.5), (9.5, -13.2), (3.9, -13.2), (3.9, -8.2), (-3.9, -8.2),
          (-3.9, -7.3), (-8.4, -7.3), (-11.8, -7.1), (-11.8, 0.1), (-8.4, 0.1), (-8.4, 1.8), (-4.5, 1.8), (-4.5, 6.5), (-11.4, 6.5),
          (-11.4, 12.6), (-5.0, 12.6), (-5.7, 13.2), (-15.3, 13.3), (-16.3, 1.6), (-17.9, 1.5), (-18.4, -9.8), (-19.1, -10.0),
          (-19.1, -11.2), (-10.2, -11.5), (-10.4, -15.3), (-22.3, -14.8), (-22.0, -9.7), (-21.1, 1.7)),
    ]
    # Its mark: the gable of the front, the lower range with its chimney.
    mark = ['...#.......',
            '..###....#.',
            '.#####...#.',
            '###########',
            '#.....#####',
            '#.###.#####',
            '#.###.#.#.#',
            '#.....#####',
            '#.###.#...#',
            '#.###.#.#.#',
            '#.....#.#.#']
    # From the garden, at the corner by the front.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
