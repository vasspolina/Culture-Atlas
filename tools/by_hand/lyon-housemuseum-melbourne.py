"""Lyon Housemuseum, Kew, Melbourne, by Corbett Lyon of Lyons: the zinc-clad house (2009) and the bluestone galleries beside it (2019).

From the architect's ground plan and photographs of the house on the museum's own site, photographs of the galleries' street front (ArchDaily,
Lyons) and satellite pictures of several dates. The plan of the house is laid on the pictures and on OpenStreetMap's outlines, which mark
the plots more than the walls. Heights are measured on the straight view from Florence Avenue against the length of the house: 4 m to the
overhang, 7.5 m to the eaves, 9 m to the peaks. The galleries are estimated from their front: 8.3 m to 10.5 m at the fold. The
house's rear wing (5.5 m), the low room behind the galleries and the roof behind the front are guesses. Brick fence, garden and steps are
left out.
`along` runs 98 degrees, with Cotham Road; `out` runs south, to the road.
"""


def draw(h):
    s = h.site(98, -37.80865, 145.04868)

    def slope(ring, base, top, roof, down):
        return [[s.ring(ring)], base, top, roof, 'skillion', down, 0]

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    p = [
        # The house: a glazed ground floor under an overhanging zinc storey with a long, folded roof.
        h.part(s.box(-1, 14.7, -10.7, 12), 0, 4),
        h.part(s.box(-1, 2.5, -11.6, 12.8), 4, 5.4),
        h.part(s.box(2.5, 15.6, 3, 12.8), 4, 7.5),
        slope(box(2.5, 15.6, -3.7, 3), 4, 9, 1.5, 188),
        slope(box(2.5, 15.6, -11.6, -3.7), 4, 9, 1.5, 8),
        slope(box(11, 15.6, 7.8, 8.7), 7.5, 9, 1.5, 188),      # the roof light over the stairs
        h.part(s.box(11, 15.6, 6.6, 7.8), 7.5, 9),
        slope(box(11, 15.6, 5.3, 6.6), 7.5, 9, 1.5, 8),
        h.part(s.box(1.1, 8.9, -24.9, -11.6), 0, 6.3),         # the library, beside the garden court
        h.part(s.box(1.1, 17, -37.1, -24.9), 0, 5.5),          # the rear wing
        # The galleries: glass under a folded stone front that rises to the fold and to the west corner.
        h.part(s.ring([(-19.5, 8), (-19.5, 17), (-13.4, 17), (-11.4, 10.8), (-2.6, 11.7), (-2.6, 8)]), 0, 4.6),
        h.part(s.box(-20, -18.8, 8, 18), 0, 4.6),
        h.part(s.box(-2.8, -2, 8, 12.7), 0, 4.6),
        slope([(-20, 8), (-20, 18), (-12.6, 18), (-10.6, 11.9), (-10.6, 8)], 4.6, 10.5, .9, 278),
        slope([(-10.6, 8), (-10.6, 11.9), (-2, 12.8), (-2, 8)], 4.6, 10.5, 2.2, 98),
        h.part(s.box(-20, -2, -22, 8), 0, 8.3),
        h.part(s.box(-18.3, -5, -15, 8), 8.3, 10),             # the raised gallery
        h.part(s.box(-14.5, -5, -10, 4), 10, 11),              # the plant enclosure on it
        h.part(s.box(-20, -13.5, -31, -22), 0, 3.5),
    ]
    house = [(-1, 12.8), (15.6, 12.8), (15.6, -11.6), (8.9, -11.6), (8.9, -24.9), (17, -24.9), (17, -37.1), (1.1, -37.1), (1.1, -11.6), (-1, -11.6)]
    hall = [(-20, 18), (-12.6, 18), (-10.6, 11.9), (-2, 12.8), (-2, -22), (-13.5, -22), (-13.5, -31), (-20, -31)]
    mark = ['.##........',
            '####.....##',
            '#####..####',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(house), s.ring(hall)], 'p': p, 'v': 335, 'g': mark}
