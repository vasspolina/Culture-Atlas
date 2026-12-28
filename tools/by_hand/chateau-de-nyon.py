"""Chateau de Nyon, Place du Chateau 5, Nyon, Switzerland: the white castle over the lake, now the town's museum.

MEASURED: every plan position and height comes from swisstopo's open lidar (swissSURFACE3D, 2025, less swissALTI3D),
read on a 0.5 to 1 m grid and set against its aerial. Heights are metres above the square in front of the gate:
place facade 17, dropping in a curve to 12.4 over the gate; main roof ridge 23.4, its west eaves 12.2; the five towers
16.6 to 17.3 at the eaves and 24 to 25.8 at the top of the roof (the metal finials are left out); wall walks round the
court 13 and 8.6; the lean-to on the west side 4.3 to 7.2. OpenStreetMap has no building outline for the castle.
From photographs (press and tourism pictures of all four sides): which towers are round, square or many-sided, that the
north-west turret starts some 4 m up the wall, and that the square tower widens at the top.
ESTIMATED: where that turret's corbel starts (4 m) and where the square tower widens (12.8 m).
The lake terrace stands level with the court; its retaining wall drops 9 m below the square, under the model's ground,
so it is not drawn. Chimneys and dormers are left out.
`along` runs with the facade on the square, about north-north-east (bearing 20); `out` runs away from it, to the lake.
"""


def draw(h):
    s = h.site(20, 46.38205, 6.24075)
    P = []

    def add(pts, base, top, roof=0, shape='', facing=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = facing
        P.append(q)

    # the main block: the upper roof, then the roof's long run down to the lower west eaves
    add([(-12.4, -17.4), (-3, -17), (-0.4, 7.3), (-10.2, 7.4)], 0, 23.4, 6.7, 'hipped')
    add([(-15.2, -16), (-12.3, -16), (-10.5, 4.5), (-14.2, 4.5)], 0, 16.7, 4.5, 'skillion', 203)
    add([(-15.4, -17.4), (-12.4, -17.4), (-12.4, -16), (-15.4, -16)], 0, 17)
    # the curve of the facade down to the gate wing
    add([(-3, -16.9), (-1.6, -16.7), (-1.6, -13), (-2.7, -13)], 0, 16.4, 2.2, 'skillion', 20)
    add([(-1.6, -16.7), (0, -16.5), (0, -13), (-1.6, -13)], 0, 14.2, 1.6, 'skillion', 20)
    # court side of the main block
    add([(-2.6, -13), (-0.8, -13), (1.9, -5.5), (1.9, 0.6), (-1.1, 0.6)], 0, 15.5)
    add([(-1.1, 0.6), (3, 0.6), (3.4, 5), (-0.6, 5)], 0, 15.4, 3.3, 'skillion', 20)
    # gate wing: its roof falls to the court
    add([(0, -16.5), (11.4, -16), (11.4, -15), (0, -15.3)], 0, 13.1, 0.9, 'skillion', 290)
    add([(0, -15.3), (13.8, -15), (13.8, -11), (3, -11), (0, -12)], 0, 13.1, 2.9, 'skillion', 110)
    # east wing and its return to the lake tower
    add([(8.7, -11.3), (13.9, -11.3), (11.4, 8.6), (6.9, 3.5)], 0, 8.6, 1.3, 'gabled')
    add([(4, 3.4), (10.8, 3.4), (11.2, 8.6), (4, 8.2)], 0, 8.6, 1.3, 'gabled')
    # lean-to on the west
    add([(-19.7, -11.3), (-15, -11.3), (-14, 5.4), (-19.3, 5)], 0, 7.4, 3.2, 'skillion', 203)
    # towers
    def tower(a, o, r, base, eaves, top, n):
        P.append(h.part(s.circle(a, o, r, n), base, eaves))
        P.append(h.part(s.circle(a, o, r + 0.3, n), eaves, top, top - eaves, 'cone' if n > 12 else 'pyramidal'))
    tower(-14.4, -16, 2.1, 4, 16.8, 24, 20)
    tower(-12.6, 5.8, 2.6, 0, 16.8, 24.3, 20)
    tower(2.4, 6, 2.5, 0, 16.7, 24.2, 20)
    tower(1.2, -8.3, 3.2, 0, 17.3, 25.2, 8)
    add([(11.6, -18.6), (16.7, -18), (16.2, -13.4), (11.2, -14)], 0, 12.8)
    add([(11.1, -19.1), (17.2, -18.4), (16.7, -12.9), (10.7, -13.5)], 12.8, 25.8, 9.2, 'pyramidal')

    o = s.ring([(-15.4, -18), (-12.6, -17.6), (-3, -17), (0, -16.5), (11, -16), (11.1, -19.1), (17.2, -18.4), (16.7, -12.9),
                (13.9, -12.5), (11.4, 8.6), (0, 8.4), (-10.2, 7.4), (-12.6, 8.4), (-15, 6.5), (-15, 5.2), (-19.3, 5),
                (-19.7, -11.3), (-15.8, -11.3)])
    return {'o': [o], 'p': P, 'v': 110, 'g': [
        '.........#.',
        '.#.......#.',
        '.#...#..###',
        '###..#..###',
        '###.#######',
        '###########',
        '###########',
        '####.######',
        '####.######']}
