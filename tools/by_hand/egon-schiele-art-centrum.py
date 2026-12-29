"""Egon Schiele Art Centrum, Cesky Krumlov: the former town brewery on Siroka street, built 1606-1608 by Hans Haas to plans by
Domenico Benedetto Cometta (encyklopedie.ckrumlov.cz). One long white front of square-cut sgraffito, two steep shingled hip
roofs standing over it, and between them the gate and a gallery that closes a small court.

Measured: the plan, from OpenStreetMap, which fits the Czech state aerial; the heights, from the state's 0.5 m surface model
(CUZK) less the terrain: ridge of the big roof 20.8 m above the street, the south roof 19.3, the block behind 18.2, eaves about 10.
The west slope of the back range lies in deep shade in the survey and is drawn as the mirror of its court side. Seen in photographs: the street
front from both ends, the court. The front is drawn as far as the sgraffito goes, two houses in OpenStreetMap; the plain house
next to it on the south (no. 70) belongs to the same old complex and is left out, as are the studios on the river wall.
Left out: dormers, chimneys, the stone well before the door.

`along` runs north with the front (bearing 345); `out` runs east to the street. 0 is the street.
"""


def draw(h):
    s = h.site(345, 48.81068333, 14.31320278)
    N, E, S, W = 345, 75, 165, 255
    p = []

    def wall(pts, top, *r):
        p.append(h.part(s.ring(pts), 0, top, *r))

    def face(pts, eave, top, way):
        p.append([[s.ring(pts)], eave, top, round(top - eave, 2), 'skillion', way, 0])

    # The north wing on the street with the big roof, hipped to the street.
    wall([(-3.1, 8), (13.8, 8), (11.4, 23), (-3.1, 23)], 10)
    face([(-3.4, 0), (4.2, 0), (4.2, 18.2), (-3.4, 23.3)], 10, 20.8, S)
    face([(4.2, 0), (12.2, 0), (12.2, 23.3), (4.2, 18.2)], 10, 20.8, N)
    face([(-3.4, 23.3), (4.2, 18.2), (12.2, 23.3)], 10, 20.8, E)
    # The range across the back of the court, under a roof as high.
    wall([(-23.7, -5.8), (-11.6, -8.4), (15.9, -8.4), (14.3, 6.3), (13.8, 8.8), (-14.5, 9.2), (-18.4, 9.2)], 10)
    face([(-15.5, .3), (12, .3), (16, 9), (-15.5, 9)], 10, 20.6, E)
    face([(-15.5, .3), (12, .3), (16, -8.4), (-15.5, -8.4)], 10, 20.6, W)
    face([(12, .3), (16, 9), (16, -8.4)], 10, 20.6, N)
    # The tall block at the north-west corner and the low rooms beside it.
    p.append(h.part(s.box(5.9, 17, -14.2, -6.6), 0, 18.2, 4.6, 'hipped'))
    wall([(-11.9, -10), (-9.9, -12.4), (3, -14), (3.5, -10.1), (5.9, -10.2), (5.9, -8.4), (-11.8, -8.4)], 7.8)
    # The gate and gallery that close the court to the street.
    p.append(h.part(s.box(-14.5, -3.1, 20.2, 23), 0, 9.9))
    # The south house: its second steep roof on the street, the long roof behind.
    wall([(-23.7, -5.8), (-38.6, -4.4), (-28.4, 23.8), (-13.8, 22.8), (-14.2, 9.2), (-18.4, 9.2)], 10)
    face([(-36, 2.9), (-20.6, 2.9), (-23.7, -5.8), (-38.6, -4.4)], 10, 16, W)
    face([(-36, 2.9), (-20.6, 2.9), (-18.4, 11), (-33, 11)], 10, 16, E)
    a, b, r = -29, -14.2, -21.9
    face([(a, 9.5), (r, 11.5), (r, 18.6), (a, 23.4)], 10, 19.3, S)
    face([(b, 9.5), (r, 11.5), (r, 18.6), (b, 23.4)], 10, 19.3, N)
    face([(a, 23.4), (r, 18.6), (b, 23.4)], 10, 19.3, E)
    face([(a, 9.5), (r, 11.5), (b, 9.5)], 10, 19.3, W)
    outline = s.ring([(17.6, -4.8), (16.8, -14.2), (6.4, -14.2), (6.4, -10.2), (3.5, -10.1), (3, -14), (-9.8, -12.4), (-12, -9.9), (-11.6, -6.7),
                      (-23.7, -5.8), (-38.6, -4.4), (-28.4, 23.8), (-13.6, 23), (11.4, 23), (14.3, 6.3)])
    # Its mark: the two steep roofs, the big one on the right, the gate, the scattered windows.
    mark = ['.......#...',
            '..#....##..',
            '..##..####.',
            '.####.####.',
            '.##########',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.##.#####.',
            '####.#.##.#']
    # From Siroka street, looking south-west along the front.
    return {'o': [outline], 'p': p, 'v': 232, 'g': mark}
