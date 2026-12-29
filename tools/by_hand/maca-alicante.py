"""Museo de Arte Contemporaneo de Alicante (MACA): the Casa de la Asegurada of 1685, the city's oldest civil building, and the museum
built round it by Sol Madridejos and Juan Carlos Sancho (Wikipedia; arquitecturaviva.com).

The old house keeps the corner of the square, three plain stone storeys. The new building wraps its side and back: a stone base set into
the hill, with a notch above the street, a pale glass storey on it with three sunk patios on the east side, and a second glass storey
shaped like a comb with three teeth.

Sources: the west, east and north elevations, with a scale bar, on the museum's own site (maca-alicante.es, La arquitectura del MACA);
photographs of the square front, the street and the roofs from the castle hill; the Catastro's outline; IGN's aerial photograph.
Heights are read off the elevations, to about half a metre, and counted from the square in front: old house 14.2 m, stone base 13.2 m,
glass storeys 17.4 and 21.5 m. The ground climbs 8.5 m to the car park behind, so the north side really stands that much lower out
of the ground. Estimated: the notch in the street front, the depth of the patios and of the gaps in the comb. Left out: the solar
panels, balconies, letters on the wall.

Frame: h.site(71) at 38.34647, -0.4797: `along` runs east-north-east with the street front, `out` south to the square, in metres.
"""


def draw(h):
    s = h.site(71, 38.34647, -0.4797)
    P, b, r = h.part, s.box, s.ring
    old = [(-12.9, 8), (.9, 7.5), (-.2, 24.7), (-13.3, 25.4)]
    p = [
        P(r(old), 0, 14.2),
        # stone base
        P(r([(-10.7, -10), (20.8, -7.7), (21.4, 19.8), (.1, 20.6), (.9, 7.5), (-12.9, 8)]), 0, 13.2),
        P(r([(.1, 20.6), (4.4, 20.4), (4.4, 24.4), (-.2, 24.7)]), 0, 14.1),
        P(r([(4.4, 20.4), (10.5, 20.2), (10.5, 24.1), (4.4, 24.4)]), 0, 10.2),
        P(r([(10.5, 20.2), (21.4, 19.8), (21.6, 23.4), (10.5, 24.1)]), 0, 13.2),
        P(r([(-10.7, -10), (2.3, -9.1), (2.3, 7.5), (-12.9, 8)]), 13.2, 17.4),
        # first glass storey, with the patios
        P(b(2.3, 14.3, -9.2, 16.8), 13.2, 17.4),
        P(b(14.3, 20.8, -8, -4.4), 13.2, 17.4), P(b(14.3, 20.8, .6, 4), 13.2, 17.4),
        P(b(14.3, 20.8, 9.6, 13.4), 13.2, 17.4), P(b(12, 21.2, 18.6, 21.5), 13.2, 17.4),
        P(b(14.3, 15, 16.8, 18.6), 13.2, 17.4),
        P(b(20.3, 20.8, -4.4, .6), 13.2, 17.4), P(b(20.3, 20.8, 4, 9.6), 13.2, 17.4), P(b(20.3, 20.8, 13.4, 18.6), 13.2, 17.4),
        # second glass storey, the comb
        P(b(2.3, 5.8, -9.2, 14.2), 17.4, 21.5),
        P(b(5.8, 12.8, -9.2, -5.4), 17.4, 21.5), P(b(5.8, 12.8, -.3, 3.7), 17.4, 21.5), P(b(5.8, 12.8, 8.8, 14.2), 17.4, 21.5)]
    o = [(-10.7, -10), (20.8, -7.7), (21.6, 23.4), (-.2, 24.7), (-13.3, 25.4), (-12.9, 8)]
    return {'o': [r(o)], 'p': p, 'v': 352, 'g': [
        '.....#####.',
        '.....#...##',
        '######...##',
        '#....######',
        '#.#.#.#....',
        '#.....##...',
        '#.#.#.#.#.#',
        '#.....#.#.#',
        '#..#..#.#.#',
        '#.###.#.#.#',
        '###########']}
