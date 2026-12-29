"""The Atkinson, Lord Street, Southport: a theatre, galleries, museum and library in three joined Victorian buildings.

Left to right from Lord Street: Cambridge Hall with its clock tower (Maxwell and Tuke, 1873-4), the Atkinson gallery and
library (Waddington and Son, 1878) and the former Manchester and Liverpool District Bank on the corner of Eastbank Street
(1879, joined to the gallery in 1923-4), with the flat-roofed theatre and museum block behind. They reopened as one
arts centre in 2013. A few shops keep the bank's ground floor, and a shopping arcade passes under the block behind.
Measured: every roof and parapet height up to 35.5 m on the tower, from the Environment Agency's open 1 m lidar (first
return), counted from Lord Street (6.7 m above sea) and shifted 3 m west onto the OpenStreetMap outlines (ways 371196093
and 1355151954); the plan follows the lidar, which is more exact than those outlines.
The tip of the spire is scaled from a level photograph against those heights: 42 m. Printed figures for the tower are 127
feet (38.7 m, the report of its opening) and 132 feet (40.2 m).
Seen in photographs: the whole Lord Street front, the Eastbank Street side of the bank, and an oblique view from above.
Estimated: the tower's stages between 15.6 and 35.5 m, porch columns, the arch beside the tower. Air-conditioning plant on
the roof behind is left out. The dividing line between the block behind and the arcade shops could not be checked inside.
`along` runs at 46.3 degrees (north-east along Lord Street), `out` at 136.3 degrees (away from Lord Street).
"""


def draw(h):
    s = h.site(46.3, 53.6471, -3.0059)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)
    C = lambda a, o, half, b, t, r=0, k='': B(a - half, a + half, o - half, o + half, b, t, r, k)
    p = []

    def ridge(a0, a1, o0, o1, base, eave, top, way):
        q = B(a0, a1, o0, o1, base, top, round(top - eave, 2), 'gabled')
        q[5] = 136.3 if way == 'a' else 46.3     # the way the roof falls, square to its ridge
        p.append(q)

    def slopes(a0, a1, o0, o1, b, t, i):
        """A steep roof cut off flat: four slopes, set in by i at the top, round a core."""
        A0, A1, O0, O1 = a0 + i, a1 - i, o0 + i, o1 - i
        for pts, way in (([(a0, o0), (a1, o0), (A1, O0), (A0, O0)], 316.3), ([(a0, o1), (a1, o1), (A1, O1), (A0, O1)], 136.3),
                         ([(a0, o0), (a0, o1), (A0, O1), (A0, O0)], 226.3), ([(a1, o0), (a1, o1), (A1, O1), (A1, O0)], 46.3)):
            q = P(s.ring(pts), b, t, round(t - b, 2), 'skillion')
            q[5] = way
            p.append(q)
        p.append(B(A0, A1, O0, O1, b, t))

    # Cambridge Hall: walls, steep roof with a low ridge on top, the lower strip at its north-east end
    p.append(B(-14.8, 25.4, -24.2, -7.4, 0, 15.3))
    slopes(-14.8, 25.4, -24.2, -7.4, 15.3, 18.7, 1.9)
    p.append(B(-12.9, 23.5, -22.3, -9.3, 18.7, 20.2, 1.5, 'hipped'))
    p.append(B(25.4, 29.6, -20.5, -3.5, 0, 13.7))
    # its small attic gable in the middle
    p.append(B(2.8, 6.2, -24.2, -20.8, 15.3, 21.2, 1.6, 'pyramidal'))
    # north-east pavilion
    p.append(B(17.4, 25.6, -26.8, -20, 0, 15.6))
    slopes(17.4, 25.6, -26.8, -20, 15.6, 21.9, 2.3)
    p.append(B(20.2, 22.8, -24.6, -22.2, 21.9, 24.9))
    # clock tower
    p.append(B(-15, -7.2, -26.8, -19.2, 0, 15.6))
    p.append(C(-11.1, -22.9, 3.6, 15.6, 17.6))
    p.append(C(-11.1, -22.9, 3.2, 17.6, 27.5))
    p.append(C(-11.1, -22.9, 2.5, 27.5, 33.2))
    slopes(-13.6, -8.6, -25.4, -20.4, 33.2, 35.5, 0.6)
    p.append(C(-11.1, -22.9, 1.15, 35.5, 37.8))
    p.append(C(-11.1, -22.9, 0.85, 37.8, 42, 4.2, 'pyramidal'))
    # the open porch
    p.append(B(-1.2, 12.2, -31.4, -24.2, 4.8, 6.6))
    for a, o in ((-0.6, -30.8), (3.5, -30.8), (7.5, -30.8), (11.6, -30.8), (-0.6, -27.4), (11.6, -27.4)):
        p.append(P(s.circle(a, o, 0.45, 12), 0, 4.8))
    # the arch beside the tower and the link set back behind it
    p.append(B(-19.6, -18.7, -26.3, -25.1, 0, 6.9))
    p.append(B(-15.9, -15, -26.3, -25.1, 0, 6.9))
    p.append(B(-18.7, -15.9, -26.3, -25.1, 4.6, 6.9))
    p.append(B(-19.6, -14.8, -19.7, -8.7, 0, 13.2))
    # gallery and library
    p.append(B(-41.3, -19.6, -26.3, 2.8, 0, 12.9))
    ridge(-33.7, -25.4, -28.7, -25.6, 0, 10.9, 12.5, 'o')
    p.append(B(-34.3, -24.7, -25.6, -19, 12.9, 14.9))
    slopes(-33, -26, -24.6, -19.2, 14.9, 17.4, 1.2)
    for a in (-32.7, -26.3):
        p.append(C(a, -25.8, 1.2, 12.5, 16))
        p.append(P(s.circle(a, -25.8, 1.2, 16), 16, 17.6, 1.6, 'dome'))
    ridge(-38.6, -33.6, -17.6, -7.2, 12.9, 13.0, 14.2, 'o')
    ridge(-24.8, -19.8, -17.6, -7.2, 12.9, 13.0, 14.2, 'o')
    p.append(B(-30.7, -27.8, -17.4, -3.9, 12.9, 14.6))
    ridge(-39, -20, -4, 2, 12.9, 13.0, 14.3, 'a')
    # the corner bank, with its hipped roof and three attic gables
    p.append(B(-56, -41.3, -26.3, 6, 0, 15.8))
    p.append(B(-54, -44.4, -24.6, 4.4, 15.8, 18, 2.2, 'hipped'))
    ridge(-50.6, -46.2, -26.3, -20.5, 15.8, 17.2, 18.8, 'o')
    ridge(-56, -50, -11.8, -7.6, 15.8, 16.9, 18.2, 'a')
    ridge(-56, -50, -4.6, -0.8, 15.8, 16.9, 18.4, 'a')
    # the flat-roofed block behind, with the higher stage and stairs
    p.append(B(-39.4, -19.6, 2.8, 21.6, 0, 15.2))
    p.append(B(-19.6, -3, -8.7, 21.6, 0, 15.3))
    p.append(B(-3, 22.4, -7.4, 21.6, 0, 15.2))
    p.append(B(22.4, 28.7, -3.4, 3, 0, 10.6))
    p.append(B(22.4, 28.7, 3, 21.6, 0, 15.2))
    p.append(B(-4, 4.3, 21.6, 27.4, 0, 15.3))
    p.append(B(-17.6, -5, -3, 4.2, 15.3, 19.2))
    p.append(B(-5, 11.6, -5, -0.4, 15.2, 17.2))
    outer = [(-56, -26.3), (-33.7, -26.3), (-33.7, -28.7), (-25.4, -28.7), (-25.4, -26.3), (-15, -26.3), (-15, -26.8),
             (-7.2, -26.8), (-7.2, -24.2), (-1.2, -24.2), (-1.2, -31.4), (12.2, -31.4), (12.2, -24.2), (17.4, -24.2),
             (17.4, -26.8), (25.6, -26.8), (25.6, -20.5), (29.6, -20.5), (29.6, -3.4), (28.7, -3.4), (28.7, 21.6), (4.3, 21.6),
             (4.3, 27.4), (-4, 27.4), (-4, 21.6), (-39.4, 21.6), (-39.4, 2.8), (-41.3, 2.8), (-41.3, 6), (-56, 6)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 136,
            'g': ['.......#...',
                  '.......#...',
                  '......###..',
                  '......###..',
                  '#.....###..',
                  '##.#..###..',
                  '#########..',
                  '#.#.#.##.##',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
