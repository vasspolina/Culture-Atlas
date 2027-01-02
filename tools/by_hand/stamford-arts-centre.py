"""Stamford Arts Centre, 27 St Mary's Street: the corner house, the theatre beside it and the assembly rooms behind.

Outline: OpenStreetMap ways 521224149 (corner house, back ranges, assembly rooms) and its neighbour to the west, whose
street front carries the words Stamford Theatre. Heights: Environment Agency 1 m lidar, laid on the outline with a shift
of 1.1 m, all measured from the pavement of St Mary's Street: corner house 11.0 m to the eaves and 12.8 m to the roof
ridges, which stand round a flat well; theatre ridge 13.1 m; assembly rooms 10.6 m; middle range 9.3 m. The garden at
the back lies about 3 m lower; the drawing has level ground. Estimated: the theatre's front wall, 8.0 m, where the
lidar mixes wall and roof. Checked on photographs of the street from both ends. Chimneys and cornices are left out.
`along` runs east along the street, `out` runs south, away from it.
"""


def draw(h):
    s, p = h.site(90, 52.6516, -0.477117), h.part
    theatre = [(-7.9, -11.7), (4, -12.4), (5.9, 17.2), (-6, 18)]
    parts = [
        p(s.ring([(5.4, -12.4), (18.7, -12.4), (18.7, 0), (8.8, 0), (8.8, -4.8), (5.4, -4.8)]), 0, 11),             # corner house
        p(s.box(5.4, 18.7, -12.4, -6.4), 11, 12.8, 1.8, 'hipped'),
        p(s.box(8.8, 18.7, -5.6, 0), 11, 12.8, 1.8, 'hipped'),
        p(s.box(13.9, 18.7, -12.4, 0), 11, 12.8, 1.8, 'hipped'),
        p(s.ring(theatre), 0, 13.1, 6, 'hipped'),                                                                  # theatre
        p(s.ring([(-7.9, -11.7), (4, -12.4), (4.05, -11.6), (-7.85, -10.9)]), 0, 8),
        p(s.box(4, 5.4, -11.9, -11.1), 0, 3.2),                                                                    # wall with a gate between them
        p(s.ring([(4.3, -4.8), (8.8, -4.8), (8.8, 0), (11.7, 0), (11.7, 19.3), (7.8, 19.3), (7.8, 17.1), (5.9, 17.2)]), 0, 5.4),
        p(s.box(11.5, 19.2, 0, 28.5), 0, 9.3, 3.3, 'gabled'),                                                       # middle range
        p(s.box(19.2, 28.5, 3.9, 28.5), 0, 10.6, 4.6, 'hipped'),                                                    # assembly rooms
        p(s.box(18.7, 28.5, 3.9, 4.7), 0, 6.5),
    ]
    return {'o': [s.ring([(-7.9, -11.7), (4, -12.4), (18.7, -12.4), (18.7, 3.9), (28.5, 3.9), (28.5, 28.5), (11.5, 28.5), (11.5, 19.3), (7.8, 19.3), (7.8, 17.1), (5.9, 17.2), (-6, 18)])],
            'p': parts, 'v': 212,
            'g': ['.#######...',
                  '#########..',
                  '#.#.#.#.#..',
                  '#########..',
                  '#.#.#.#.###',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
