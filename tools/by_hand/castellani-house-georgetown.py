"""Castellani House, Georgetown: a white timber house with a stair tower, the National Gallery of Art of Guyana.

Cesar Castellani, about 1878 to 1882; a third floor added in part in 1942, altered by Hugh McGregor Reid in 1965
(National Trust of Guyana). The outer rectangle (32 by 19 m) is OpenStreetMap's. The parts are read from the National
Trust's photographs of the west front and the south-west corner and from Esri's aerial picture. No height is published:
eaves 10.6 m, ridge 13.1 m and tower 13.0 m to its eaves are scaled from the width of the front, good to about 1 m.
The east side was seen only from above; its lower roof is an estimate. The radio mast is left out.

`along` runs south-south-west down the length of the house, `out` west to the drive.
"""


def draw(h):
    s = h.site(195.3, 6.8059422, -58.1495914)
    p = []
    west, east = 285.3, 105.3

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)

    # South part: third floor, off-centre ridge, long slope to the east.
    box(-3.0, 15.4, 1.6, 5.4, 3.4, 10.4)
    box(-3.0, 15.4, -7.4, 1.6, 3.4, 8.6)
    box(-3.0, 16.1, 1.6, 6.4, 10.4, 13.1, 2.5, 'skillion', west)
    box(-3.0, 16.1, -7.8, 1.6, 8.6, 13.1, 4.5, 'skillion', east)
    box(-3.0, 15.4, -7.4, 2.4, 0, 3.4)
    box(7.8, 15.4, 2.4, 5.4, 0, 3.4)
    # The gallery on posts along its west side.
    box(-2.2, 7.8, 5.4, 7.8, 3.4, 6.6)
    box(-2.4, 8.2, 5.4, 8.3, 6.6, 7.6, 0.9, 'skillion', west)
    for a in (-0.4, 2.2, 4.8, 7.4):
        box(a, a + 0.4, 7.4, 7.8, 0, 3.4)
    # North part, standing further out, with its own roof.
    box(-14.0, -2.2, 2.6, 7.8, 0, 10.6)
    box(-14.0, -2.2, -7.4, 2.6, 0, 8.6)
    box(-14.8, -1.6, 2.6, 8.8, 10.6, 13.0, 2.2, 'skillion', west)
    box(-14.8, -1.6, -7.8, 2.6, 8.6, 13.0, 4.4, 'skillion', east)
    # Lower rooms along the east side and at the north end.
    box(-14.0, 15.4, -9.5, -7.4, 0, 7.0)
    box(-14.4, 15.8, -9.7, -7.4, 7.0, 7.8, 0.7, 'skillion', east)
    box(-17.2, -14.0, -6.5, 6.6, 0, 6.2)
    box(-17.7, -14.0, -7.0, 7.1, 6.2, 7.6, 1.3, 'skillion', 15.3)
    # Stair tower with its railed roof and cupola.
    box(-10.0, -5.4, 5.6, 9.8, 0, 13.0)
    box(-10.7, -4.7, 4.9, 10.5, 13.0, 13.4)
    ring, hole = s.box(-10.2, -5.2, 5.4, 10.0), s.box(-10.05, -5.35, 5.55, 9.85)
    p.append([[ring, hole[::-1]], 14.2, 14.35, 0, '', None, 0])
    for a in (-10.2, -5.35):
        for o in (5.4, 9.85):
            box(a, a + 0.15, o, o + 0.15, 13.4, 14.2)
    box(-8.7, -6.7, 6.7, 8.7, 13.4, 14.8)
    box(-9.0, -6.4, 6.4, 9.0, 14.8, 15.1)
    # Entrance porch at its foot.
    box(-10.8, -5.6, 9.8, 13.0, 2.6, 3.7, 1.0, 'hipped')
    for a in (-10.6, -6.1):
        box(a, a + 0.3, 12.5, 12.8, 0, 2.6)
    outline = [(-17.2, -6.5), (-14, -6.5), (-14, -9.5), (15.4, -9.5), (15.4, 5.4), (7.8, 5.4), (7.8, 7.8), (-5.4, 7.8), (-5.4, 12.8),
               (-10.6, 12.8), (-10.6, 7.8), (-14, 7.8), (-14, 6.6), (-17.2, 6.6)]
    mark = ['...#.......',
            '..###......',
            '..#.#......',
            '..#####....',
            '.##########',
            '.####.#.#.#',
            '###########',
            '###.#.#.#.#',
            '###########',
            '##..#.#.###',
            '##..#.#.###']
    # From the drive on the south-west, as in the National Trust's photograph.
    return {'o': [s.ring(outline)], 'p': p, 'v': 65, 'g': mark}
