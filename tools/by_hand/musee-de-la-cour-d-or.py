"""Musee de La Cour d'Or, Metz: a group of joined buildings on rue du Haut-Poirier: the former chapel of the Petits-Carmes, now the
entrance, with its stone front, transept and slate roofs; the long tiled wing, the court and its other wings behind it; the Grenier de
Chevremont, a fifteenth-century granary with a big hipped slate roof, at the north end; and the newer galleries on the east.

Measured: the plan, OpenStreetMap's and IGN's outlines, corrected on IGN's aerial; every height, from IGN's LiDAR HD surface, counted
from the pavement of the chapel's front. The street falls about 2 m along the west side to the granary, which is that much taller than
drawn. Chapel: nave ridge 25.3 m, eaves 17.5, choir 22.7, aisles 10 to 13, front 20.7. Long wing 21, granary 25, galleries 17.2 and 19.2.
Seen: the chapel's front in two photographs on the tourist office's site, the rest from the aerial only.
Estimated: the curve beside the upper part of the front, drawn as a straight slope, and the narrow roofs between the chapel and the
galleries. The granary's small battlements, the rooflights and dormers are left out, and so are the neighbours, Les Trinitaires, the
Trinitaires church and the old Sainte-Croix hospital.

`along` runs along the street to the south-east (bearing 124), `out` runs from the granary to the street.
"""


def draw(h):
    B = 124
    s = h.site(B, 49.12137, 6.17846)
    b, r, part = s.box, s.ring, h.part

    def slope(pts, eave, ridge, down):
        q = part(r(pts), eave, ridge, ridge - eave, 'skillion')
        q[5] = down % 360
        return q

    W, E, N, S = B + 180, B, B - 90, B + 90      # the four ways a roof can fall
    p = [  # chapel: nave, transept, choir
         part(b(-14.1, -3.9, 22, 49), 0, 25.3, 7.8, 'hipped'),
         part(b(-17.8, -1, 29.6, 40.5), 0, 25, 7.5, 'hipped'),
         part(b(-21.3, -1, 17.6, 25.3), 0, 22.7, 5.2, 'hipped'),
         # its aisles
         part(b(-17.8, -14.1, 25.3, 49), 0, 10),
         slope([(-17.8, 25.3), (-14.1, 25.3), (-14.1, 29.6), (-17.8, 29.6)], 10, 12.4, W),
         slope([(-17.8, 40.5), (-14.1, 40.5), (-14.1, 49), (-17.8, 49)], 10, 13, W),
         part(b(-3.9, -1, 25.3, 49), 0, 11),
         slope([(-3.9, 40.5), (-1, 40.5), (-1, 49), (-3.9, 49)], 11, 14, E),
         # its front
         part(b(-18, -0.8, 49, 50.3), 0, 12.8),
         part(b(-14.2, -3.8, 49, 50.3), 12.8, 17.7),
         slope([(-14.2, 49), (-9, 49), (-9, 50.3), (-14.2, 50.3)], 17.7, 20.7, W),
         slope([(-9, 49), (-3.8, 49), (-3.8, 50.3), (-9, 50.3)], 17.7, 20.7, E),
         slope([(-16.8, 49), (-14.2, 49), (-14.2, 50.3), (-16.8, 50.3)], 12.8, 16.5, W),
         slope([(-3.8, 49), (-1.8, 49), (-1.8, 50.3), (-3.8, 50.3)], 12.8, 16.5, E),
         # long wing west of the court
         part(r([(-22.6, 17.6), (-11.7, 17.6), (-10.4, -11.5), (-10.1, -17), (-21.7, -16.6)]), 0, 18.6),
         slope([(-22.6, 17.6), (-16.9, 17.6), (-16.2, -16.8), (-21.7, -16.6)], 18.6, 21, W),
         slope([(-16.9, 17.6), (-11.7, 17.6), (-10.1, -17), (-16.2, -16.8)], 18.6, 21, E),
         # north and east wings of the court
         part(r([(-10.1, -16.7), (7.5, -15.1), (7.3, -8.4), (-5.9, -9.2), (-7.2, -12.3), (-10.3, -12.4)]), 0, 15.8),
         part(r([(7.5, -15.1), (15.9, -14.6), (15.6, -3), (6.2, -3)]), 0, 17),
         slope([(7.5, -15.1), (15.9, -14.6), (15.6, -3), (6.2, -3)], 17, 19, W),
         part(b(4.8, 15.4, -3, 7), 0, 18.9),
         slope([(4.8, -3), (15.4, -3), (15.4, 7), (4.8, 7)], 18.9, 21.5, W),
         part(r([(6.4, 7), (15.1, 7), (14.4, 18.2), (5.9, 18.1)]), 0, 17),
         slope([(6.4, 7), (15.1, 7), (14.4, 18.2), (5.9, 18.1)], 17, 20.2, W),
         # granary and the links to it
         part(r([(-29.3, -21.6), (-9.9, -20.3), (2, -21), (2.4, -38), (2.1, -39.4), (-7.7, -38.7), (-30.4, -39.2), (-30.1, -31)]), 0, 17),
         part(r([(-28.7, -22), (1.5, -21.4), (1.7, -38.9), (-29.7, -38.7)]), 17, 25, 8, 'hipped'),
         part(r([(-9.9, -20.3), (2, -21), (3.2, -21), (3.2, -15.5), (-10.1, -16.7)]), 0, 6.4),
         part(r([(3.2, -21.4), (10.6, -21.1), (10.1, -15), (3.2, -15.4)]), 0, 15.4),
         # between the chapel and the galleries
         part(b(-1, 14.2, 18.1, 24), 0, 15),
         part(b(-1, 3.2, 24, 39.8), 0, 10.3),
         part(b(3.2, 7.2, 24, 39.8), 0, 7.6),
         part(b(7.2, 13.6, 24, 39.8), 0, 14.2),
         part(b(-1, 2.4, 39.8, 49.3), 0, 10.7),
         part(b(2.4, 14, 39.8, 49.3), 0, 12.5),
         # galleries
         part(b(14.2, 46.4, 21.7, 31.5), 0, 17.2),
         part(b(11.8, 23.6, 31.5, 41.6), 0, 19.2)]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '...##.##...',
            '...#...#...',
            '..#######..',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '###.....###']
    o = r([(-18, 50.3), (-0.8, 50.3), (-0.8, 49.3), (14, 49.3), (14, 41.6), (23.6, 41.6), (23.6, 31.5), (46.4, 31.5), (46.4, 21.7), (14.2, 21.7),
           (15.9, -14.6), (10.1, -15), (10.6, -21.1), (2, -21), (2.4, -38), (2.1, -39.4), (-7.7, -38.7), (-30.4, -39.2), (-29.3, -21.6),
           (-9.9, -20.3), (-10.1, -17), (-21.7, -16.6), (-22.6, 17.6), (-21.3, 17.6), (-21.3, 25.3), (-17.8, 25.3)])
    # The chapel's front, seen from the street.
    return {'o': [o], 'p': p, 'v': 20, 'g': mark}
