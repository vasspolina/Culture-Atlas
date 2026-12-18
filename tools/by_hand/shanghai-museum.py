"""Shanghai Museum, 201 Renmin Avenue, People's Square (Xing Tonghe, Shanghai Modern Architectural Design; built
August 1993 to October 1996). The record also names Shanghai Museum East in Pudong; the pin is on the People's Square
building, which is what is drawn here.

"Round sky, square earth": a square base under a round drum, shaped after a bronze ding, with four arches on the
roof, one over each face. Published: 29.5 m high, five floors above ground and two below, 39,200 m2 (Wikipedia, MIT
Dome record). From the photographs (Wikimedia Commons, "Shanghai Museum exterior 1.jpg", the south side from the
Yan'an Road green with the low wings either side, and "Shanghai Museum exterior 5.jpg", the north entrance with the
stone beasts on Renmin Avenue): the square base, recessed glass in the middle of each face, the drum widening upward
like a bowl over the corner blocks, and the arches standing in from the rim. The footprint is OpenStreetMap's outline
(way 161090899, named Shanghai Museum): the square 81.5 m a side, with the long low band of wings across its south
side, 131.7 m. The drum's 40 m radius is OpenStreetMap's round part (mapped at 24 m). Estimated from the photographs,
scaled to the published 29.5 m at the arches' tops: the wings 6.5 m, the base 8 m, the corner blocks 13 m, the drum
from 13 m to 25 m, the arches about 16 m wide and 4.5 m high, standing about 26 m from the centre.

`along` runs with the north face on Renmin Avenue, from west to east (bearing 53); `out` runs south, away from the
avenue, square to it; (0, 0) is the middle of the square. The square runs from along -41 to 41 and out -41 to 41.
"""


def draw(h):
    s = h.site(53, 31.230269, 121.470916)
    part = h.part
    p = []
    # The ground: the low band of wings across the south side, and the square base under everything.
    p.append(part(s.box(-65.6, 66.0, 10.6, 44.3), 0, 6.5))
    p.append(part(s.box(-41.0, 41.0, -41.0, 41.0), 0, 8.0))
    # Above it, a stone block on each corner, with the glass set back in the middle of each face between them.
    g = 7.0     # half the width of the glass bay
    for a0, a1 in ((-41.0, -g), (g, 41.0)):
        for o0, o1 in ((-41.0, -g), (g, 41.0)):
            p.append(part(s.box(a0, a1, o0, o1), 8.0, 13.0))
    p.append(part(s.box(-35.0, 35.0, -35.0, 35.0), 8.0, 13.0))
    # The drum: a bowl that widens over the corner blocks, then the round wall up to the roof.
    for z0, z1, r in ((13.0, 14.5, 30.0), (14.5, 16.0, 34.5), (16.0, 17.5, 37.5), (17.5, 25.0, 40.0)):
        p.append(part(s.circle(0, 0, r, 48), z0, z1))
    # The roof: a low raised middle.
    p.append(part(s.circle(0, 0, 20.0, 36), 25.0, 26.0))
    # The four arches, one over each face, each standing square to the line from the centre.
    for ax, ay in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        c = 26.0
        for w0, w1, z0, z1 in ((-8.0, -6.2, 25.0, 27.0), (6.2, 8.0, 25.0, 27.0),
                               (-7.6, -4.6, 27.0, 28.4), (4.6, 7.6, 27.0, 28.4),
                               (-5.4, 5.4, 28.4, 29.5)):
            if ax == 0:   # on the north or south face: spans along
                ring = s.box(w0, w1, ay * c - 1.5, ay * c + 1.5)
            else:         # on the west or east face: spans out
                ring = s.box(ax * c - 1.5, ax * c + 1.5, w0, w1)
            p.append(part(ring, z0, z1))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = s.ring([(-65.6, 44.2), (66.1, 44.5), (65.5, 10.6), (41.0, 10.6), (41.0, -41.0), (-40.5, -41.2),
                (-41.0, 11.6), (-65.5, 11.6)])
    # Its mark: the front, the arches on the drum, the bowl over the square base.
    mark = ['#...###...#',
            '#..#...#..#',
            '###########',
            '###########',
            '.#########.',
            '..###.###..',
            '.####.####.',
            '###########',
            '###########']
    # Seen from Renmin Avenue: the camera looks south-east at the north face and its entrance.
    return {'o': [o], 'p': p, 'v': 143, 'g': mark}
