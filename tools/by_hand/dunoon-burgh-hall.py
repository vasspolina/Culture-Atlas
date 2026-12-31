"""Dunoon Burgh Hall, 195 Argyll Street, Dunoon: by Robert Alexander Bryden, completed in 1874; reopened as an arts centre in 2017.

A tall hall with crow-stepped gables to the street and to the back, smaller stepped gables across its corners, and a two-storey
office wing beside it on the street; Page\\Park's low foyer stands in the yard behind.
Measured: the plan of the walls and the levels (Scottish Government 1 m lidar, phase 1, 2011-12, above the pavement of Argyll
Street, 10.2 m above sea), which agrees with the Esri aerial and with a straight-on photograph of the front (apex 17.8, hall
eaves 11.9): hall ridge 17.5 m, eaves 11.3; corner gables 16.0, 14.6 and 13.6; wing 12.8, eaves 8.5; stair at the back 10.7. The
ground climbs about 4 m along Hanover Street, so the back stands higher out of the street than out of its yard.
OpenStreetMap's outline is right to about 1 m.
A guess: the foyer's height (4.3 m), read off one photograph; it is newer than the survey.
Left out: chimneys, finials, windows, the front steps and lamps, the small dormers at the back of the wing.

`along` runs from the back towards Argyll Street (75 degrees), `out` south, in metres.
"""


def draw(h):
    b = 75
    s = h.site(b, 55.95035, -4.92785)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    p = [
        # The hall.
        box(-9.4, 14.2, -14.4, -1.2, 0, 17.5, 6.2, 'gabled', b + 90),
        # Its corner gables: two on Hanover Street, two on the south.
        box(8.0, 14.0, -14.7, -8.5, 0, 16.0, 3.2, 'gabled', b),
        box(-9.2, -4.8, -14.6, -9.0, 0, 14.6, 2.3, 'gabled', b),
        box(11.4, 14.2, -6.0, -1.0, 0, 14.6, 1.7, 'gabled', b),
        box(-8.6, -5.4, -6.0, -1.0, 0, 13.6, 1.7, 'gabled', b),
        # The stair at the back, the wing on the street, the foyer behind it.
        box(-13.2, -9.4, -13.9, -9.2, 0, 10.7, 1.9, 'gabled', b + 90),
        box(2.7, 13.5, -2.0, 8.2, 0, 12.8, 4.3, 'gabled', b),
        box(-3.2, 2.7, -1.2, 7.0, 0, 4.3),
    ]
    outline = [(-9.4, -14.4), (-9.2, -14.6), (8.0, -14.7), (14.0, -14.7), (14.2, -14.4), (14.2, -1.0), (13.5, -1.0), (13.5, 8.2),
               (2.7, 8.2), (2.7, 7.0), (-3.2, 7.0), (-3.2, -1.2), (-9.4, -1.2), (-9.4, -9.2), (-13.2, -9.2), (-13.2, -13.9),
               (-9.4, -13.9)]
    mark = ['.......#...',
            '......###..',
            '.....#####.',
            '....###.###',
            '#...###.###',
            '###########',
            '#.#.##.#.##',
            '#.#.##.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From across Argyll Street.
    return {'o': [s.ring(outline)], 'p': p, 'v': 270, 'g': mark}
