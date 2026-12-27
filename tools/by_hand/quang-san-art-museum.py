"""Quang San Art Museum, 189B/3 Nguyen Van Huong, Thao Dien, Ho Chi Minh City: a long private museum on the Saigon River.

A raised ground floor behind columns, two gallery floors with a terrace round them, and a set-back top storey with a
rounded end to the east under a flat, overhanging roof. Along the river the eastern half has three wide windows on
each floor; the western half has one long glazed box that stands out over a recessed floor.

Measured: the plan (46 by 12.5 m), the top storey and the roof box, off an Esri satellite image; OpenStreetMap does
not map the building. Estimated: the heights, from the storeys in one aerial photograph from the north-east (mia.vn),
at 3.6 to 4 m each. The south side was seen only from above and is drawn plain.

`along` runs up the river, east-north-east; `out` runs away from it, to the south-south-east, from the record's pin,
which stands at the river front of the building.
"""

def draw(h):
    s = h.site(69)
    foot = s.ring([(-18.9, -1.5), (27, -1.5), (27.4, 10.9), (-18.4, 11.8)])
    p = [
        h.part(s.box(-17, 24.5, 1.4, 10.6), 0, 4),                          # ground floor, set back
        h.part(s.box(-18.6, 27, -3.2, 11.4), 3.6, 4.2),                     # the terrace slab over it
        h.part(s.box(-17, 24.6, .4, 11.3), 4.2, 11),                        # the two gallery floors
        h.part(s.box(3.4, 24.6, -.8, .4), 4.2, 11),                         # brought forward behind the window frames
        h.part(s.box(-17, 3.4, -1.4, .4), 7.6, 11),                         # the long glazed box
        h.part(s.box(-17, 24.6, -1.5, -1.2), 11, 11.9),                     # parapet, river side
        h.part(s.box(-17, 24.6, 11, 11.3), 11, 11.9),                       # parapet, south side
        h.part(s.box(-18.9, -17.4, -1.5, 11.8), 0, 11.9),                   # the west end wall
        h.part(s.box(25.6, 27.2, -.6, 10.9), 0, 11.4),                      # the east end wall, standing free
        h.part(s.box(24.6, 25.6, 2.5, 8), 0, 10.8),
    ]
    # the frame round the three windows of the eastern half
    for a in (3.4, 10.4, 17.4, 23.8):
        p.append(h.part(s.box(a, a + .8, -1.5, .4), 4.2, 11))
    p.append(h.part(s.box(3.4, 24.6, -1.5, .4), 7.3, 8.2))
    p.append(h.part(s.box(3.4, 24.6, -1.5, .4), 10.4, 11))
    # the columns below
    for i in range(8):
        a = -16.6 + i * 5.8
        p.append(h.part(s.box(a - .25, a + .25, -2.4, -1.9), 0, 3.6))
    # the top storey, round at the east end, its roof slab and the box on it
    def rounded(west, r, c, a):
        import math
        t = [math.radians(-90 + 180 * i / 16) for i in range(17)]
        return s.ring([(west, c - r)] + [(a + r * math.cos(x), c + r * math.sin(x)) for x in t] + [(west, c + r)])
    p.append(h.part(rounded(-13.6, 4, 6.5, 18.6), 11, 14.4))
    p.append(h.part(rounded(-14.4, 4.8, 6.5, 18.6), 14.4, 14.9))
    p.append(h.part(s.box(13.8, 20.2, 3.6, 10.6), 14.9, 16.8))
    return {'o': [foot], 'p': p, 'v': 195, 'g': [
        '..###......',
        '.#########.',
        '.#.##.##.#.',
        '###########',
        '#.#.#.#####',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#......',
        '###########',
        '.#..#..#..#']}
