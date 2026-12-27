"""Tula Museum of Fine Arts, ulitsa F. Engelsa 64, Tula (P. M. Zaitsev, 1964, by OpenStreetMap), with its Art Fund wing.

A long three-storey stone-faced block with a straight parapet and a slightly higher centre holding one tall window bay.
Behind it stands the Fund of Arts (Fond iskusstv), the museum's exhibition space opened on 14 December 2023 (culture.ru):
a long dark block parallel to the old one, joined to it, with a lower rounded end to the south-east.

Measured: both plans, from OpenStreetMap (ways 112571371 and 1484347948). Estimated: the old building's heights, 17 m and
17.9 m, scaled from the front photograph against its 66 m; its roof, from the satellite picture. The new wing is known
only from above: 14 m from its shadow beside the old building's, its lower end (11 m) and end wall are guesses.
Seen: the south-west front of the old building, and both from above; no street photograph of the new wing.

`along` runs south-east with the front (bearing 123.3), `out` runs south-west to the lawn. The front is at out = -19.3.
"""


def draw(h):
    s = h.site(123.3, 54.1775, 37.595)
    part, box = h.part, s.box
    # The rounded end of the new wing, open to the yard behind the old building's end wall.
    end = [(17.4, -45.1), (17.4, -53.8), (26.3, -54.1), (29.1, -53.7), (31.4, -52.9), (34, -51.4), (36, -49.8), (37.9, -48),
           (39.6, -45.9), (41.7, -45), (42, -30.4), (40.1, -30.3), (38.7, -27.9), (36.7, -25.8), (34.5, -24), (32, -22.6),
           (20.1, -22.3), (20, -30.8), (26, -30.9), (25.7, -45.1)]
    p = [
        # The old building: walls, parapet round the roof, the roof's low ridge.
        part(box(-46, 19.9, -35, -19.3), 0, 16),
        part(box(-46.2, 20.1, -19.9, -19.1), 16, 17),
        part(box(-46.2, -45.6, -35, -19.3), 16, 17),
        part(box(19.5, 20.1, -35, -19.3), 16, 17),
        part(box(-45.6, 19.5, -35, -19.9), 16, 18, 2, 'gabled'),
        # The centre, its cornice, and the piers on either side of the tall window bay.
        part(box(-19.6, -6.1, -22, -18), 0, 17.4),
        part(box(-19.9, -5.8, -22, -17.2), 17.4, 17.9),
        part(box(-19.6, -16.8, -18, -17.4), 0, 17.4),
        part(box(-8.9, -6.1, -18, -17.4), 0, 17.4),
        part(box(-16.8, -8.9, -18, -17.4), 13.2, 17.4),
        part(box(-17.5, -8.2, -17.4, -15.4), 0, .7),
        # The stair behind the centre and the cross roof over it.
        part(box(-16.1, -8.5, -44.5, -35), 0, 16),
        part(box(-16.3, -8.3, -44.5, -27), 16, 18, 2, 'gabled'),
        # The new wing: the long block with its roof plant, the lower rounded end, and the wall that closes it.
        part(s.ring([(-46.2, -41.2), (-46.4, -53), (17.4, -54.9), (17.4, -41.4)]), 0, 14),
        part(box(-24, -17, -47.5, -43), 14, 15.4),
        part(box(4, 9, -47, -43), 14, 15.2),
        part(s.ring(end), 0, 11),
        part(box(27, 33, -37, -32), 11, 13),
        part(box(39.6, 41.9, -45, -30.4), 0, 12.5),
    ]
    outline = s.ring([(-46, -19.3), (-46, -35), (-46.2, -41), (-46.4, -53), (17.4, -54.9)] + end[2:18]
                     + [(19.9, -30.8), (19.9, -19.3), (-6.1, -19.3), (-6.1, -17.4), (-19.6, -17.4), (-19.6, -19.3)])
    # The front: straight parapet, three rows of windows, the higher centre with its tall bay.
    mark = ['....###....',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 33.3, 'g': mark}
