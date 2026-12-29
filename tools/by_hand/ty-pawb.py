"""Ty Pawb, Market Street, Wrexham: market hall and arts centre on the ground floor, with its own car park on the decks above.

The whole building bears the name: the People's Market and its multi-storey car park, turned into an arts centre and
market by Featherstone Young (RIBA Journal). The city council runs all of it.
Measured: the plan from OpenStreetMap (way 912187321); every deck, parapet, ridge and tower from the Welsh Government's
open 1 m lidar, shifted 1.5 m west and 1 m north onto the map; heights are above the street at the north corner tower
and on Market Street (80.67 m above sea).
Seen in photographs: the north corner tower, the Market Street front, the south side, and two views from the air.
Estimated: the exact ridge lines of the small roofs on the west side.
Left out: the separate shops along the west street, the low shop building south of the entrance on Market Street, the
curved car ramp, parked cars and railings.
`along` runs at 62 degrees (towards Market Street), `out` at 152 degrees.
"""


def draw(h):
    s = h.site(62, 53.0465, -2.9909)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def roof(pts, eave, top, falls, k='gabled', base=0):
        q = P(s.ring(pts), base, top, round(top - eave, 2), k)
        q[5] = falls % 360         # the way the roof falls, square to its ridge
        return q
    ring = [(28.8, 11.4), (28.9, -30), (24.7, -32.3), (13.6, -32.3), (13.6, -34), (8.2, -34), (8.2, -33), (-13.5, -33.6), (-12.2, -36.4),
            (-20.7, -40.8), (-24.8, -41), (-28.5, -41), (-34, -32.1), (-36, -26.4), (-19.7, -18.8), (-20.6, -3), (-23.8, -2.5), (-35.4, -5.4), (-38.8, 4.8),
            (-48.8, -0.1), (-51.4, 5.3), (-40.9, 9.4), (-44.7, 18.8), (-29.6, 24.4), (-29.6, 29.2), (-20.6, 29.2), (-20.6, 33), (12.6, 33.4),
            (12.9, 11.4)]
    p = [
        # the car decks, one half a storey above the other, with their parapets
        B(-20.7, -5, -33.4, 32.2, 0, 13.3),
        B(-5, 12.6, -33.0, 32.2, 0, 14.9),
        B(-20.7, -19.9, -26, 32.2, 13.3, 14.3),
        B(-5, -4.2, -29, 32.2, 14.9, 16.1),
        B(11.8, 12.6, -28, 32.2, 14.9, 15.8),
        B(-20.7, -5, 32.2, 33.0, 0, 14.6),
        B(-5, 12.6, 32.2, 33.0, 0, 16.1),
        B(-14, -1, -34.0, -33.2, 0, 16.1),
        # corner towers
        P(s.ring([(-24.4, -33.6), (-19.9, -42.0), (-11.6, -37.5), (-16.1, -29.1)]), 0, 21.6),
        P(s.ring([(-24.4, -33.6), (-19.9, -42.0), (-11.6, -37.5), (-16.1, -29.1)]), 21.6, 24.5, 2.9, 'pyramidal'),
        B(7.4, 13.4, -34, -27.4, 0, 17.3),
        B(7.4, 13.4, -34, -27.4, 17.3, 18.9, 1.6, 'pyramidal'),
        B(-29.6, -21, 21, 29.2, 0, 17.2),
        B(-29.6, -21, 21, 29.2, 17.2, 19.0, 1.8, 'pyramidal'),
        # the Market Street wing: flat roof behind a parapet, and the entrance tower
        B(12.6, 28.9, -30, 11.4, 0, 9.0),
        B(28.0, 28.9, -30, 1.6, 9.0, 10.3),
        B(12.6, 28.0, 10.4, 11.4, 9.0, 10.3),
        B(13.4, 28.9, -31.6, -29.2, 0, 10.6),
        B(21.2, 28.9, 1.6, 10.4, 0, 12.2),
        B(21.2, 28.9, 1.6, 10.4, 12.2, 14.4, 2.2, 'pyramidal'),
        # the gabled corner by the north tower, turned with the street
        roof([(-33.6, -32.6), (-29.4, -40.8), (-22.4, -37.4), (-24.4, -33.6), (-20.7, -31.6), (-20.7, -27.6)], 9.0, 11.5, 88 + 61),
        roof([(-36, -26.4), (-33.6, -32.6), (-24.6, -28.4), (-27.0, -22.4)], 9.6, 12.4, 88),
        P(s.ring([(-27.0, -22.4), (-24.6, -28.4), (-20.7, -27), (-20.7, -19.4)]), 0, 7.7),
        # the two gabled arcades on the west side and the flat roof between them
        roof([(-35.4, -5.2), (-20.7, -1.4), (-20.7, 6.0), (-37.6, 1.8)], 8.0, 10.0, 166),
        P(s.ring([(-37.6, 1.8), (-20.7, 6.0), (-20.7, 21), (-29, 21), (-42.6, 13.6)]), 0, 4.5),
        roof([(-37.8, 4.4), (-26.4, 7.4), (-27.2, 11.2), (-40.0, 7.8)], 6.2, 8.3, 166),
        roof([(-42.6, 13.2), (-23.0, 18.0), (-23.0, 21), (-29.6, 24.2), (-44.4, 18.6)], 7.9, 10.4, 166),
        # the arm out to the west street
        roof([(-48.8, -0.1), (-37.9, 4.9), (-40.9, 9.4), (-51.2, 5.2)], 8.6, 10.8, 62 + 114),
    ]
    return {'o': [s.ring(ring)], 'p': p, 'v': 185,
            'g': ['......#....',
                  '.....###...',
                  '....#####..',
                  '....#...#..',
                  '....#.#.#..',
                  '#####...#..',
                  '#.#.#...###',
                  '#####...#.#',
                  '#.#.#...###',
                  '#####...#.#',
                  '###########']}
