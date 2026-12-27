"""Etnografiska museet, Stockholm: the red timber museum by Jan Gezelius and Gunnar Mattsson, built 1976-1978.

Plan: OpenStreetMap's outline; the lines between the roofs are read off an aerial view, their slopes off an oblique
aerial photograph from the west and a photograph of the south-west corner. No published heights were found: all are
estimates from two storeys at the entrance (eaves 6.2 m, crown 10.6 m). Left out: the Japanese tea house and the sheds.
`along` runs north down the entrance front (bearing 4.5), `out` runs east; the front is at out = -32.2.
"""


def draw(h):
    s = h.site(4.5, 59.3327, 18.1207)
    b, part = s.box, h.part

    def slope(ring, base, eave, top, down):
        """A roof with one fall, toward the bearing given; the walls rise to it."""
        return [[ring], base, top, round(top - eave, 2), 'skillion', down, 0]
    W, E, N, S = 274.5, 94.5, 4.5, 184.5
    p = [
        # The entrance wing: offices on two floors under a roof that rises from the front.
        slope(b(-33.4, 14.0, -32.2, -20.6), 0, 6.2, 8.4, W),
        # The middle hall: its ridge stands over the wing, and the long roof with the solar panels falls east from it.
        slope(b(-33.0, 8.0, -20.6, -16.6), 0, 9.4, 10.4, W),
        slope(b(-33.0, 8.0, -16.6, 11.0), 0, 7.0, 10.4, E),
        # The east hall: a row of windows looks west over the middle hall, the roof falls east.
        slope(b(-40.0, 0.0, 11.0, 33.6), 0, 7.2, 11.0, E),
        slope(b(0.0, 8.0, 11.0, 33.6), 0, 7.2, 8.6, E),
        # The north range, its roof falling to the street.
        slope(s.ring([(8.0, -20.6), (8.0, 33.6), (16.8, 33.7), (16.5, -18.7), (14.2, -20.6)]), 0, 5.6, 8.6, N),
        # The restaurant wing on the south: a low roof toward the garden, then a taller strip.
        slope(b(-47.6, -33.0, -4.1, 8.0), 0, 4.0, 5.2, W),
        slope(b(-47.6, -33.0, 8.0, 17.5), 0, 6.0, 7.4, W),
        slope(b(-47.6, -40.0, 17.5, 27.3), 0, 5.2, 7.4, E),
        # The porch over the entrance: a roof on posts, falling to the front.
        slope(b(-35.0, -23.5, -38.2, -32.2), 4.1, 4.3, 5.0, W),
    ]
    for a in (-34.6, -29.5, -24.4):
        p.append(part(b(a, a + 0.5, -37.6, -37.1), 0, 4.1))
    # The ventilation stacks along the north range.
    for a0, a1, o0, o1, t in ((3.5, 9.0, -29.0, -26.0, 8.6), (8.0, 11.0, 11.0, 13.2, 11.6), (8.0, 11.0, 22.5, 24.7, 11.6), (-2.0, 1.0, 15.0, 21.0, 11.6)):
        p.append(part(b(a0, a1, o0, o1), 5, t))
    outline = s.ring([(-33.4, -32.2), (14.2, -32.2), (14.2, -20.6), (16.5, -18.7), (16.8, 33.7), (-40.0, 33.6), (-40.0, 27.3),
                      (-47.6, 27.3), (-47.6, -4.1), (-33.4, -4.1)])
    # The south-west corner: roofs stepping up, the long red front with its windows, the porch on the right.
    mark = ['......###..',
            '....######.',
            '#########..',
            '#########..',
            '#.#.#.#.#..',
            '#######....',
            '#.#.#######',
            '#######.#.#',
            '#######.#.#']
    return {'o': [outline], 'p': p, 'v': 62, 'g': mark}
