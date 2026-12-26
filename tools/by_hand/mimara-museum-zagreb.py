"""Mimara Museum, Zagreb: the main range of the former Lower Town grammar school on Roosevelt Square (1895), a museum
since 1987, reopened in November 2026 after its earthquake repair.

Plan: OpenStreetMap's part named "Muzej Mimara". The school wings that stand square to it at both ends of the same
building are not the museum and are left out, so the range ends plainly at along = -64.8 and 38.9. Heights are estimates,
no published figure was found: worked out from the perspective of a street photograph of the front (dnevnik.hr, October
2026) with the 25.7 m entrance block as the scale: cornice about 19.5 m, attic 21, side ranges 15.3 with a balustrade to
16.5. The roofs (a big hip over the middle, hipped lead roofs over the sides, a dark flat roof on the rear hall) are from
satellite imagery; their rise and the rear hall's height (11 m) are guesses, no photograph of the back was found.
`along` runs north, `out` runs east to the square, where the front is.
"""


def draw(h):
    s = h.site(6, 45.80833, 15.96694)
    p = []

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    # The entrance block: ground floor standing forward, the two storeys above, the cornice, the attic with its urns.
    box(-26.4, -0.6, 3, 24.2, 0, 7.4)
    box(-26, -1, 3, 23.3, 7.4, 18.6)
    box(-26.6, -0.4, 2.4, 24, 18.6, 19.5)
    box(-25.6, -1.4, 21.8, 23.2, 19.5, 20.3)
    box(-18, -9, 21.6, 23.4, 19.5, 21.2)
    for a in (-23.6, -21, -6, -3.4):
        p.append(h.part(s.circle(a, 22.5, .6, 8), 20.3, 21.8, .8, 'dome'))
    box(-25.6, -1.4, 3.2, 21.6, 19.5, 24, 4.5, 'hipped')
    # The side ranges: walls, the balustrade along the front, the roofs drawn in behind it.
    for a0, a1, i0, i1 in ((-64.8, -26, -64.8, -27), (-1, 38.9, 0, 38.9)):
        box(a0, a1, 8, 20.3, 0, 15.3)
        box(a0, a1, 19.6, 20.3, 15.3, 16.5)
        box(i0, i1, 8.8, 18.6, 15.3, 18, 2.7, 'hipped')
    # Behind the middle: the stair and link, then the rear hall with its shallow projection.
    box(-35.4, -26, 2.4, 8, 0, 15.3)
    box(-1, 9.9, 2.4, 8, 0, 15.3)
    box(-32.6, 4.4, -12, 3, 0, 7)
    box(-20.5, -8, -11.5, 1.5, 7, 9.5, 1.5, 'hipped')
    box(-34, 4.4, -30.2, -12, 0, 11)
    box(-19.7, -5.7, -37.2, -30, 0, 11)
    o = s.ring([(4.5, 2.4), (10, 2.4), (10, 8.2), (38.7, 7.9), (38.9, 20.3), (-0.6, 20.4), (-0.6, 24.2), (-26.4, 24.2), (-26.4, 20.5), (-64.8, 20.4),
                (-64.8, 7.9), (-35.4, 8), (-35.4, 2.4), (-32.5, 2.4), (-32.6, -17.6), (-34.5, -17.6), (-34.5, -28), (-32.9, -29.9), (-19.7, -30),
                (-19.7, -37.2), (-5.7, -37.3), (-5.6, -30.4), (4.3, -30.4)])
    # Its mark: the entrance block with its three tall windows and doors, the long ranges either side.
    mark = ['....###....',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # Seen from Roosevelt Square, looking west at the front, a little from its left.
    return {'o': [o], 'p': p, 'v': 285, 'g': mark}
