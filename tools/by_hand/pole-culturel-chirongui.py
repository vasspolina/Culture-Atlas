"""Pôle culturel Moussa Tchangalana, Chirongui: the town's theatre and cinema, opened in 2017: a tall white hall with a red
entrance box, and beside it a low wing under a deep orange-edged canopy on posts, with an upper room at the south-west end.

Plan: OpenStreetMap's outline (way 833662825, drawn from the IGN aerial of 2016, with the arts-centre node inside it),
40 by 22 m. No sharp aerial picture is served here, so the split into hall, low wing and upper room is read from the
photographs: Mayotte Hebdo, Le Journal de Mayotte, Mayotte la 1ère and L'Info Kwezi, all showing the name on the hall wall.
No height is published. Read from the photographs against the cars, doors and people: the canopy 3.3 m, the entrance box
about 5.5 m, the upper room about 7.5 m, the hall about 9 m (a little over two and a half times the canopy).
Estimated: the hall's share of the length (24 of 40 m), the depth of the canopy (3 m at the front, 4 m at the end), the
size of the upper room. That the front faces north-west is taken from the blurred aerial (hall roof at the north-east end).
Left out: the louvred screens, the lettering; the upper room's roof is drawn level though it tilts.
The frame stands at the building's west corner: `along` runs north-east (bearing 49.9) with the front, `out` runs back.
"""


def draw(h):
    s = h.site(49.9, -12.935656, 45.1491184)
    p = [
        h.part(s.box(16, 40, 3, 22), 0, 9),                    # the hall
        h.part(s.box(28, 37, 0, 3), 0, 5.5),                   # the red entrance box
        h.part(s.box(4, 16, 3, 22), 0, 3.6),                   # the low wing
        h.part(s.ring([(0, 0), (28, 0), (28, 3), (4, 3), (4, 22), (0, 22)]), 3.3, 3.7),   # the canopy
        h.part(s.box(4, 15, 3, 14), 3.6, 7.2),                 # the upper room
        h.part(s.box(3, 16, 1.5, 15), 7.2, 7.5),               # its overhanging roof
    ]
    for a, o in ((0.5, 0.5), (6, 0.5), (11.5, 0.5), (17, 0.5), (22.5, 0.5), (0.5, 7.5), (0.5, 14.5), (0.5, 21.5)):
        p.append(h.part(s.circle(a, o, 0.15, 8), 0, 3.3))      # the canopy's posts
    o = [(0, 0), (40, 0), (40, 22), (0, 22)]
    # The tall hall with its entrance box, the canopy and the upper room to the right.
    mark = ['...........',
            '#######....',
            '#######....',
            '#######.###',
            '#######.###',
            '###########',
            '.###.######',
            '.###.......',
            '.###.#.#.#.',
            '.###.#.#.#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 140, 'g': mark}
