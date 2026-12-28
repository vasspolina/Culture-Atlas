"""The Civic, Stourport-on-Severn: the public hall of the civic centre of 1966 (Andrews and Hazzard, by Wikipedia).

A tall plain brick hall with a flat roof, and a low foyer wrapped round its two outer sides, glazed under a deep band.

Seen: four photographs of the entrance side (the hall's own site, Visit Worcestershire), satellite picture. Measured in the Environment Agency's 1 m
lidar, above the upper car park at the entrance: hall 6.4 m, foyer and side rooms 4.1, west block 5.9. The ground falls about 3 m to the
west, where a lower storey shows; the drawing keeps one ground, the entrance's. The outline is OpenStreetMap's. Left out: the office
wing with the round council chamber that joins the hall on the south-east; it belongs to the same civic centre but has other
users. The ribs on the hall's walls are left out too.

Frame: h.site(34.5) at 52.339608, -2.283288: `along` runs north-north-east to the entrance, `out` east-south-east to the car park, in metres.
"""


def draw(h):
    s = h.site(34.5, 52.339608, -2.283288)
    P, b = h.part, s.box
    p = [P(b(-15, 16, -15.3, -3.2), 0, 6.4), P(b(-15, -9, -28.6, -15.3), 0, 5.9), P(b(-9, 14.9, -28.6, -15.3), 0, 4.1),
         P(b(14.9, 16, -23.5, -15.3), 0, 4.1), P(b(16, 20.9, -23.5, -3.2), 0, 4.1), P(b(-15, 20.9, -3.2, -1.9), 0, 4.1)]
    o = [(-15, -28.6), (14.9, -28.6), (14.9, -23.5), (20.9, -23.5), (20.9, -1.9), (-15, -1.9)]
    return {'o': [s.ring(o)], 'p': p, 'v': 262, 'g': [
        '#######....',
        '#######....',
        '#######....',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
