"""Lillehammer Art Museum, on Stortorget: the first building by Erling Viksjø (early 1960s, shared with the cinema) and
two additions by Snøhetta, the curved wooden house of the early 1990s on the square and the polished steel hall of 2016.

The wooden house leans out over a glazed ground floor, its front running in shallow curves with one step in it, and a
wedge of skylights on its roof. A narrow bridge joins it to the old block behind, whose roof carries four long
rooflights. The steel box of the Weidemann hall sits over a set-back glass storey on the old block's east end.

Measured: the outlines from OpenStreetMap; every roof height from the Norwegian mapping authority's open 1 m surface
model (hoydedata.no). Heights count from the square: the ground behind, round the steel box, lies about 4.5 m higher,
which the flat ground of the drawing cannot show. Seen in photographs: the wooden front and the steel box from two sides
(Flickr). Estimated: how far the ground floors stand back, and the level of the overhangs.

`along` runs with the back wall of the wooden house, from west to east; `out` runs south, to the square.
"""


def draw(h):
    s = h.site(68.2, 61.11556, 10.46389)
    part = h.part
    front = [(-22.1, 0.5), (-21.3, 6.5), (-18.4, 8.0), (-15.9, 9.0), (-13.2, 9.6), (-10.5, 10.0), (-10.4, 11.3), (-6.9, 12.9),
             (-3.4, 13.7), (1.5, 14.2), (6.2, 14.3), (10.0, 15.1), (13.0, 16.4), (15.9, 17.9), (15.9, 19.8), (19.4, 22.0),
             (21.5, 22.9), (24.0, 23.1), (27.5, 23.1), (30.4, 22.6), (33.8, 21.7), (35.2, 23.4), (39.7, 22.5), (45.1, 19.5),
             (45.3, 1.1), (42.4, 1.0), (42.4, 1.6)]
    p = [
        # The wooden house: the glazed ground floor, the gallery floor leaning out over it, and its east half to the ground.
        part(s.ring([(-15.0, 0.8), (-14.6, 6.6), (-9.6, 8.0), (1.5, 11.0), (8.0, 11.4), (15.9, 15.0), (15.9, 0.8)]), 0, 3.6),
        part(s.ring([(15.9, 0.8)] + front[13:-2] + [(42.4, 1.6)]), 0, 10.1),
        part(s.ring(front[:14] + [(15.9, 0.8)]), 3.6, 10.1),
        # The wedge of skylights.
        part(s.ring([(-17.0, 2.9), (18.4, 2.9), (18.4, 11.2), (11.0, 10.6), (-2.0, 8.8), (-17.0, 6.2)]), 10.1, 11.1),
        part(s.ring([(-9.5, 5.0), (18.0, 5.0), (18.0, 9.4), (9.0, 9.2), (-2.0, 7.8), (-9.5, 6.6)]), 11.1, 12.3),
        part(s.box(34.2, 37.4, 11.0, 16.6), 10.1, 11.4),
        # The bridge to the old block.
        part(s.box(-8.9, -2.8, -11.8, 0.9), 3.4, 8.8),
        # The old block, its four rooflights and the bar that closes three of them.
        part(s.ring([(-15.3, -11.7), (17.6, -11.8), (16.9, -36.7), (-14.9, -37.2)]), 0, 9.0),
        part(s.box(16.8, 25.6, -33.2, -27.8), 0, 8.1),
        part(s.box(-3.4, 11.4, -17.2, -15.2), 9.0, 10.7),
    ]
    for a in (-9.0, -2.8, 4.0, 10.2):
        p.append(part(s.box(a - 1.3, a + 1.3, -32.6, -17.2), 9.0, 10.7))
    p += [
        # The steel box over its glass storey.
        part(s.box(17.0, 25.4, -27.8, -13.6), 0, 8.0),
        part(s.box(17.0, 27.7, -28.0, -11.6), 8.0, 13.8),
    ]
    outline = s.ring(front + [(-2.9, 0.8), (-2.7, -11.5), (27.4, -11.7), (27.6, -27.8), (25.5, -27.8), (25.6, -33.1),
                              (16.8, -33.1), (16.9, -36.7), (-14.9, -37.2), (-15.3, -11.7), (-8.8, -11.6), (-9.0, 0.7)])
    # Its mark: the steel box behind, the leaning wooden front with its step, the glass and posts below.
    mark = ['.......####',
            '.......####',
            '..#########',
            '####.######',
            '####.######',
            '.###.######',
            '.###.######',
            '..#.#.#.###',
            '..#.#.#.###']
    # From the square, looking north and a little west.
    return {'o': [outline], 'p': p, 'v': 345, 'g': mark}
