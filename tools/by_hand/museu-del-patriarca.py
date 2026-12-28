"""Museu del Patriarca, Carrer de la Nau 1, Valencia: the Real Colegio Seminario del Corpus Christi, whose rooms hold the museum.

A brick college closed round a two-storey arcaded cloister. The church fills the west side, with a tiled dome and tall lantern
over its crossing; the bell tower stands at the south-west corner, on the square; the long south range has a gallery of small
arches under its eave. Two square towers rise from the east side, and lower houses of the college close the north end.

Sources: the college's own photographs of the square, the street and the cloister (patriarcavalencia.es); the cadastre's parts
(parcel 6027501YJ2762E) and its street photograph of 2014; IGN's aerial and its lidar of about 2010. Measured: outline, court
and parts; bell tower 29 m, lantern 30 m, drum 22.5 m, south range 17.4 m at the eave and 19.6 m at the ridge, church roof 17.7 m,
cloister terraces 14 m, east towers 24.5 m. Estimated: the split of dome and lantern, the bell gable's size, the drum's exact
centre (about 1 m). Pinnacles, balustrades and the statue in the cloister are left out.

Frame: h.site(102.5) at 39.472361, -0.373083: `along` runs east-south-east along Carrer de la Nau, `out` south-south-west to it.
"""


def draw(h):
    s = h.site(102.5, 39.472361, -.373083)

    def P(pts, base, top, roof=0, shape='', fall=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = fall
        return q

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    o = [(-32.9, 6), (27, 4.5), (18, -48.2), (15.1, -65.6), (5.9, -66.1), (-13.1, -67.1), (-21.6, -67.6), (-21.6, -60.9), (-34.5, -60.5),
         (-34.2, -43.4), (-33.8, -29.7), (-34.5, -28.5), (-34.2, -17.6), (-33.5, -15.2)]
    da, do = -24.9, -23.3                                                           # centre of the dome
    return {'o': [s.ring(o)], 'p': [
        # bell tower: shaft and slightly narrower bell stage under its cornice
        P(box(-33, -28.6, 1.5, 6), 0, 21.5),
        P(box(-32.7, -28.9, 1.8, 5.7), 21.5, 28),
        P(box(-33.2, -28.4, 1.3, 6.2), 28, 29),
        P(box(-33.2, -28.6, -2.7, 1.5), 0, 15),
        # south and east ranges, their roofs falling to the streets
        P([(-28.6, 5.9), (27, 4.5), (17.8, -3.2), (-28.6, -2.8)], 0, 19.6, 2.2, 'skillion', 192.5),
        P([(27, 4.5), (18, -48.2), (16.7, -48.3), (16.8, -39.6), (17.8, -3.2)], 0, 19.2, 1.4, 'skillion', 93),
        P([(10.8, -39.3), (16.8, -39.6), (17.8, -9.1), (12.2, -8.9)], 0, 18.2),
        P([(7.8, -5), (11.6, -5.1), (11.6, -4.1), (7.8, -4)], 14, 23),               # bell gable over the south range
        P([(8.9, -5), (10.5, -5.1), (10.5, -4.1), (8.9, -4)], 23, 26),
        P([(12.2, -8.9), (17.9, -9.1), (18.2, -3.2), (12.5, -2.9)], 0, 24.8),        # south-east stair tower
        P([(7.3, -48), (16.7, -48.3), (16.8, -39.6), (7.3, -39.2)], 0, 24.6),        # north-east tower
        # church
        P([(-34.2, -35.2), (-14.3, -35.4), (-13.7, -2.8), (-33.2, -2.8)], 0, 17.7, 3.6, 'gabled', 102.5),
        P(s8(da, do, 5.4), 13, 22.6),
        P(s8(da, do, 5), 22.6, 26.2, 3.6, 'dome'),
        P(s8(da, do, 1.4), 25, 29.2),
        P(s8(da, do, 1.7), 29.2, 30.3, 1.1, 'dome'),
        P([(-24.7, -38.3), (-14.4, -38.5), (-14.3, -35.4), (-24.7, -35.2)], 0, 17.9),
        # cloister: terraces round the open court
        P([(-14.4, -38.5), (-10.6, -38.6), (-10.5, -34.4), (-9.5, -7.7), (-9.4, -3.1), (-13.7, -3.1)], 0, 14),
        P([(6.4, -39.1), (10.8, -39.3), (12.2, -8.9), (12.5, -3.1), (7.6, -3.1), (7.5, -8.1), (6.5, -34.7)], 0, 14),
        P([(-10.6, -38.6), (6.4, -39.1), (6.5, -34.7), (-10.5, -34.4)], 0, 14),
        P([(-9.5, -7.7), (7.5, -8.1), (7.6, -3.1), (-9.4, -3.1)], 0, 14),
        # north range and the houses behind it
        P([(-26, -47.5), (7.3, -48), (7.3, -39.1), (-26, -38.2)], 0, 18, 2.6, 'skillion', 12.5),
        P([(-34.2, -47.3), (-26, -47.5), (-26, -35.2), (-34, -35.2)], 0, 16.5, 2.4, 'skillion', 282.5),
        P([(5.9, -66.1), (15.1, -65.6), (17.2, -53.2), (18, -48.2), (9.3, -48.1), (7.4, -58.5)], 0, 19.4, 1.4, 'skillion', 95),
        P([(-13.1, -67.1), (5.9, -66.1), (7.4, -58.5), (-9.4, -59.3), (-13.1, -60.4)], 0, 15.8, 3.6, 'skillion', 192.5),
        P([(-21.6, -67.6), (-13.1, -67.1), (-9.5, -60.2), (-9.5, -56.2), (-21.6, -56)], 0, 18.5),
        P([(-34.5, -60.5), (-21.6, -60.9), (-21.6, -53.2), (-34.4, -52.9)], 0, 12.9),
        P([(-21.6, -56), (-11.8, -56.1), (-11.3, -47.7), (-20.4, -47.6), (-20.4, -53.3), (-21.6, -53.2)], 0, 12.1)],
        'v': 40, 'g': [
        '..#........',
        '.###.......',
        '.#.#..#....',
        '.###.###...',
        '.###.###...',
        '.##########',
        '.##.#.#.#.#',
        '.##########',
        '.##########',
        '.####.#.#.#',
        '.##########']}


def s8(a, o, r, n=16):
    from math import cos, sin, pi
    return [(a + r * cos(2 * pi * i / n), o + r * sin(2 * pi * i / n)) for i in range(n)]
