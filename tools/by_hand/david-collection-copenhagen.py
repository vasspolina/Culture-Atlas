"""The David Collection (Davids Samling), Kronprinsessegade 30 and 32, Copenhagen: two town houses side by side facing Kongens
Have. No. 30, the brick house with the tall tiled roof, was built in 1806-07 by Jorgen Henrich Rawert, and Carl Petersen
remade its roof floor for the museum; No. 32, the pale house with the gateway, was added in the 1980s (Wikipedia, "The David
Collection"; davidmus.understory.io).

Measured: the plans, from OpenStreetMap's outlines of the two houses. Scaled from photographs against those widths, to
about a metre: No. 30's eaves and ridge and No. 32's ridge from a view square across the park, No. 32's cornice against
its neighbour's from the street; bays, dormers and the gateway from the same two and a view from a tower. Guessed: every
height behind the front houses, which no photograph found shows. The rear house at No. 32B is left out: nothing says it
is the museum's.
`along` runs north up the street (bearing 25.4), `out` runs back from the street front.
"""


def draw(h):
    s = h.site(25.4, 55.68429, 12.58225)
    b, part, ring = s.box, h.part, s.ring
    p = [
        # No. 30: brick, two tall floors over a ground floor, the high roof between raised end walls.
        part(b(-6.4, 9.4, -1.9, 10.8), 0, 22.0, 7.8, 'gabled'),
        part(b(-6.4, 9.4, -2.3, -1.9), 13.5, 14.2),
        part(b(-6.4, -5.8, 2.6, 6.4), 14.2, 23.2),
        part(b(8.8, 9.4, 2.6, 6.4), 14.2, 23.2),
        part(b(0.2, 1.6, 4.0, 5.0), 21.0, 23.2),
        part(b(0.6, 2.6, -1.2, 1.6), 14.2, 16.6, 0.5, 'round'),
        # Behind it: the short return and the long wing.
        part(b(-6.4, 1.4, 10.8, 15.8), 0, 12.5),
        part(b(2.3, 9.5, 10.8, 44.5), 0, 15.5, 3.5, 'gabled'),
        # No. 32: four floors, the middle three bays set back a little, the gateway at the right.
        part(b(12.6, 22.9, -1.6, 10.8), 0, 15.2),
        part(b(9.4, 12.6, 1.0, 10.8), 0, 4.4),
        part(b(9.4, 12.6, -1.6, 10.8), 4.4, 15.2),
        part(b(9.4, 22.9, -1.6, 10.8), 15.2, 20.4, 5.2, 'gabled'),
        part(b(9.4, 9.9, -1.8, 1.0), 0, 4.4),
        part(b(12.2, 12.6, -1.8, 1.0), 0, 4.4),
        part(b(9.4, 12.6, -1.8, -1.6), 4.4, 14.6),
        part(b(19.7, 22.9, -1.8, -1.6), 0, 14.6),
        part(b(9.4, 22.9, -2.3, -1.6), 14.6, 15.2),
        # Its string courses and the two bracketed window heads.
        part(b(9.4, 22.9, -2.0, -1.6), 4.8, 5.1),
        part(b(9.4, 22.9, -2.0, -1.6), 12.0, 12.2),
        part(b(9.9, 12.3, -2.2, -1.8), 8.7, 9.0),
        part(b(20.0, 22.4, -2.2, -1.8), 8.7, 9.0),
        # Its three arched dormers.
        part(b(11.0, 12.5, -1.0, 2.2), 15.2, 17.4, 0.4, 'round'),
        part(b(15.4, 16.9, -1.0, 2.2), 15.2, 17.4, 0.4, 'round'),
        part(b(19.8, 21.3, -1.0, 2.2), 15.2, 17.4, 0.4, 'round'),
        # The stair bay on the narrow court, the side wing and the range that closes the court.
        part(ring([(12.7, 10.8), (12.7, 11.8), (13.4, 13.1), (15.1, 13.8), (16.1, 13.4), (17.1, 12.6), (17.4, 10.8)]), 0, 14.6),
        part(b(17.6, 23.0, 10.8, 25.6), 0, 14.5, 2.5, 'gabled'),
        part(b(9.6, 22.8, 25.6, 31.0), 0, 14.5, 2.5, 'gabled'),
    ]
    outline = [
        ring([(-6.4, -1.9), (9.4, -1.9), (9.6, 10.8), (9.7, 30.8), (9.5, 44.5), (2.2, 44.5), (2.4, 17.4), (1.4, 15.7), (-6.5, 16.0)]),
        ring([(9.4, -1.8), (22.9, -1.8), (23.2, 10.7), (22.7, 31.1), (9.7, 30.8), (9.6, 25.6), (16.6, 25.7), (17.7, 24.2), (17.6, 10.8),
              (17.1, 12.6), (15.1, 13.8), (13.4, 13.1), (12.7, 10.8), (9.6, 10.8)]),
    ]
    # The two fronts from the park: No. 32 with its gateway, No. 30 under the tall roof.
    mark = ['......####.',
            '.....######',
            '###########',
            '######.#.##',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#######',
            '####..#.#.#',
            '####..#####']
    return {'o': outline, 'p': p, 'v': 125, 'g': mark}
