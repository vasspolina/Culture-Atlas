"""Porzellanikon Selb, Werner-Schürer-Platz 1: the former porcelain factory at Selb-Plößberg, founded by Jakob Zeidler in
the 1860s, enlarged from 1890, later Rosenthal's, and rebuilt as a museum from the 1980s (porzellan-selb.de). The whole
factory belongs to the museum's owner, the state of Bavaria, since about 2018 (press note on csu.de). Drawn: the long row on the
square (kiln house, five-storey house with the glass entrance, yellow factory block and its wings), the house in the yard, the high
rear row, and the low western house.

Measured: Bavaria's open LoD2 building model, its 0.2 m surface model (DOM20) and 20 cm aerial. The site rises about 4 m
from the square to the railway; the map is flat, so each group stands on its own ground: front row +0 (ridges 16.7, 21.6 and 20.4 m,
flat block 17.4 m), western house +2 m (9.3 and 14.5 m), yard house +2.4 m (15.7 m), rear row +3.9 m (ridges 23.2 and
24 m, stair tower 27.2 m). Photographs seen: porzellanikon.org (from the air), museen.de, radiomuseum.org, whichmuseum.nl,
frankenpost.de (front), hochzeitslocation-franken.de (kiln house); the rear buildings only from the air. Estimated: the
underside of the covered bridge between the yard house and the rear row (6.8 m). Left out: the chimney, dormers, the tall sculpture on the square,
the café terrace, sheds, and the detached houses east and north-east of the yard.

Frame: h.site(110.5, 50.189029, 12.116619): `along` runs east-south-east with the front, `out` south-south-west towards the square; the
record's pin lies at (-26, 31), about 1 m in front of the kiln house.
"""


def draw(h):
    A = 110.5
    s = h.site(A, 50.189029, 12.116619)
    b, r = s.box, s.ring

    def turned(ring, base, top, roof, shape, to=A):      # a roof falling to the bearing `to` (ridge square to it)
        q = h.part(ring, base, top, roof, shape)
        q[5] = to % 360
        return q
    P = [  # front row
        h.part(b(-42.8, -7, 13.1, 29.8), 0, 16.7, 4.4, 'gabled'),                     # kiln house
        h.part(b(-7, 14.2, 16.2, 30.5), 0, 16.9),                                     # five-storey house and its steep roof
        turned(b(-7, 14.2, 16.9, 29.8), 16.9, 21.6, 1.4, 'gabled', A + 90),
        h.part(b(11, 14.2, 16.4, 19.8), 16.9, 24.1, 1.1, 'pyramidal'),
        h.part(b(-7.5, 9.2, 30.5, 35.5), 0, 5),                                       # glass entrance
        h.part(b(14.2, 40, 17, 30.8), 0, 17.4),                                       # yellow block and its loading bay
        h.part(b(13.9, 34.5, 30.8, 36.2), 0, 4.6),
        turned(r([(19, -9.1), (33.3, -8.5), (32, 17), (17.9, 16.4)]), 0, 20.4, 4.8, 'gabled'),    # wing into the yard
        h.part(b(36.7, 41, 11.9, 17.4), 0, 17.6),                                     # stairs
        h.part(b(40, 45.5, 13.2, 22.7), 0, 17.1),
        h.part(b(42.4, 45.6, 13.2, 17.7), 17.1, 20.2),
        h.part(r([(40, 13.2), (61.2, 14.1), (82.3, 15.2), (82, 25.9), (60.5, 30.1), (60.4, 31.2), (39.6, 30.8)]), 0, 14.5),
        turned(r([(73.2, -.5), (82.8, 0), (82.3, 15.2), (72.4, 14.7)]), 0, 13.1, 2.8, 'gabled'),
        # yard house, its low link to the front row, the bridge to the rear row
        turned(r([(-10.5, -10.2), (-.9, -9.8), (-1.6, 6.6), (-11.2, 6.1)]), 0, 15.7, 1.3, 'hipped'),
        h.part(r([(-6, -10), (13.2, -9.2), (12.8, 3), (-6, 2.4)]), 0, 15.7, 1.3, 'hipped'),
        h.part(b(-1.7, 9.9, 2.8, 16.2), 0, 5.6),
        turned(b(-.2, 1.6, -24.4, -9.7), 6.8, 9.8, .4, 'gabled'),
        # rear row
        h.part(b(0, 32, -38.6, -23.7), 0, 23.2, 4.4, 'gabled'),
        h.part(b(32, 34.4, -38, -23.3), 0, 7.4),
        h.part(b(3, 9.2, -24, -20.7), 0, 18),
        h.part(b(0, 3.7, -36.5, -31.3), 18, 27.2, .9, 'pyramidal'),                   # stair tower
        turned(b(-13.6, 0, -45.1, -24.7), 0, 24, 3.5, 'hipped'),
        turned(b(-25.8, -13.6, -32.3, -25), 0, 19, 1.9, 'skillion', A + 90),
        turned(b(-25.6, -13.6, -41, -32.3), 0, 19, 4.9, 'skillion', A - 90),
        h.part(r([(-25.8, -25.3), (-34.4, -25.6), (-36.3, -27.6), (-35.7, -43.4), (-25.4, -43)]), 0, 5.9),
        h.part(b(-31.4, -25.8, -39.2, -29.3), 5.9, 7.9, .8, 'gabled'),
        # western house
        h.part(r([(-68.5, -19.5), (-54.3, -18.9), (-54.2, -21), (-40.4, -20.9), (-41, -.3), (-52, -.7), (-52.1, 1.3), (-69.2, .7)]), 0, 9.3, 1.5, 'gabled'),
        h.part(b(-54.3, -51.8, -21.2, -18.9), 0, 13, 1.2, 'pyramidal'),
        turned(b(-40.6, -28.2, -20.8, -10.2), 0, 14.5, 3.2, 'gabled'),
        h.part(b(-28.2, -21.3, -20.4, -9.9), 0, 8.3, 1.2, 'hipped')]
    return {
        'o': [r([(-42.8, 13.1), (-7, 13.1), (-7, 16.2), (-1.7, 16.2), (-1.7, 6.6), (-11.2, 6.1), (-10.5, -10.2), (13.2, -9.2), (12.8, 3), (9.9, 3),
                 (9.9, 16.2), (17.9, 16.4), (19, -9.1), (33.3, -8.5), (32, 17), (36.7, 17), (36.7, 11.9), (41, 11.9), (41, 13.2), (72.4, 14.7),
                 (73.2, -.5), (82.8, 0), (82, 25.9), (60.5, 30.1), (60.4, 31.2), (34.5, 30.8), (34.5, 36.2), (9.2, 36.2), (9.2, 35.5), (-7.5, 35.5),
                 (-7.5, 29.8), (-42.8, 29.8)]),
              r([(-36, -43.4), (-13.6, -43), (-13.6, -45.1), (0, -45.1), (0, -38.6), (34.4, -38), (34.4, -23.3), (9.2, -23.7), (9.2, -20.7), (3, -20.7),
                 (3, -24), (-34.4, -25.2), (-36.3, -27.6)]),
              r([(-68.5, -19.5), (-54.3, -18.9), (-54.3, -21.2), (-21.3, -20.4), (-21.3, -9.9), (-40.7, -10.2), (-41, -.3), (-52, -.7), (-52.1, 1.3),
                 (-69.2, .7)])],
        'p': P,
        'v': 38,
        'g': ['....####...',
              '...######..',
              '...#.##.###',
              '##.########',
              '####.##.#.#',
              '###########',
              '#.##.##.#.#',
              '###########',
              '#.##....###',
              '####....#.#'],
    }
