"""Norwich Playhouse, St George's Street, Norwich: a theatre opened in 1995 in a nineteenth-century maltings on the river Wensum:
a two-storey brick front house with a hipped tiled roof, the long theatre hall behind it, a tall hipped roof across its river
end, and the single-storey bar beside the front.

Measured: plan and all roof levels, from the Environment Agency's open 1 m laser survey (first return), moved 1 m east and
2.2 m north, the shift that lays it on the neighbouring mapped buildings and agrees with the Esri aerial. OpenStreetMap's own
outlines of the Playhouse and its bar (ways 112467609 and 114946051) have the right shape but lie about 4 m too far south, so
they are not used. Heights are above the paving of St George's Street (3.2 m above sea level).
Estimated: the eaves, read where the survey's roof slopes meet the walls and checked on a straight-on photograph of the front;
the south end of the bar, which trees hide in the survey (its length is the mapped one).
Seen: the street front and the river end in photographs, the roofs from the air; the long north side was not seen.
Left out: the chimney, plant between the roofs, the covered garden seats behind the bar.
Planning permission was given in 2026 to rebuild the bar larger; the theatre hopes to start in 2028, so this is the building as it is.

`along` runs from the river to St George's Street (bearing 81), `out` runs south, metres from h.site's point.
"""


def draw(h):
    s = h.site(81, 52.6321, 1.2943)
    part, box, ring = h.part, s.box, s.ring
    def roof(r, base, top, rise, shape, falls): return [[r], base, top, rise, shape, falls, 0]
    front = [(7.5, -12.8), (20, -12.8), (21.2, 2.7), (7.5, 2.7)]
    p = [
        roof(box(-20.5, 7.5, -13.3, 1.9), 0, 8.8, 5.3, 'gabled', 171),                          # theatre hall
        roof(box(-23.8, -17.4, -13.3, 1.9), 0, 9.2, 5, 'hipped', 81),                           # river end
        part(ring(front), 0, 6.2),                                                              # front house
        roof(ring([(14, -12.8), (20, -12.8), (21.2, 2.7), (14, 2.7)]), 6.2, 8.3, 2.1, 'hipped', 81),
        roof(box(7.5, 17, -12.8, -7.8), 6.2, 8.2, 2, 'gabled', 171),
        roof(box(7.5, 17, -7.8, -2.8), 6.2, 8.2, 2, 'gabled', 171),
        roof(box(7.5, 17, -2.8, 2.7), 6.2, 8.1, 1.9, 'gabled', 171),
        part(box(14.6, 20.6, 2.7, 4.2), 0, 2.9),                                                # link
        roof(ring([(14.2, 4.2), (21.3, 4.2), (22.2, 16.2), (15.1, 16.2)]), 0, 5.6, 2.7, 'hipped', 81),   # bar
    ]
    outline = ring([(-23.8, -13.3), (7.5, -13.3), (7.5, -12.8), (20, -12.8), (21.2, 2.7), (20.6, 2.7), (20.6, 4.2), (21.3, 4.2), (22.2, 16.2), (15.1, 16.2), (14.2, 4.2), (14.6, 4.2), (14.6, 2.7),
                    (7.5, 2.7), (7.5, 1.9), (-23.8, 1.9)])
    # The street front: hipped roof, six windows, the white name band, the brick piers of the doors and the big shop window.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '#.#.#.#...#']
    return {'o': [outline], 'p': p, 'v': 290, 'g': mark}
