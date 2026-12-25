"""President's House Site, South 6th and Market Streets, Philadelphia (Independence National Historical Park): the
open-air memorial "The President's House: Freedom and Slavery in the Making of a New Nation" (Kelly/Maiello
Architects, opened 2010) on the footprint of the house where Washington and Adams lived as president (demolished
1832). It is no roofed building: brick walls standing at several heights along the old outline, white door and window
frames, the entrance portal with a pediment on Market Street, tall chimney piers, a curved wall for the bow window and
a glass vitrine over the 2007 excavation.

Sources: OpenStreetMap way 87325590 ("President's House", historic=ruins, the site, about 14 by 21 m) and the four
wall ways inside it (1547240676 to 1547240679); their positions are kept here. Photographs on the Association for Public
Art page: the Market Street front seen from across the street (north), the walls seen from the north-east, the
vitrine from inside. NPS page: "low brick walls, a door, and window frames".

No height is published. Estimated from the photographs (people and railings for scale): low walls 1.2 m, the tall
east wall 3.5 m, inner walls 2.5 to 3 m, frames 4 m, portal pediment 5 m, chimney piers 6 to 6.5 m, vitrine 3 m. The
positions of frames, portal, chimneys and vitrine along the front are read from the street photograph.

Frame: origin at the pin (centre of the site); `along` runs east (bearing 99.8) with Market Street, `out` runs south,
so the Market Street front is at out = -10.5 and the rear at out = +10.8. The front faces north; the camera looks south.
"""


def draw(h):
    s = h.site(99.8, 39.9504646, -75.150089)
    P = h.part
    outline = s.ring([(-7.1, -10.5), (7.1, -10.5), (7.0, 2.5), (7.2, 10.7), (-7.1, 10.8)])

    def frame(a0, a1, out0=-10.5, out1=-9.9, lo=1.2, hi=4.0):
        return [P(s.box(a0, a0 + 0.25, out0, out1), lo, hi),
                P(s.box(a1 - 0.25, a1, out0, out1), lo, hi),
                P(s.box(a0, a1, out0, out1), hi - 0.3, hi)]

    parts = [
        # Market Street front: low brick wall either side of the portal
        P(s.box(-7.1, -1.9, -10.5, -9.9), 0, 1.2),
        P(s.box(0.5, 7.1, -10.5, -9.9), 0, 1.2),
        # the tall east wall (the panel wall), and its south end pier
        P(s.box(6.4, 7.1, -9.9, -2.4), 0, 3.5),
        P(s.ring([(6.4, 0.0), (6.4, 2.6), (7.0, 2.5), (7.1, 0.0)]), 0, 3.5),
        # the west wall along 6th Street, low
        P(s.box(-7.1, -6.5, -9.9, 2.5), 0, 1.2),
        # cross wall at the back of the front rooms, and the partition by the vitrine
        P(s.box(2.7, 6.4, -3.1, -2.4), 0, 2.5),
        P(s.box(-6.5, -4.3, -2.9, -2.4), 0, 2.5),
        P(s.ring([(-0.6, -5.5), (0.1, -5.5), (0.2, 0.0), (-0.5, 0.0), (-0.5, -2.4), (-2.5, -2.4), (-2.5, -3.0),
                  (-0.5, -3.1)]), 0, 2.5),
        # curved wall of the bow window
        P(s.ring([(-6.8, 4.2), (-6.8, 5.8), (-4.7, 7.7), (-2.4, 7.7), (-0.4, 5.7), (-0.4, 4.3), (-0.9, 4.4),
                  (-0.9, 5.4), (-2.5, 7.1), (-4.6, 7.1), (-6.3, 5.5), (-6.3, 4.3)]), 0, 3.0),
        # chimney piers
        P(s.box(3.5, 4.4, -6.2, -5.2), 0, 6.0),
        P(s.box(-5.1, -4.1, -6.2, -5.2), 0, 6.0),
        P(s.box(-7.1, -5.9, -4.0, -2.9), 0, 6.5),
        # glass vitrine over the excavation, with its dark roof
        P(s.box(0.2, 3.4, -8.6, -4.0), 0, 3.0),
        # entrance portal: steps, posts and pedimented porch
        P(s.box(-2.4, 1.0, -11.8, -10.5), 0, 0.35),
        P(s.box(-1.9, -1.6, -10.6, -10.3), 0.35, 4.2),
        P(s.box(0.2, 0.5, -10.6, -10.3), 0.35, 4.2),
        P(s.box(-1.9, -1.6, -8.3, -8.0), 0.35, 4.2),
        P(s.box(0.2, 0.5, -8.3, -8.0), 0.35, 4.2),
        P(s.box(-2.0, 0.6, -10.7, -7.9), 4.2, 5.0, 0.7, 'gabled'),
    ]
    # white window frames on the front wall, east and west of the portal
    parts += frame(1.5, 3.0) + frame(-4.0, -2.6) + frame(-6.6, -5.3)
    mark = [
        '.#.........',
        '.#...#...#.',
        '.#..#.#..#.',
        '.#.#####.#.',
        '##.#...#.##',
        '##.#...#.##',
        '##.#...#.##',
        '##.#...#.##',
        '#..#...#..#',
        '####...####',
        '###########',
    ]
    return {'o': [outline], 'p': parts, 'v': 189.8, 'g': mark}
