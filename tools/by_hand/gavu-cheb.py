"""Gallery of Fine Arts in Cheb (GAVU): the baroque New Town Hall of Cheb on the main square, designed by Giovanni Battista
Alliprandi in 1721-22 and built by 1728 (visitcheb.cz; hmdb.org). Only one wing of the plan was built, so the clock tower,
meant for the middle, stands at the end of the front.

A three-storey front under a steep roof with the tower over its left bay; behind it a long wing runs back beside the yard
to a lower house on the street behind. The state register keeps all of it as one building, no. 10/16.

Measured: the outline (state register of buildings, CUZK) and the roofs, ridges and tower top (CUZK 0.5 m surface model).
Zero is the pavement at the front. Estimated from street photographs: the eaves, the tower's cornice, its narrower top
stage and curved cap. The rear house's roof is simplified. Left out: the spike on the tower, dormers, the roofed yard of
the next house. The yellow town office on the left (no. 1/14) is another building.

`along` runs north along the front (bearing 339), `out` runs back from the square, to the east.
"""


def draw(h):
    s = h.site(339, 50.07896, 12.371172)
    b, part = s.box, h.part
    p = [part(b(-26.4, -2.7, -9.5, 6.0), 0, 24.3, 7.5, 'gabled'),          # the front house
         part(b(-9.8, -2.6, -9.8, -3.6), 0, 17.2),                         # the portal bay under the tower
         part(b(-9.0, -3.1, -9.5, -3.9), 17.2, 27.2),                      # the tower: bell stage and clock
         part(b(-9.3, -2.8, -9.8, -3.6), 27.2, 27.7),                      # its cornice
         part(b(-8.6, -3.5, -9.1, -4.3), 27.7, 30.7),                      # the top stage
         [[b(-8.8, -3.3, -9.3, -4.1)], 30.7, 32.3, 1.6, 'round', 69, 0],   # its cap, curved on all four sides
         [[b(-8.8, -3.3, -9.3, -4.1)], 30.7, 32.3, 1.6, 'round', 339, 0],
         part(b(-21.2, -9.4, -1.5, 42.8), 0, 22.4, 6.1, 'hipped'),         # the wing beside the yard
         part(s.ring([(-45.9, 25.7), (-34.1, 26.5), (-34.1, 41.0), (-45.9, 33.8)]), 0, 17.0, 6.2, 'gabled'),   # the house behind
         part(s.ring([(-34.1, 26.5), (-19.0, 27.5), (-19.0, 42.5), (-34.1, 41.0)]), 0, 17.4, 6.6, 'gabled')]
    outline = s.ring([(-2.6, -9.8), (-2.9, 6.0), (-9.4, 6.0), (-9.6, 42.9), (-21.4, 42.6), (-34.1, 41.0), (-45.9, 33.8), (-45.6, 25.6),
                      (-25.0, 27.1), (-21.2, 27.3), (-21.0, 6.0), (-26.0, 6.0), (-26.4, -9.4)])
    # Its mark: the clock tower over the left end of the long front.
    mark = ['.##........',
            '####.......',
            '#..#.......',
            '####.......',
            '####.......',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#']
    # From the square, a little from the left.
    return {'o': [outline], 'p': p, 'v': 90, 'g': mark}
