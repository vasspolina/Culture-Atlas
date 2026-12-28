"""Onomichi City Museum of Art in Senkoji Park: the tile-roofed museum of 1980 and Tadao Ando's glass wing of 2003.

From photographs of the north and west fronts (SETOUCHI ARCHI-TOURISM), two views from the hill above (the same site and
the prefecture's page), the museum's own ground-floor plan and two aerial pictures. The plan gives the two exhibition
rooms of the wing, set at an angle with the open entrance between them, the link and the plant rooms. Everything is
placed by the aerial picture of Japan's mapping agency; OpenStreetMap's outlines stand about 4 m north of it. No height is published:
the wing 9 m, the old eaves 7.5 m, the ridge 13.4 m, the link 5.5 m and the plant room 2.8 m are read from the photographs.
`along` runs east (81 degrees), `out` runs south; the ground is drawn flat at the level of the entrance.
"""


def draw(h):
    s = h.site(81, 34.409917, 133.1958)
    p = [
        # The old museum: walls under a wide hipped roof, and its plant room on the east.
        h.part(s.box(-19, 11.4, -1.2, 17), 0, 7.8),
        h.part(s.box(-21, 13.5, -3.5, 19.3), 7.5, 13.4, 5.7, 'hipped'),
        h.part(s.box(11.4, 18, 2, 10.5), 0, 3),
        # The link behind the entrance.
        h.part(s.box(-9.6, 2.5, -7, -1.2), 0, 5.5),
        # The wing: two glazed rooms with the way in between them, the concrete wall behind and the roof over all.
        h.part(s.box(-26, -5.6, -15.8, -7.6), 0, 8.5),
        h.part(s.ring([(-0.8, -15.8), (19.8, -12.3), (19.4, -5.3), (-0.8, -7.4)]), 0, 8.5),
        h.part(s.ring([(-28, -17.6), (-2, -17.6), (22, -13.6), (21.4, -5.2), (3, -7.2), (-28, -7.4)]), 8.5, 9),
        h.part(s.box(-28, -9.6, -7.8, -7.2), 0, 9.2),
        h.part(s.box(-27.6, -21.5, -7.2, -2.5), 0, 2.8),
        # The free-standing wall before the east room.
        h.part(s.box(1, 21.5, -18.3, -17.9), 0, 3),
    ]
    o = [(-28, -17.6), (-2, -17.6), (22, -13.6), (21.4, -5.2), (13.5, -5.8), (13.5, 2), (18, 2), (18, 10.5), (13.5, 10.5), (13.5, 19.3), (-21, 19.3), (-21, -2.5), (-28, -2.5)]
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '...........',
            '###########',
            '.####.####.',
            '.####.####.',
            '.####.####.']
    return {'o': [s.ring(o)], 'p': p, 'v': 200, 'g': mark}
