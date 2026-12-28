"""Pinacoteca Civica, Teramo: the pavilion on Viale Bovio at the edge of the Villa Comunale garden.

A long low building of two storeys: a projecting middle block of three bays with a hipped tile roof, and two slightly
lower, slightly set-back wings of blind panels with their own hipped roofs. On the garden side a columned porch carries
a balcony before the middle bay.

Measured: the outline and the height of the middle eaves above the ground, 11.4 m, from the building volumes of the
Abruzzo Region's open 1:5,000 survey (sheet 339093); the outline was checked on the region's aerials of 2010 and 2018,
and replaces OpenStreetMap's, which misses the projection to the street.
Estimated from photographs: the wings' eaves (about 0.8 m lower), the roof slopes (about 20 degrees), the porch.
Left out: the ivy, the skylights, the round glass roof in the garden behind.

Frame: `along` runs south-east down Viale Bovio, `out` to the street (south-west).
"""


def draw(h):
    s = h.site(123, 42.66181389, 13.6976)
    p = [
        h.part(s.box(-12.6, 5, -2.2, 4.5), 0, 11.8, 1.2, 'hipped'),
        h.part(s.box(8, 24.6, -2.2, 4.4), 0, 11.8, 1.2, 'hipped'),
        h.part(s.box(-0.5, 13.2, -4.2, 5.7), 0, 13.2, 1.8, 'hipped'),
        h.part(s.box(4.2, 8.6, -6.2, -4.2), 0, 5.6),
    ]
    o = [s.ring([(-12.6, -2.2), (-0.5, -2.2), (-0.5, -4.2), (4.2, -4.2), (4.2, -6.2), (8.6, -6.2), (8.6, -4.2), (13.2, -4.2),
                 (13.2, -2.2), (24.6, -2.2), (24.6, 4.4), (13.2, 4.4), (13.2, 5.7), (-0.5, 5.7), (-0.5, 4.5), (-12.6, 4.5)])]
    return {'o': o, 'p': p, 'v': 33, 'g': [
        '...#####...',
        '###########',
        '###.#.#.###',
        '###########',
        '###.#.#.###',
        '###########']}
