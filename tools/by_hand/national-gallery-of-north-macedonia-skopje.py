"""National Gallery of North Macedonia, Skopje: the Daut Pasha Hammam, an Ottoman double bath of brick and stone.

A high hall under two great domes fills the west end. East of it lie the lower bath rooms, under eleven smaller domes of
different sizes, each on its own low drum, and a lean-to with a gabled doorway runs along the east end.

Measured: the bearing and position from OpenStreetMap; the size, the wall lines, and the place and width of every dome
from Esri's aerial picture (the mapped rectangle, 41 by 28 m, is about 2 m short each way).
Seen in photographs: the east end, the north side and the north-east corner from a height (Flickr).
Estimated: every height, scaled from the photographs against the great dome's width (hall wall 8.4 m, great domes about
15 m). The south side is known from above only.

`along` runs from the high hall to the lean-to, east-south-east; `out` runs to the right of that, south-south-west.
"""


def draw(h):
    s = h.site(112.5, 41.9986787, 21.4354288)
    part = h.part

    def dome(a, o, r, base, drum, top, n=8):
        """A drum, eight-sided, and the dome on it."""
        k = 1.1
        return [part(s.circle(a, o, r * k, n), base, drum), part(s.circle(a, o, r, 24), drum, top, top - drum, 'dome')]

    p = [
        part(s.box(0.5, 15.8, -30.3, 0.9), 0, 8.4),             # the high hall
        part(s.box(15.8, 39.3, -26.6, 0.9), 0, 5.6),            # the bath rooms
        part(s.box(19.0, 25.6, -30.0, -26.6), 0, 5.6),          # the block standing forward on the north side
        [[s.ring([(39.3, -26.0), (43.6, -26.0), (42.0, 0.9), (39.3, 0.9)])], 0, 5.0, 1.4, 'skillion', 112.5, 0],  # the lean-to
        [[s.box(39.6, 43.4, -18.6, -15.2)], 0, 5.9, 0.9, 'gabled', 22.5, 0],            # its doorway
    ]
    p += dome(7.9, -21.0, 6.3, 8.4, 10.3, 15.0)
    p += dome(7.9, -7.0, 5.9, 8.4, 10.1, 14.6)
    for a, o, r in ((19.8, -19.4, 3.2), (19.8, -8.9, 3.2)):
        p += dome(a, o, r, 5.6, 7.5, 9.8)
    p += dome(30.9, -7.4, 3.5, 5.6, 7.2, 9.7)
    p += dome(24.4, -1.9 - 0.7, 2.8, 5.6, 7.0, 9.1)
    p += dome(29.8, -20.3, 2.7, 5.6, 7.0, 9.1)
    p += dome(36.6, -2.3, 2.3, 5.6, 6.5, 8.4)
    p += dome(36.1, -23.2, 2.1, 5.6, 6.5, 8.2)
    p += dome(36.0, -17.9, 1.8, 5.6, 6.4, 7.9)
    p += dome(36.4, -13.0, 1.7, 5.6, 6.4, 7.8)
    p += dome(25.8, -13.0, 1.2, 5.6, 6.4, 7.5)
    p += dome(22.3, -27.6, 1.9, 5.6, 6.4, 8.1)
    ring = s.ring([(0.5, -30.3), (15.8, -30.3), (15.8, -26.6), (19.0, -26.6), (19.0, -30.0), (25.6, -30.0), (25.6, -26.6), (39.3, -26.6), (39.3, -26.0),
                   (43.6, -26.0), (42.0, 0.9), (0.5, 0.9)])
    # Its mark: the great dome on its hall and the small domes stepping down beside it.
    mark = ['.......#...',
            '.....#####.',
            '....#######',
            '..#.#######',
            '.###.......',
            '.###.######',
            '.....######',
            '###########',
            '#####.##.##',
            '##.##.##.##',
            '##.########']
    # From the north-east, over the garden.
    return {'o': [ring], 'p': p, 'v': 215, 'g': mark}
