"""Toyama Prefectural Museum of Art and Design (2017): a parabola in plan, cut by a tall glass front, with a garden on the roof.

By Hiroshi Naito. The builders' prize report (Nikkenren, ACe, August 2020) describes the plan: the curve is cut on the line that
faces the Tateyama mountains, the galleries stand on the upper floors, and stairs outside climb round it to the roof park. The
ground outline is OpenStreetMap's; roofs and terraces are placed between two aerial pictures, and the shapes come from the
photographs in that report, on the museum's site and at artscape.jp. No height is published. These are estimated against the
length of the glass front: roof 19 m, floors at 4.2 and 12.5 m, lift tower 23 m, corner stair 21.8 m. The long north terrace
falls from about 13 m to 5 m at the river dyke, read from one photograph and the shadows on it.
`along` runs east-south-east (118.8 degrees), towards the canal; `out` runs south-south-west.
"""

def draw(h):
    s = h.site(118.8, 36.71085, 137.210173)
    north = [(-32, -34.5), (-15, -36.5), (0, -36), (14, -34), (28, -31.3)]
    south = [(37.8, 43), (20, 38.5), (0, 31.5), (-16, 24.2), (-30, 15), (-40, 5.5), (-44, 0.8)]
    glass = [(28, -29), (31.7, -15.7)]
    low = [(24, -30), (27, -15.7), (32.5, 37)] + south[1:]
    slope = h.part(s.ring([(12, -34.2), (0, -36), (-15, -36.5), (-32, -34.5), (-35, -26), (-42, -38.7), (-28, -42), (-14.2, -44.6), (12, -45.8)]), 0, 13, 8, 'skillion')
    slope[5] = 298.8
    p = [
        # The main body: the upper floors reach out over a set-back ground floor.
        h.part(s.ring(north[:-1] + low), 0, 4.2),
        h.part(s.ring(north + glass + south), 4.2, 19),
        # The garden on the roof, the lift tower and the glazed stair at the corner.
        h.part(s.ring([(-24, -28.5), (0, -30), (19, -26.5), (19.5, -20), (26, -17), (31, 36.5), (18, 33.5), (0, 26.5), (-20, 17.5), (-33, 7)]), 19, 19.6),
        h.part(s.box(26, 30, -21, -17), 19, 23),
        h.part(s.ring([(19, 34.8), (36.8, 39.4), (37.8, 43), (20, 38.5)]), 19, 21.8),
        # The white box at the north end of the glass front.
        h.part(s.ring([(28.3, -28.9), (35.5, -26.5), (31.9, -15.7), (27, -16.5)]), 4.2, 13.8),
        h.part(s.ring([(24, -30), (28.3, -28.9), (33, -26), (30, -17), (26, -17)]), 0, 4.2),
        # The terraces: high at the north-east, falling west to a broad deck level with the dyke.
        h.part(s.ring([(12, -45.8), (25.3, -46.4), (28, -31.3), (14, -34), (12, -34.2)]), 0, 13),
        slope,
        h.part(s.ring([(-42, -38.7), (-53, -33.6), (-57.9, -29.3), (-59.9, -19.7), (-55.5, -8.5), (-44, 0.8), (-32, -34.5), (-35, -26)][:6] + [(-32, -34.5)]), 0, 5),
        # Two glass bays in the curved south wall.
        h.part(s.ring([(-25, 18.5), (-14.5, 29.3), (-12, 26)]), 4.2, 17.5),
        h.part(s.ring([(1, 31.8), (6.5, 36.5), (8, 34.3)]), 10, 17.5),
    ]
    for i in range(8):                             # columns under the glass front
        o = -11 + i * 7.2
        a = 31.2 + (o + 15.7) * 0.105
        p.append(h.part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 0, 4.2))
    o = [(-57.9, -29.3), (-53, -33.6), (-42, -38.7), (-28, -42), (-14.2, -44.6), (12, -45.8), (25.3, -46.4), (28.3, -28.9), (35.5, -26.5), (31.7, -15.7),
         (37.8, 43), (20, 38.5), (0, 31.5), (-12, 26), (-14.5, 29.3), (-25, 18.5), (-40, 5.5), (-55.5, -8.5), (-59.9, -19.7)]
    mark = ['.......#...',
            '#########..',
            '#.#.#.#.###',
            '#.#.#.#####',
            '#.#.#.#####',
            '#.#.#.#####',
            '###########',
            '.#..#..#...']
    return {'o': [s.ring(o)], 'p': p, 'v': 285, 'g': mark}
