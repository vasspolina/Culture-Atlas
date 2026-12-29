"""National Horseracing Museum, Palace Street, Newmarket: the museum's whole site, opened in 2016. West of the street Palace House,
the brick block left from Charles II's sporting palace, with the British sporting art; east of it the Trainer's House with the
long top-lit gallery behind it, the King's Yard with its glazed stables, and the Rothschild Yard with the round covered ring.

Measured: every ridge and roof level, from the Environment Agency's open 1 m laser survey laid on the mapped buildings
(moved 2 m east, 0.5 m north). Heights are above Palace Street (28.2 m above sea level); the ground rises about 1 m to the round
ring in the east, and the drawing is level. The plan is OpenStreetMap's, except Palace House, which is mapped 4 to 5 m too far
east: here it stands where the survey has it.
Estimated: eaves of the narrow stable ranges (from the slope of their roofs), the width of the set-back bay of Palace House, the
sides of the round ring (drawn closed). Seen: three aerial photographs of the museum's own and many of the fronts.
Left out: chimneys, dormers, rooflights, fountain, statues and yard walls; the houses on All Saints Road and Palace Street.

`along` runs from Palace House to the Rothschild Yard (bearing 118), `out` runs south-west, metres from h.site's point.
"""


def draw(h):
    s = h.site(118, 52.243648, .40766)
    part, box, ring = h.part, s.box, s.ring

    def across(r, base, top, roof, shape='gabled'):         # a roof whose ridge runs along `out`
        return [[r], base, top, roof, shape, 208, 0]
    p = [
        # Palace House
        part(ring([(-52.5, -7), (-39.5, -7), (-39.3, 6.4), (-52.3, 6.9)]), 0, 14.8, 2.8, 'hipped'),
        part(box(-53.2, -41.2, -11.7, -7), 0, 12),
        part(ring([(-53.2, -11.7), (-41.2, -11.7), (-41.2, -1), (-53.2, -1)]), 12, 14, 2, 'hipped'),
        part(ring([(-61.5, -3.7), (-52.5, -4), (-52.3, 6.9), (-61.2, 7.3)]), 0, 13.3, 1.7, 'hipped'),
        # Trainer's House and the gallery behind it
        [[ring([(-25.2, -22.6), (14.3, -25.5), (14.3, -17.8), (-24.8, -17.5)])], 0, 9, .9, 'skillion', 208, 0],
        part(box(-24.7, 6, -17.6, -14.8), 0, 8.1),
        part(box(-24.5, 6.2, -14.8, -7.9), 0, 9.8, 1.9, 'gabled'),
        part(box(-24.4, -7.5, -7.9, -2.1), 0, 8.6, 1.5, 'hipped'),
        part(box(-7.5, 3.5, -7.9, -3.9), 0, 7.6, .7, 'hipped'),
        part(box(3.5, 9, -14.8, -5.5), 0, 7.2),
        part(box(3.4, 9.3, -5.5, 2.4), 0, 4.1),
        across(box(8.6, 14.8, -15.4, -.6), 0, 8.9, 1.5, 'hipped'),
        part(box(14.3, 23.2, -25.8, -21.6), 0, 4.6),
        # King's Yard
        across(box(9.3, 14.2, -.6, 28.6), 0, 7.9, 2.5),
        across(ring([(-24.4, 8.5), (-18.4, 8.5), (-18, 29.8), (-23.3, 29.5)]), 0, 5.9, 1.7),
        part(box(-18.4, -15.5, 8.5, 25.6), 0, 3.7),
        part(ring([(-23.3, 27), (-18, 26.8), (9, 28.2), (8.6, 31.3)] + [(-23.2, 29.6)]), 0, 4.2),
        part(ring([(-20.7, 26.6), (9, 28), (8.7, 31.2), (-20.7, 29.7)]), 4.2, 5.3, 1.1, 'gabled'),
        part(ring([(-18.2, 24.6), (9.1, 26.3), (9, 28.2), (-18, 26.8)]), 0, 3.7),
        # Rothschild Yard
        part(ring([(16.3, -20.6), (28, -20.3), (28, -13.7), (16.3, -14)]), 0, 8.1, 2.7, 'gabled'),
        part(ring([(31, -20.2), (43, -19.9), (43, -13.2), (31, -13.6)]), 0, 7.1, 1.8, 'gabled'),
        across(box(27.6, 31.6, -21, -12.8), 0, 7.9, 2),
        part(box(28.8, 30.4, -17.7, -16.1), 7, 10.9, 1.4, 'pyramidal'),
        across(ring([(42.5, -20), (49.2, -19.8), (48.6, 19.9), (41.6, 21)]), 0, 9.1, 2.5),
        part(box(42.2, 49.5, -.6, 4), 0, 9.8, 2.6, 'gabled'),
        [[s.circle(63.3, -11, 7, 10), s.circle(63.3, -11, 4.6, 10)], 0, 5.8, 0, '', None, 0],
        [[s.circle(63.3, -11, 4.6, 10), s.circle(63.3, -11, 2.2, 10)], 0, 6.6, 0, '', None, 0],
    ]
    o = [ring([(-61.5, -3.7), (-53.2, -4), (-53.2, -11.7), (-41.2, -11.7), (-41.2, -7), (-39.5, -7), (-39.3, 6.4), (-61.2, 7.3)]),
         ring([(-25.2, -22.6), (14.3, -25.5), (23.2, -25.8), (23.2, -21.6), (14.3, -21.6), (14.3, -15.4), (14.8, -15.4), (14.8, -.6), (14.2, 28.6),
               (9, 28.6), (8.6, 31.3), (-23.2, 29.6), (-24.4, 8.5), (-15.5, 8.5), (-15.5, 24.7), (9.1, 26.3), (9.3, 2.4), (3.4, 2.4), (3.4, -3.9),
               (-7.5, -3.9), (-7.5, -2.1), (-24.4, -2.1)]),
         ring([(16.3, -20.6), (49.2, -19.8), (48.6, 19.9), (41.6, 21), (42.5, -13.2), (16.3, -14)]),
         s.circle(63.3, -11, 7, 10)]
    # Palace House from the street: three storeys, the door in the middle, the set-back bay on the right.
    mark = ['...###.....',
            '.########..',
            '###########',
            '########...',
            '#.#.#.#.##.',
            '###########',
            '#.#.#.#.##.',
            '#.#.#.#.##.',
            '###########',
            '#.#...#.##.',
            '###...####.']
    mark[3] = '##########.'
    return {'o': o, 'p': p, 'v': 285, 'g': mark}
