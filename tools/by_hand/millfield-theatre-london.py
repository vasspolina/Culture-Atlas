"""Millfield Theatre, Silver Street, Edmonton: a tall brick auditorium with low tiled wings round a small court, opened in
1988 in the grounds of Millfield House (Wikipedia).

OpenStreetMap way 23792501 is too small, so the plan comes from the laser heights, placed with the OSTN15 grid, and the
aerial. Measured: Environment Agency 1 m lidar, above the paving at the doors (18.9 m above sea level): auditorium 7.7 m
behind brick walls of 7.1 m, roof south of it 6.8 m, long wing 6.4 m, cross wing 5.4 m, and every eave and slope.
The auditorium roof falls about 0.6 m to its middle and is drawn flat. Trees hide the low brick block left of the doors
from the laser: how far it reaches to the west is read from a photograph, within about 1 m.
Left out: a small separate pavilion 3 m north-east of the theatre, whose use is not known.
`along` runs east (bearing 92), `out` runs south.
"""


def draw(h):
    s, p = h.site(92, 51.6164, -0.0813), h.part
    def roof(edge, line, low, high):
        (a, b), (c, d) = edge, line
        return [p(s.ring([a, b, d, c]), 0, low), s.slope(edge, line, low, high)]
    parts = [
        p(s.box(-19.2, -1.3, -12.5, -10.7), 0, 7.1), p(s.box(-19.2, -17.3, -10.7, 1.5), 0, 7.1),
        p(s.box(-17.3, -1.3, -10.7, 14.4), 0, 7.7), p(s.box(-18.8, -17.3, 10.3, 16.2), 0, 7),
        *roof(((-17.5, -14.8), (-4, -14.8)), ((-17.5, -12.5), (-4, -12.5)), 3.4, 4.2),                # over the doors
        *roof(((-6.8, -16.7), (6, -16.7)), ((-2.6, -12.5), (6, -12.5)), 2.8, 4.25),               # brick block beside them
        *roof(((-6.8, -16.7), (-6.8, -12.5)), ((-2.6, -12.6), (-2.6, -12.5)), 2.8, 4.25),
        *roof(((-1.3, -12.5), (6, -12.5)), ((-1.3, -9.2), (6, -9.2)), 4.25, 5.4),
        *roof(((6, -15.3), (27.6, -15.3)), ((6, -9.2), (22.1, -9.2)), 3.4, 5.4),                  # cross wing
        *roof(((-1.3, -3.7), (27.6, -3.7)), ((-1.3, -9.2), (22.1, -9.2)), 3.4, 5.4),
        *roof(((27.6, -15.3), (27.6, -3.7)), ((22.1, -9.25), (22.1, -9.15)), 3.4, 5.4),
        *roof(((4.6, -8), (4.6, -4)), ((-1.3, -8), (-1.3, -4)), 4.9, 7),
        p(s.box(8.2, 21, -24.3, 4.6), 0, 6.4, 2.65, 'hipped'),                                   # long wing
        p(s.box(-1.3, 0.2, -3.7, 7.6), 0, 2.9), p(s.box(10, 18.2, 4.6, 7.6), 0, 3.1),
        *roof(((-1.3, 7.6), (10.3, 7.6)), ((-1.3, 14.4), (10.3, 14.4)), 3.8, 6.1),                # south wing
        *roof(((-16.3, 19.3), (10.3, 19.3)), ((-16.3, 14.4), (10.3, 14.4)), 5, 6.8),
        p(s.box(10.3, 19.2, 7.6, 18.6), 0, 5.7, 1.9, 'gabled'),
    ]
    return {'o': [s.ring([(-19.2, -12.5), (-17.5, -12.5), (-17.5, -14.8), (-6.8, -14.8), (-6.8, -16.7), (6, -16.7), (6, -15.3), (8.2, -15.3), (8.2, -24.3), (21, -24.3), (21, -15.3),
                          (27.6, -15.3), (27.6, -3.7), (21, -3.7), (21, 4.6), (18.2, 4.6), (18.2, 7.6), (19.2, 7.6), (19.2, 18.6), (10.3, 18.6),
                          (10.3, 19.3), (-16.3, 19.3), (-16.3, 16.2), (-18.8, 16.2), (-18.8, 10.3), (-17.3, 10.3), (-17.3, 1.5), (-19.2, 1.5)])],
            'p': parts, 'v': 215,
            'g': ['...########',
                  '...########',
                  '...########',
                  '.##########',
                  '###########',
                  '#####.#.#.#',
                  '#####.#.#.#',
                  '#####.#.#.#']}
