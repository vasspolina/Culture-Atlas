"""Snape Maltings, Suffolk: the concert hall made in 1966-67 by Arup Associates (Derek Sugden) out of a mid-19th-century malt
house, burnt in 1969 and rebuilt in 1970 (Twentieth Century Society), its restaurant range on the marsh side, and the Britten
Pears Building round the yard south of it, with the Britten Studio and the Jerwood Kiln Studio.

Measured: the plan, from OpenStreetMap (ways 1567293516 and 854974227), checked against the satellite picture; the heights,
from the Environment Agency's open 1 m laser survey, taken above the lane and lawn at the hall (1.8 m above sea level).
Estimated: the far slope of the restaurant range, which the survey misses (drawn like the near one, as the gable shows), and
the small roofs between the kiln studio and the lawn. The yard lies about a metre lower and is drawn level.
Seen: the hall from the north lawn, the range from the south, east and north-east, all of it from the air.
Left out: the rest of the maltings (shops, galleries, homes, other studios), chimney, outside stairs, plant on the roof.

`along` runs from the lane to the marsh (bearing 102.5), `out` runs south, metres from h.site's point.
"""


def draw(h):
    s = h.site(102.5, 52.1635, 1.49776)
    part, box, ring = h.part, s.box, s.ring
    N, E, S, W = 12.5, 102.5, 192.5, 282.5

    def slope(r, base, eave, top, down):
        return [[r], base, top, round(top - eave, 2), 'skillion', down, 0]
    a0, a1, o0, o1, r0, r1, ro = -31.2, 10.2, -30.5, -14.2, -26.5, 7.2, -22.3      # the steep roof and its ridge
    p = [
        # concert hall: long low slopes, the steep hipped roof between them, four ventilators
        slope(box(a0, a1, -43.5, o0), 0, 3.4, 8, N),
        slope(box(a0, a1, o1, -6.2), 0, 4.9, 8, S),
        slope(ring([(a0, o0), (a1, o0), (r1, ro), (r0, ro)]), 0, 8, 15.3, N),
        slope(ring([(a0, o1), (a1, o1), (r1, ro), (r0, ro)]), 0, 8, 15.3, S),
        slope(ring([(a0, o0), (r0, ro), (a0, o1)]), 0, 8, 15.3, W),
        slope(ring([(a1, o0), (r1, ro), (a1, o1)]), 0, 8, 15.3, E),
        # restaurant range
        part(box(10.2, 18.5, -54.8, -6.2), 0, 11.9, 4, 'gabled'),
        # Britten Pears Building: foyers, west and east wings, kiln studio, tall south range
        part(box(-31, 8.8, -6.2, .6), 0, 4.6),
        part(box(-5, 8.8, .6, 10), 0, 4.6),
        [[box(-31, -25.6, .6, 3.4)], 0, 4.8, 1, 'gabled', E, 0],
        slope(box(8.8, 13, -6.2, 25.4), 0, 2.2, 4.6, E),
        part(box(-1.2, 8.8, 10, 25.4), 0, 4.2),
        [[box(-7.8, -1.2, 10.4, 25.4)], 0, 7.7, 1.7, 'gabled', E, 0],
        part(box(-11, -7.8, 10.4, 25.4), 0, 3.9),
        part(box(-25.4, -11, 22, 25.4), 0, 3.7),
        [[box(-31, -25.4, 10.4, 25.4)], 0, 4.8, 1.1, 'gabled', E, 0],
        part(box(-31, 12.5, 25.4, 33.5), 0, 10.7, 2.4, 'gabled'),
    ]
    p += [part(box(a - 1.7, a + 1.7, ro - 1.7, ro + 1.7), 13.6, 18.4) for a in (-24.4, -16.7, -1.6, 5.4)]
    outline = ring([(-31.2, -43.5), (10.2, -43.5), (10.2, -54.8), (18.5, -54.8), (18.5, -6.2), (13, -6.2), (13, 25.4), (12.5, 25.4), (12.5, 33.5),
                    (-31, 33.5), (-31, 10.4), (-25.4, 10.4), (-25.4, 22), (-11, 22), (-11, 10), (-5, 10), (-5, .6), (-25.6, .6), (-25.6, 3.4), (-31, 3.4)])
    # The steep roof with its four ventilators over the long low eaves.
    mark = ['.#.#...#.#.',
            '.#.#...#.#.',
            '..#######..',
            '..#######..',
            '.#########.',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 318, 'g': mark}
