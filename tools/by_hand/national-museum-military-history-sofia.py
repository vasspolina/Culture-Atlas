"""National Museum of Military History, ul. Cherkovna 92, Sofia: the long four-storey main building on the street side of
the open-air park of tanks and aircraft, and the lower hall with a portico to the south of it.

Measured: both plans, from OpenStreetMap (ways 112227046 and 112227054, the first marked as four storeys), with the ends
of the main building and the breaks in the roofs corrected from above (Esri World Imagery and the museum's own drone
photograph). Seen: the entrance front, the south-west corner and the portico of the south hall. No height is published:
the main building's 14.8 m to the eave and 17 m to the ridge come from its four storeys, the hall's 4.5 to 9 m from its
doors. The low block at the north end was seen only from above and its 8 m are a guess. A third blue-roofed building to
the west, seen only from above, is left out.

`along` runs south down the entrance front from its north end (bearing 175.6), `out` runs west, into the park.
"""


def draw(h):
    s = h.site(175.6, 42.689057, 23.351250)
    b, part = s.box, h.part
    p = [
        # The main building under one long hipped roof.
        part(b(-6, 73.5, -17.2, 0), 0, 14.6),
        part(b(-7, 74.5, -18.1, .9), 14.6, 17, 2.4, 'hipped'),
        # The ground storey standing forward on each side of the entrance.
        part(b(5, 36, 0, 2.3), 0, 4.4),
        part(b(5, 36, 0, 2.8), 4.4, 4.9),
        part(b(46, 73.5, 0, 1.7), 0, 4.1),
        part(b(46, 73.5, 0, 2.7), 4.1, 4.7),
        # The entrance: a pointed stair bay with a balcony, rising past the eave.
        part(s.ring([(33.5, 0), (40.5, 5), (42, 0)]), 0, 11.2),
        part(s.ring([(33.5, 0), (40.5, 5), (43, 0)]), 11.2, 12.3),
        part(s.ring([(33.5, 0), (39, 4), (41.5, 0)]), 12.3, 14.6),
        part(s.ring([(32.8, -3), (32.8, .3), (40.8, 5.8), (43.4, .3), (43.4, -3)]), 14.6, 16.6),
        # The porch, turned out of the front: its glass, its corner post, its flat roof.
        part(s.ring([(38.5, 2), (40, 5.5), (45, 2.5), (45, 0), (40, 0)]), 0, 8),
        part(s.ring([(40.2, 9), (41.2, 9.5), (41.7, 8.7), (40.7, 8.2)]), 0, 8),
        part(s.ring([(45.7, 5.7), (46.7, 6.2), (47.2, 5.4), (46.2, 4.9)]), 0, 8),
        part(s.ring([(37.4, 2.5), (40.6, 9.9), (47.6, 5.7), (45, 0), (39, 0)]), 8, 9.2),
        # The low block at the north end and the passage to it.
        part(b(-14, -6, -13.2, 2), 0, 4),
        part(b(-28.5, -14, -13.2, 3), 0, 9.6, 1.8, 'hipped'),
    ]
    # The south hall, on its own line (bearing 104; its `out` faces south).
    t = h.site(104, 42.68839722, 23.35071111)
    c = t.box
    p += [
        part(c(-5, 11.8, 16, 32.2), 0, 7.5, 2, 'gabled'),
        part(c(3, 26, 16.1, 32.6), 0, 6.4, 1.9, 'gabled'),
        part(c(33.2, 55.5, 16.4, 32), 0, 6.4, 1.9, 'gabled'),
        part(c(17.9, 33.2, 15.4, 32.4), 0, 6.2),
        part(c(17.5, 33.6, 15, 32.8), 6.2, 7.6),
        part(c(18.2, 33, 15.6, 32.2), 7.6, 8.8, 1.2, 'hipped'),
        # Its porticoes: piers and a deep fascia with a low pediment, south and north.
        part(c(19, 20.2, 32.4, 34.6), 0, 6.2), part(c(26.2, 27.4, 32.4, 34.6), 0, 6.2),
        part(c(18.7, 27.7, 32.4, 34.8), 6.2, 7.6), part(c(18.7, 27.7, 27, 34.8), 7.6, 8.9, 1.3, 'hipped'),
        part(c(18.5, 25.6, 13.2, 15.4), 0, 7.2),
    ]
    outline = [s.ring([(-28.5, -13.2), (-28.5, 3), (-14, 3), (-14, 2), (-6, 2), (-6, 0), (5, 0), (5, 2.8), (36, 2.8), (40.6, 9.9),
                       (47.6, 5.7), (46, 2.7), (73.5, 2.7), (73.5, -17.2), (-6, -17.2), (-6, -13.2)]),
               t.ring([(-5, 15.6), (11.8, 15.6), (18.5, 15.4), (18.5, 13.2), (25.6, 13.2), (25.6, 15.4), (33.2, 15.4), (33.2, 16.4),
                       (55.5, 16.4), (55.5, 32), (33.2, 32.4), (27.7, 32.4), (27.7, 34.8), (18.7, 34.8), (18.7, 32.6), (-5, 32.4)])]
    # The entrance front: bands of windows, the pointed bay and porch in the middle.
    mark = ['....###....',
            '###########',
            '###########',
            '#.#.#.#...#',
            '#######.###',
            '#.#.#.#...#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#.###']
    return {'o': outline, 'p': p, 'v': 86, 'g': mark}
