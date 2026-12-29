"""Poeh Cultural Center and Museum, 78 Cities of Gold Road, Pueblo of Pojoaque, New Mexico.

A group of flat-roofed adobe buildings round an open yard: the museum on the south, a tall hall with one-storey rooms
and two buttress-like blocks in front of it; a round tower with a room at its foot and a row of rooms trailing south-east from it;
studios to the east and along the road to the north; a rounded building at the north-west; a roof on posts between them.

No laser survey covers the pueblo. Heights come from two Esri aerials taken under different sun (30 May 2025, and an older one): the
distance from a roof edge to the tip of its shadow grows with height, the same for every wall in one picture. The scale is the tower,
whose height was read from its width in two photographs (makiaizawa.com, destinationnativeamerica.com). A camera solved for the first of
these gives tower 12.3 m, hall 8.6 and front rooms 4.2 m, where the shadows give 12.8, 9.0 and 4.4; the drawing takes the middle.
The other heights (3.6 to 6.8 m) are from shadows alone, good to about half a metre. Plans are from the roofs in both aerials, corrected
for their lean, which agree to about 0.5 m on the museum; OpenStreetMap's outlines lie up to 8 m west of them and stop short of the hall's south side.
Estimated: the posts of the open roof. The tower narrows slightly upwards (about 4.0 to 3.7 m radius) and is drawn straight.
Left out: brush shelters, fences, ovens, chimney posts, the service shed, low walls and porches along the row, plant and yard behind the hall.

`along` runs east from the record's pin, `out` runs south.
"""
from math import cos, sin, pi


def draw(h):
    s = h.site(90, 35.882, -106.012)
    R = s.ring
    hall = [(-8.3, 1), (6.7, -10.4), (6, -11.4), (14.4, -17.1), (23.7, -8.8), (20.7, -5.8), (16.7, -.8), (10.2, 7.2), (7.7, 9.7), (2.5, 14)]
    west = [(-9.8, -.3), (-8.3, 1), (2.5, 14), (-5.6, 18), (-9.1, 12.9), (-14.1, 14.6), (-18, 4.8), (-12.8, 2.2), (-13, 1.4)]
    front = [(-9.8, -.3), (-12.5, -4), (-8.8, -7), (-10.4, -8.3), (-7.9, -10.3), (-6.9, -8.9), (-.8, -12.9), (-1.8, -14.9), (.2, -16.5), (1.8, -15.1),
             (8.2, -19.3), (10, -17.6), (8.5, -13.1), (6, -11.4), (6.7, -10.4), (-8.3, 1)]
    tower = [(-8.5 + 3.8 * cos(i * pi / 10), -39.8 + 3.8 * sin(i * pi / 10)) for i in range(20)]
    room = [(-12.8, -45.5), (-13.9, -40.9), (-10, -40), (-8.9, -44.6)]
    row = [([(-4.9, -39.8), (.95, -36.6), (-.95, -33.1), (-6.6, -36.4)], 6.8),
           ([(.95, -36.6), (5.1, -34.4), (3.2, -30.6), (-.95, -33.1)], 4),
           ([(6.1, -36.1), (9.8, -33.8), (8.8, -31.7), (6.7, -28.1), (3.2, -30.6), (5.1, -34.4)], 3.9),
           ([(8.8, -31.7), (13.1, -29.1), (10.9, -25.3), (6.7, -28.1)], 4),
           ([(13.1, -29.1), (20.1, -25.5), (16, -21), (10.9, -25.3)], 4.1),
           ([(20.1, -25.5), (21.3, -27.3), (26.4, -26), (23.5, -21.6), (16, -21)], 3.6)]
    east = [([(21.8, -37), (28.9, -35.4), (26.7, -26.4), (19.1, -28.1)], 6.2), ([(20.9, -39.6), (29.4, -37.7), (28.9, -35.4), (21.8, -37)], 4),
            ([(24.4, -52.6), (32.5, -51.1), (30.8, -41.6), (22.3, -43.1)], 4.7), ([(24.7, -54.3), (33.2, -52.8), (32.5, -51.1), (24.4, -52.6)], 4)]
    north = [([(8.3, -75), (17.5, -72.9), (17.5, -73.9), (20.8, -73.2), (18.2, -62.3), (10.2, -64.4), (10.9, -67.7), (7.7, -68.6)], 4.2),
             ([(6.2, -74.1), (8.2, -74.1), (7.9, -72.2), (6.2, -72.2)], 4),
             ([(21.2, -74.5), (33.4, -71.8), (31.5, -59.5), (18.5, -62)], 4.7),
             ([(24.2, -76.4), (26.4, -76), (26.4, -73.35), (24.2, -73.85)], 4), ([(30.4, -75), (32.6, -74.6), (32.6, -71.98), (30.4, -72.46)], 4)]
    nw = [([(-11.9, -73.7), (-5.3, -73.3), (-5.3, -70.4), (.9, -70.1), (-1.7, -64.7), (-4.9, -58.9), (-6.7, -58.3), (-11.5, -58.4), (-12.6, -58.6), (-13.7, -62.5), (-15, -64.2), (-11.9, -70.7)], 5.5),
          ([(-14.4, -69.9), (-12.9, -68.6), (-15, -64.2), (-13.7, -62.5), (-12.6, -58.6), (-13.3, -57.4), (-15.6, -57.6), (-17.3, -59.4), (-17.5, -64.4)], 4.4)]
    cover = [(1.65, -60.3), (14.7, -53.7), (12.4, -49.3), (-.55, -56)]
    p = [h.part(R(hall), 0, 8.8), h.part(R(west), 0, 4.5), h.part(R(front), 0, 4.3), h.part(R(tower), 0, 12.6), h.part(R(room), 0, 4.6), h.part(R(cover), 4.4, 4.8)]
    p += [h.part(R(r), 0, t) for r, t in row + east + north + nw]
    for i in range(4):                              # posts of the open roof
        for (a, o), (c, d) in ((cover[0], cover[1]), (cover[3], cover[2])):
            t = .03 + .94 * i / 3
            x, y = a + (c - a) * t, o + (d - o) * t
            x, y = x + (6 - x) * .04, y + (-55 - y) * .04
            p.append(h.part(s.box(x - .15, x + .15, y - .15, y + .15), 0, 4.4))
    return {'o': [R(hall), R(west), R(front), R(tower), R(room)] + [R(r) for r, _ in row + east + north + nw], 'p': p, 'v': 112, 'g': [
        '...###.....',
        '...###.....',
        '...###.....',
        '...###..###',
        '...###..###',
        '##.###..###',
        '##.###.####',
        '######.####',
        '######.####',
        '######.####']}
